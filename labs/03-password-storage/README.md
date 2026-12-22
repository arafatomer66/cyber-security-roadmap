# Lab 3: Password storage

See for yourself why "we hash passwords with SHA-256" is a bad answer.

## Your job

Fill in `starter.py`:

1. `crack_sha256(target, words)`: find the word whose SHA-256 matches. This is what attackers do with a stolen database
2. `hash_password(password)`: scrypt with a fresh 16 byte random salt, returned as `salt_hex$hash_hex`
3. `verify_password(password, stored)`: compare in constant time

Then run `python3 starter.py` to time both kinds of hash.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Cracking</summary>

Hash each word the same way and compare: `hashlib.sha256(word.encode()).hexdigest()`.

</details>

<details markdown="1">
<summary>Storing</summary>

`.hex()` turns bytes into text, `bytes.fromhex()` turns it back. Put a `$` in between and use `split("$")` later.

</details>

## Think about

- How many SHA-256 guesses fit in the time of one scrypt guess? Attackers with graphics cards are far faster than your laptop
- Two users pick the same password. What does each method show an attacker?
- You inherit a database full of SHA-256 hashes. How do you upgrade without resetting everyone?

Real projects should use a maintained library with Argon2id, scrypt or bcrypt, and current OWASP settings.
