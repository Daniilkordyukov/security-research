"""Concurrent TCP diagnostics restricted to the local machine."""

from __future__ import annotations

import csv
import ipaddress
import json
import logging
import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

LOGGER = logging.getLogger("netscan")

COMMON_PORTS: dict[int, str] = {
    21: "FTP", 22: "SSH", 23: "TELNET", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 135: "MSRPC",
    139: "NETBIOS", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    3306: "MYSQL", 3389: "RDP", 5432: "POSTGRESQL",
    6379: "REDIS", 8080: "HTTP-PROXY",
}


@dataclass(frozen=True, slots=True)
class ScanConfig:
    target: str = "127.0.0.1"
    ports: tuple[int, ...] = tuple(sorted(COMMON_PORTS))
    timeout: float = 0.8
    workers: int = 32

    def validate(self) -> None:
        if not 0.05 <= self.timeout <= 5:
            raise ValueError("Timeout must be between 0.05 and 5 seconds.")
        if not 1 <= self.workers <= 64:
            raise ValueError("Workers must be between 1 and 64.")
        if not self.ports:
            raise ValueError("At least one port must be provided.")
        if len(self.ports) > 1024:
            raise ValueError("A maximum of 1024 ports is allowed.")
        if len(set(self.ports)) != len(self.ports):
            raise ValueError("Duplicate ports are not allowed.")
        if any(not 1 <= port <= 65535 for port in self.ports):
            raise ValueError("Ports must be between 1 and 65535.")


@dataclass(slots=True)
class ScanResult:
    port: int
    state: str
    service: str
    banner: str
    response_time_ms: float
    timestamp: str


def resolve_local_target(target: str) -> str:
    """Resolve a target and reject anything other than loopback."""
    try:
        addresses = socket.getaddrinfo(
            target, None, family=socket.AF_INET, type=socket.SOCK_STREAM
        )
    except socket.gaierror as exc:
        raise ValueError(f"Unable to resolve target: {exc}") from exc

    if not addresses:
        raise ValueError("No IPv4 address was returned.")

    ip = addresses[0][4][0]
    if not ipaddress.ip_address(ip).is_loopback:
        raise ValueError(
            "This educational build is restricted to localhost "
            "(127.0.0.1 or localhost)."
        )
    return ip


def _read_banner(sock: socket.socket, port: int) -> str:
    """Read a short server greeting without sending application commands."""
    try:
        sock.settimeout(0.25)
        data = sock.recv(512)
        text = data.decode("utf-8", errors="replace")
        return " ".join(text.split())[:120] if text else "No greeting"
    except (socket.timeout, OSError):
        return "No greeting"


def scan_one(ip: str, port: int, timeout: float) -> ScanResult | None:
    started = time.perf_counter()
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((ip, port))
            elapsed = (time.perf_counter() - started) * 1000
            banner = _read_banner(sock, port)
            return ScanResult(
                port=port,
                state="OPEN",
                service=COMMON_PORTS.get(port, "UNKNOWN"),
                banner=banner,
                response_time_ms=round(elapsed, 2),
                timestamp=datetime.now(timezone.utc).isoformat(),
            )
    except (ConnectionRefusedError, TimeoutError, socket.timeout, OSError):
        return None


def run_scan(config: ScanConfig) -> list[ScanResult]:
    config.validate()
    ip = resolve_local_target(config.target)
    results: list[ScanResult] = []

    LOGGER.info("Target: %s (%s)", config.target, ip)
    LOGGER.info("Checking %d TCP ports with %d workers", len(config.ports), config.workers)

    with ThreadPoolExecutor(max_workers=config.workers) as pool:
        futures = {
            pool.submit(scan_one, ip, port, config.timeout): port
            for port in config.ports
        }
        completed = 0
        for future in as_completed(futures):
            completed += 1
            result = future.result()
            if result is not None:
                results.append(result)
                LOGGER.info("OPEN %5d/tcp  %-12s %s",
                            result.port, result.service, result.banner)
            if completed % max(1, len(config.ports) // 10) == 0:
                LOGGER.info("Progress: %d/%d", completed, len(config.ports))

    results.sort(key=lambda item: item.port)
    return results


def export_json(results: Iterable[ScanResult], path: Path) -> None:
    payload = [asdict(item) for item in results]
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def export_csv(results: Iterable[ScanResult], path: Path) -> None:
    rows = [asdict(item) for item in results]
    fields = [
        "port", "state", "service", "banner",
        "response_time_ms", "timestamp",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
