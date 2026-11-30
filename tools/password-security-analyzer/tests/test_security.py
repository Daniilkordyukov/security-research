from reports.report_generator import build_report
from security.privacy import redact

def test_report_excludes_password():
    secret = "NeverPutThisInAReport-123!"
    report = build_report(secret)
    assert secret not in str(report)

def test_redaction():
    assert redact({"password": "secret", "score": 4})["password"] == "[REDACTED]"

def test_weak_pattern_detection():
    from core.password_patterns import inspect_patterns
    assert any(x["level"] == "CRITICAL" for x in inspect_patterns("123456"))
