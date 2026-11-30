"""Optional Have I Been Pwned range API client using k-anonymity.

Only the first five hexadecimal SHA-1 characters are sent. The full password and
full digest are never transmitted. This feature requires explicit user action.
"""
import hashlib
import urllib.request

API_URL = "https://api.pwnedpasswords.com/range/"

def check_pwned_password(password: str, timeout=8) -> dict:
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]
    request = urllib.request.Request(
        API_URL + prefix,
        headers={"Add-Padding": "true", "User-Agent": "PasswordSecurityAnalyzer/1.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(2_000_000).decode("ascii", errors="strict")
        for line in body.splitlines():
            parts = line.strip().split(":")
            if len(parts) == 2 and parts[0].upper() == suffix:
                return {"available": True, "found": True, "count": int(parts[1]),
                        "transmitted": "First five hexadecimal characters of SHA-1 digest only."}
        return {"available": True, "found": False, "count": 0,
                "transmitted": "First five hexadecimal characters of SHA-1 digest only."}
    except Exception:
        return {"available": False, "found": None, "count": None,
                "transmitted": "No password or digest was intentionally sent; request failed."}
