# PASSWORD SECURITY ANALYZER ULTIMATE PRO

A local-first Python desktop application for password-quality education, secure password generation, cryptographic digest demonstrations, and privacy-conscious reports.

## Features

- Local password quality analysis and weak-pattern heuristics.
- Theoretical character-pool entropy and empirical Shannon entropy.
- Illustrative search-space timing estimates with explicit assumptions.
- Cryptographically secure password and passphrase generation using `secrets`.
- SHA-256, SHA-512, SHA3-256, SHA3-512, BLAKE2b, and BLAKE2s digest laboratory.
- Optional Argon2id password-storage demonstration (`argon2-cffi`).
- Optional Have I Been Pwned range lookup using k-anonymity.
- JSON, TXT, and CSV report export without the source password.
- Tkinter graphical interface and pytest test suite.

## Requirements

- Python 3.10 or newer.
- Tkinter (usually included with standard Python distributions).
- Optional packages listed in `requirements.txt`.

## Installation

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Run tests

```bash
python -m pytest -q
```

## Project layout

- `main.py`: desktop application entry point.
- `core/`: entropy, quality analysis, search-space model, generation, and hash functions.
- `database/`: small local weak-pattern corpus.
- `security/`: validation, privacy helpers, and optional breach-range lookup.
- `reports/`: report creation and export.
- `interface/`: Tkinter dashboard.
- `tests/`: automated tests.

## Mathematical notes

The theoretical entropy estimate is `L * log2(N)`, where `L` is the password length and `N` is an estimated character-pool size based on observed character groups. This assumes independent uniform character selection, which real human-created passwords rarely satisfy. The estimate is therefore not a measurement of actual password unpredictability.

The Shannon entropy function describes the distribution of characters observed in one string. It is not a replacement for a password-guessing model.

The timing model computes the size of a hypothetical uniform search space and divides by an explicitly labelled illustrative check rate. It is not a cracking tool, does not run guesses, and cannot predict real-world compromise time. The average position in a uniform exhaustive search is half the search space.

## Privacy and network behavior

Password analysis, generation, hashing, and report creation run locally. No password is written to logs or report files. The optional leak checker is disabled unless the user explicitly selects it and confirms the request. It sends only the first five hexadecimal characters of the SHA-1 digest to the Have I Been Pwned range endpoint; the full password and full digest are not transmitted. SHA-1 is used only as required by that lookup protocol and is not recommended for password storage.

The application does not claim that Python strings can be reliably erased from process memory. Other processes with sufficient privileges, malware, operating-system swap, crash dumps, or screen capture may expose sensitive data.

## Security model and limitations

- The local common-password corpus is intentionally small and illustrative, not a complete list of leaked passwords.
- Pattern checks are heuristics and can produce false positives or false negatives.
- Entropy and score values are educational estimates, not guarantees.
- Hash digests such as SHA-256 are not suitable password-storage schemes by themselves. Use a dedicated password-hashing function such as Argon2id with unique salts and appropriate parameters.
- The Argon2id demonstration requires `argon2-cffi`.
- Online breach checking requires an internet connection and discloses a five-character digest prefix to the selected service.
- No software can promise absolute protection against compromised devices or operating systems.

## Troubleshooting

- If the GUI does not start, verify that your Python installation includes Tkinter.
- If Argon2id is unavailable, run `python -m pip install argon2-cffi`.
- If pytest is unavailable, run `python -m pip install pytest`.
- If the optional leak check fails, verify connectivity; the application reports the service as unavailable.

## License

MIT License. See `LICENSE`.
