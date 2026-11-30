"""Command-line interface for NETSCAN PRO."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from .scanner import (
    COMMON_PORTS, ScanConfig, export_csv, export_json, run_scan,
)


def parse_ports(value: str) -> tuple[int, ...]:
    try:
        ports = tuple(sorted({int(part.strip()) for part in value.split(",")}))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "Ports must be comma-separated integers."
        ) from exc

    if not ports or any(port < 1 or port > 65535 for port in ports):
        raise argparse.ArgumentTypeError("Each port must be between 1 and 65535.")
    return ports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="netscan",
        description="Concurrent TCP diagnostics for localhost only.",
        epilog="This build intentionally refuses non-loopback targets.",
    )
    parser.add_argument("--target", default="127.0.0.1")
    parser.add_argument(
        "--mode", choices=("quick", "range"), default="quick",
        help="quick: common ports; range: ports 1-1024 on localhost",
    )
    parser.add_argument("--ports", type=parse_ports, help="Example: 22,80,443")
    parser.add_argument("--timeout", type=float, default=0.8)
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--json", dest="json_path", type=Path)
    parser.add_argument("--csv", dest="csv_path", type=Path)
    parser.add_argument("--quiet", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.WARNING if args.quiet else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%H:%M:%S",
    )

    ports = args.ports
    if ports is None:
        ports = tuple(range(1, 1025)) if args.mode == "range" else tuple(sorted(COMMON_PORTS))

    config = ScanConfig(
        target=args.target,
        ports=ports,
        timeout=args.timeout,
        workers=args.workers,
    )

    try:
        results = run_scan(config)
        print("\nPORT      STATE  SERVICE       RESPONSE TIME")
        print("-" * 57)
        for item in results:
            print(
                f"{item.port:<9} {item.state:<6} "
                f"{item.service:<13} {item.response_time_ms:>8.2f} ms"
            )

        print("-" * 57)
        print(f"Completed. Open ports found: {len(results)}")

        if args.json_path:
            export_json(results, args.json_path)
            print(f"JSON report saved: {args.json_path}")
        if args.csv_path:
            export_csv(results, args.csv_path)
            print(f"CSV report saved: {args.csv_path}")
        return 0

    except (ValueError, OSError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\n[INFO] Scan interrupted by user.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
