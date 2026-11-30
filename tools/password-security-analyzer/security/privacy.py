"""Privacy controls and safe report projections."""
SENSITIVE_KEYS = {"password", "passphrase", "secret", "raw_input", "credential"}

def redact(data):
    if isinstance(data, dict):
        return {k: ("[REDACTED]" if k.casefold() in SENSITIVE_KEYS else redact(v))
                for k, v in data.items()}
    if isinstance(data, list):
        return [redact(v) for v in data]
    return data

def privacy_notice():
    return ("Passwords are analyzed locally by default. The application does not log or store "
            "submitted passwords. Python cannot guarantee secure memory erasure.")
