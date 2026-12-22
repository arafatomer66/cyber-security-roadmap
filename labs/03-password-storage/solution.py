import hashlib
import hmac
import secrets
import time

if not hasattr(hashlib, "scrypt"):
    raise SystemExit("This Python has no scrypt (common with the one Apple ships). "
                     "Install Python from python.org or Homebrew, then run this again.")

# n is the work factor. This setting uses about 16 MB of memory for each guess.
SCRYPT = dict(n=2**14, r=8, p=5, dklen=32)


def crack_sha256(target, words):
    for word in words:
        if hashlib.sha256(word.encode()).hexdigest() == target:
            return word
    return None


def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password, stored):
    salt_hex, digest_hex = stored.split("$")
    digest = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt_hex), **SCRYPT)
    return hmac.compare_digest(digest, bytes.fromhex(digest_hex))


def timing():
    start = time.perf_counter()
    for i in range(100_000):
        hashlib.sha256(str(i).encode()).hexdigest()
    fast = (time.perf_counter() - start) / 100_000
    start = time.perf_counter()
    hash_password("example")
    slow = time.perf_counter() - start
    print(f"One scrypt guess takes as long as about {slow / fast:,.0f} SHA-256 guesses")


if __name__ == "__main__":
    timing()
