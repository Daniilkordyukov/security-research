"""Cryptographic digest and password-storage demonstrations."""
import hashlib
import hmac

SUPPORTED = {
    "sha256": lambda b: hashlib.sha256(b).hexdigest(),
    "sha512": lambda b: hashlib.sha512(b).hexdigest(),
    "sha3_256": lambda b: hashlib.sha3_256(b).hexdigest(),
    "sha3_512": lambda b: hashlib.sha3_512(b).hexdigest(),
    "blake2b": lambda b: hashlib.blake2b(b).hexdigest(),
    "blake2s": lambda b: hashlib.blake2s(b).hexdigest(),
}

def digest_text(text: str, algorithm="sha256") -> str:
    if algorithm not in SUPPORTED:
        raise ValueError("Unsupported digest algorithm.")
    return SUPPORTED[algorithm](text.encode("utf-8"))

def compare_texts(first: str, second: str, algorithm="sha256") -> dict:
    a, b = digest_text(first, algorithm), digest_text(second, algorithm)
    return {"first_digest": a, "second_digest": b,
            "equal": hmac.compare_digest(a, b),
            "digest_length": len(a)}

def argon2id_hash(password: str) -> str:
    try:
        from argon2 import PasswordHasher
    except ImportError as exc:
        raise RuntimeError("Install argon2-cffi to use the Argon2id demonstration.") from exc
    return PasswordHasher().hash(password)

def argon2id_verify(password: str, encoded_hash: str) -> bool:
    try:
        from argon2 import PasswordHasher
        from argon2.exceptions import VerifyMismatchError, VerificationError
    except ImportError as exc:
        raise RuntimeError("Install argon2-cffi to use the Argon2id demonstration.") from exc
    try:
        return PasswordHasher().verify(encoded_hash, password)
    except (VerifyMismatchError, VerificationError):
        return False
