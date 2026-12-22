# Lab 4: Token checker

Apps trust tokens. This lab is every check that has to pass before they should.

## Your job

`make_token` in `starter.py` is done for you. Write `verify(token, key, issuer, audience, now)`. It returns the claims, or raises `BadToken` when:

1. the token doesn't have three readable parts
2. the algorithm isn't exactly `HS256` (never let the token choose)
3. the signature is wrong
4. the issuer or audience isn't exactly the one you expect. `aud` can be one name or a list of names
5. it has expired, or `exp` is missing or isn't a normal number
6. it has an `nbf` (not before) time that's still in the future

Check the signature **before** you believe any claim.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Never crash</summary>

Put the splitting and decoding inside one `try`, and turn any `ValueError` into `BadToken`. Check that the header and the claims are really dictionaries.

</details>

<details markdown="1">
<summary>Checking the signature</summary>

Sign the first two parts yourself, exactly as they arrived, and compare with `hmac.compare_digest`.

</details>

<details markdown="1">
<summary>Is it a normal number?</summary>

`isinstance(True, int)` is `True` in Python, so rule out `bool`. `math.isfinite` rules out `NaN` and infinity.

</details>

## Think about

- Python reads `{"exp": NaN}` without complaint, and `NaN <= now` is `False`. What does that do to a careless check?
- What happens if you accept `"alg": "none"`?
- Read a token's middle part without the key. What does that tell you about putting secrets in it?
- The token is valid but the user was fired an hour ago. Now what?

In real projects use a maintained library. The point here is knowing what to ask it to check.
