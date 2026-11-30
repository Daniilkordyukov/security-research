"""Conservative password quality scoring."""
from core.entropy import theoretical_entropy, structural_warnings
from core.password_patterns import inspect_patterns

def analyze_password(password: str) -> dict:
    if not isinstance(password, str):
        raise TypeError("Password must be a string.")
    if len(password) > 4096:
        raise ValueError("Password exceeds the 4096-character analysis limit.")
    entropy = theoretical_entropy(password)
    findings = inspect_patterns(password)
    warnings = structural_warnings(password)
    score = min(100, round(entropy * 1.35))
    penalties = {"CRITICAL": 65, "HIGH": 35, "MEDIUM": 15}
    for item in findings:
        score -= penalties.get(item["level"], 0)
    score -= min(25, len(warnings) * 8)
    if len(password) < 12: score -= 20
    elif len(password) < 16: score -= 8
    score = max(0, min(100, score))
    if any(x["level"] == "CRITICAL" for x in findings): level = "CRITICAL"
    elif score < 35: level = "HIGH"
    elif score < 60: level = "MEDIUM"
    elif score < 80: level = "LOW"
    else: level = "SAFE"
    recommendations = []
    if len(password) < 16: recommendations.append("Prefer a unique password or passphrase of at least 16 characters.")
    if findings[0]["level"] != "SAFE": recommendations.append("Avoid common words, keyboard patterns, sequences, and predictable endings.")
    if warnings: recommendations.append("Use a less repetitive and less predictable structure.")
    recommendations.append("Use a unique password for every account and enable multi-factor authentication.")
    return {
        "score": score, "level": level, "length": len(password),
        "theoretical_entropy_bits": round(entropy, 2),
        "findings": findings, "warnings": warnings,
        "recommendations": list(dict.fromkeys(recommendations)),
        "disclaimer": "This heuristic score is not a guarantee and does not model every password-guessing strategy."
    }
