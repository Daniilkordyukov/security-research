"""Build reports that never contain the submitted password."""
from datetime import datetime, timezone
from core.strength import analyze_password
from core.crack_time import estimate_time
from security.privacy import privacy_notice

def build_report(password: str) -> dict:
    analysis = analyze_password(password)
    return {
        "application": "PASSWORD SECURITY ANALYZER ULTIMATE PRO",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "analysis": analysis,
        "time_estimate": estimate_time(password),
        "privacy": privacy_notice(),
        "note": "The source password is intentionally excluded from this report."
    }
