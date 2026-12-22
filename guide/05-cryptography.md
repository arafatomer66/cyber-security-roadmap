# 05. Cryptography

> **Time:** 20 to 24 hours · **Before this:** module 04 · **You'll be able to:** choose the right tool for the job and spot misuse

You don't need the maths. You need to know which tool does what, and that real systems rarely fail because someone broke AES. They fail because of how it was used.

## Which tool for which job

| You want to | Use | Not |
|---|---|---|
| Check a file didn't change by accident | SHA-256 | MD5, SHA-1 |
| Check nobody tampered with a message | HMAC, or a digital signature | A plain hash |
| Encrypt data | AES-GCM or ChaCha20-Poly1305 | AES in ECB mode |
| Store passwords | Argon2id, scrypt or bcrypt | SHA-256, encryption |
| Agree a key with a stranger | Elliptic curve Diffie Hellman | Your own idea |
| Prove who sent something | Ed25519, ECDSA or RSA-PSS signatures | A shared password |
| Protect traffic | TLS 1.3, or 1.2 configured well | SSL, TLS 1.0 and 1.1 |

**Encoding is not encryption.** Base64 can be reversed by anyone. People still hide secrets in it.

## Symmetric and asymmetric

Symmetric means one shared key: fast, but you have to share it safely. Asymmetric means a public and a private key: slower, but it solves the sharing problem. TLS uses both. Asymmetric to agree a key and prove identity, then symmetric for the data.

## Passwords

A good password hash is **slow on purpose** and **salted**. The salt makes two people with the same password get different hashes, so precomputed tables are useless. The slowness turns billions of guesses a second into a crawl. You'll see it yourself in [Lab 3](../labs/03-password-storage/README.md).

## Certificates

A certificate says "this public key belongs to this name", signed by an authority your computer already trusts. When you check one, look at: the name, the dates, the chain, and whether it's been revoked.

```bash
openssl s_client -connect example.com:443 -servername example.com </dev/null \
  | openssl x509 -noout -subject -issuer -dates
```

## Classic mistakes

- Keys and passwords committed to git
- Reusing a nonce with AES-GCM, which breaks it badly
- Using normal random functions for tokens. In Python use `secrets`, not `random`
- Comparing secrets with `==`. Use a constant time compare such as `hmac.compare_digest`
- Turning off certificate checks "just for testing" and shipping it

## Post quantum, briefly

A large enough quantum computer would break today's RSA and elliptic curve methods. NIST published replacements in 2024: ML-KEM (FIPS 203) for key agreement, ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for signatures. The practical job now is an inventory: where do we use crypto, and could we swap it? Data that must stay secret for many years is the urgent part, because it can be recorded today and decrypted later.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [Crypto 101](https://www.crypto101.io/), free book | Up to and including public key encryption | 8 |
| [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | All of it | 1 |
| [Cryptopals](https://cryptopals.com/) | Set 1 | 8 |
| Lab 3 and the exercises below |  | 5 |

## Do this

1. [Lab 3: Password storage](../labs/03-password-storage/README.md)
2. Do the first set of cryptopals challenges
3. Inspect the certificates of three sites you use

## You're ready to move on when

- You can explain hash, HMAC, encryption and signature to a developer, with one use for each
- You can say why SHA-256 is a bad way to store passwords
