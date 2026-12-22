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
    """Return the word whose SHA-256 hex digest equals target, or None."""
    # TODO
    raise NotImplementedError


def hash_password(password):
    """Return "salt_hex$hash_hex" using scrypt and a new random salt."""
    # TODO: secrets.token_bytes(16), then hashlib.scrypt(password_bytes, salt=salt, **SCRYPT)
    raise NotImplementedError


def verify_password(password, stored):
    # TODO: hash again with the stored salt, then hmac.compare_digest
    raise NotImplementedError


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
