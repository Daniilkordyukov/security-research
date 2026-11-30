"""Entropy calculations. Estimates are explicitly theoretical."""
import math
import unicodedata

def character_pool(password: str) -> dict:
    groups = {
        "lowercase": any(c.islower() for c in password),
        "uppercase": any(c.isupper() for c in password),
        "digits": any(c.isdigit() for c in password),
        "ascii_special": any(c in r"""!@#$%^&*()-_=+[]{};:'",.<>/?`~\|""" for c in password),
        "non_ascii": any(ord(c) > 127 for c in password),
    }
    size = 0
    if groups["lowercase"]: size += 26
    if groups["uppercase"]: size += 26
    if groups["digits"]: size += 10
    if groups["ascii_special"]: size += 33
    if groups["non_ascii"]:
        # Unicode has a very large space; do not pretend every code point is equally likely.
        size += len({c for c in password if ord(c) > 127})
    return {"groups": groups, "estimated_pool_size": size}

def theoretical_entropy(password: str) -> float:
    if not password:
        return 0.0
    pool = character_pool(password)["estimated_pool_size"]
    return len(password) * math.log2(max(pool, 1))

def shannon_entropy(password: str) -> float:
    """Empirical per-character Shannon entropy; not password-cracking entropy."""
    if not password:
        return 0.0
    counts = {c: password.count(c) for c in set(password)}
    n = len(password)
    return -sum((v/n) * math.log2(v/n) for v in counts.values())

def structural_warnings(password: str) -> list[str]:
    warnings = []
    if len(set(password)) <= 2 and password:
        warnings.append("The password uses only one or two distinct characters.")
    if password and len(set(password)) / len(password) < 0.35:
        warnings.append("The password contains substantial character repetition.")
    if len(password) >= 4 and password == password[:1] * len(password):
        warnings.append("The password repeats a single character.")
    if password and password.isalpha() and password.islower():
        warnings.append("Only lowercase letters are used.")
    return warnings
