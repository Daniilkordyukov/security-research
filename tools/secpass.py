import hashlib
import math
import random
import string
import time

COMMON_PASSWORDS = {
    "123456", "password", "12345678", "qwerty", "123456789",
    "12345", "1234", "111111", "1234567", "dragon", "admin", "letmein"
}

def calculate_entropy(password: str) -> float:
    charset_size = 0
    if any(c.islower() for c in password):
        charset_size += 26
    if any(c.isupper() for c in password):
        charset_size += 26
    if any(c.isdigit() for c in password):
        charset_size += 10
    if any(c in string.punctuation for c in password):
        charset_size += 32

    if charset_size == 0:
        return 0.0
    return round(len(password) * math.log2(charset_size), 2)

def estimate_crack_time(entropy: float) -> str:
    guesses_per_second = 10_000_000_000  # Modern GPU cluster (~10B hashes/sec)
    total_combinations = 2 ** entropy
    seconds = total_combinations / guesses_per_second

    if seconds < 1:
        return "Instant (< 1 second)"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds // 86400)} days"
    else:
        years = int(seconds // 31536000)
        return f"{years:,} years" if years < 1_000_000 else "Centuries (Practically uncrackable)"

def generate_secure_password(length: int = 16) -> str:
    if length < 8:
        length = 8
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    while True:
        pwd = ''.join(random.SystemRandom().choice(alphabet) for _ in range(length))
        if (any(c.islower() for c in pwd) and
                any(c.isupper() for c in pwd) and
                any(c.isdigit() for c in pwd) and
                any(c in "!@#$%^&*()-_=+" for c in pwd)):
            return pwd

def hash_password(password: str) -> dict:
    return {
        "MD5": hashlib.md5(password.encode()).hexdigest(),
        "SHA-256": hashlib.sha256(password.encode()).hexdigest()
    }

def audit_password(password: str):
    print("\n--- [ SECURITY AUDIT REPORT ] ---")
    if password.lower() in COMMON_PASSWORDS:
        print("[CRITICAL] Password found in top leaked passwords list!")

    entropy = calculate_entropy(password)
    crack_time = estimate_crack_time(entropy)
    hashes = hash_password(password)

    print(f"[*] Length:          {len(password)} characters")
    print(f"[*] Entropy:         {entropy} bits")
    print(f"[*] Est. Crack Time: {crack_time}")
    print(f"[*] MD5 Hash:        {hashes['MD5']}")
    print(f"[*] SHA-256 Hash:    {hashes['SHA-256']}")

    if entropy < 40:
        print("[!] Verdict:         WEAK - Vulnerable to brute-force attacks.")
    elif entropy < 65:
        print("[!] Verdict:         MODERATE - Acceptable for low-risk accounts.")
    else:
        print("[+] Verdict:         STRONG - Resistant to brute-force attacks.")
    print("---------------------------------\n")

def main():
    banner = """
    =============================================
       SECPASS v1.0 - Password Security Toolkit
    =============================================
    """
    print(banner)
    while True:
        print("1. Audit an existing password")
        print("2. Generate a cryptographically strong password")
        print("3. Exit")
        choice = input("\nSelect an option [1-3]: ").strip()

        if choice == "1":
            pwd = input("Enter password to audit: ")
            audit_password(pwd)
        elif choice == "2":
            try:
                length = int(input("Enter desired length (default 16): ") or 16)
            except ValueError:
                length = 16
            new_pwd = generate_secure_password(length)
            print(f"\n[+] Generated Password: {new_pwd}")
            audit_password(new_pwd)
        elif choice == "3":
            print("Exiting toolkit. Stay safe!")
            time.sleep(0.5)
            break
        else:
            print("[!] Invalid choice. Please select 1, 2, or 3.\n")

if __name__ == "__main__":
    main()
