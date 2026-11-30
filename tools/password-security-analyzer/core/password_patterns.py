"""Heuristic pattern checks. These checks are signals, not proof of compromise."""
import re
from database.common_passwords import COMMON_PASSWORDS
from database.pattern_database import KEYBOARD_ROWS, SEQUENTIAL, COMMON_SUFFIXES, SERVICE_WORDS, LEET_TABLE

def inspect_patterns(password: str) -> list[dict]:
    if not password:
        return [{"level": "CRITICAL", "message": "Password is empty."}]
    findings = []
    normalized = password.casefold()
    de_leeted = normalized.translate(LEET_TABLE)
    if normalized in COMMON_PASSWORDS or de_leeted in COMMON_PASSWORDS:
        findings.append({"level": "CRITICAL", "message": "Matches a common weak-password entry."})
    if len(set(password)) == 1:
        findings.append({"level": "CRITICAL", "message": "Contains one repeated character only."})
    if any(row in normalized or row[::-1] in normalized for row in KEYBOARD_ROWS):
        findings.append({"level": "HIGH", "message": "Contains a keyboard-row sequence."})
    if any(seq[i:i+4] in normalized or seq[i:i+4][::-1] in normalized
           for seq in SEQUENTIAL for i in range(max(0, len(seq)-3))):
        findings.append({"level": "HIGH", "message": "Contains a sequential character run."})
    if any(normalized.endswith(s) for s in COMMON_SUFFIXES):
        findings.append({"level": "MEDIUM", "message": "Ends with a predictable suffix."})
    if any(word in normalized for word in SERVICE_WORDS):
        findings.append({"level": "MEDIUM", "message": "Contains a popular service or product name."})
    if re.search(r"(.)\1{2,}", password):
        findings.append({"level": "MEDIUM", "message": "Contains three or more repeated characters in a row."})
    if not findings:
        findings.append({"level": "SAFE", "message": "No known local weak patterns were detected."})
    return findings
