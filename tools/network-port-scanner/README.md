# NETSCAN PRO 2.0

A small, concurrent TCP diagnostics utility for learning Python networking.

## Safety scope

This educational build is deliberately restricted to the local machine:
`127.0.0.1` / `localhost`. It refuses non-loopback targets. Use it to inspect
services running on your own computer, not to probe third-party systems.

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run

From the project directory:

```bash
python -m netscan
```

Choose a scan mode:

```bash
python -m netscan --mode quick
python -m netscan --mode range
python -m netscan --ports 22,80,443
```

Tune execution and save reports:

```bash
python -m netscan --ports 22,80,443 --timeout 1.2 --workers 16
python -m netscan --mode quick --json results.json --csv results.csv
```

Show help:

```bash
python -m netscan --help
```

## Project structure

```text
netscan_pro_v2/
├── netscan/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   └── scanner.py
├── tests/
│   └── test_scanner.py
├── README.md
├── CHANGELOG.md
└── .gitignore
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Design notes

- `ScanConfig` validates settings before work starts.
- `ScanResult` provides a stable structure for each open port.
- `ThreadPoolExecutor` runs bounded concurrent connection checks.
- `socket` context managers ensure connections are closed.
- JSON and CSV exports use Python's standard library.
- The scanner only reports successful TCP connections; a closed or filtered
  port is omitted from the open-port report.
- Banner reading is intentionally passive: it reads a greeting if the service
  sends one and does not issue protocol-specific commands.
