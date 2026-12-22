# Lab 4: Token checker

Apps trust tokens. This lab is every check that has to pass before they should.

## Your job

`make_token` in `starter.py` is done for you. Write `verify(token, key, issuer, audience, now)`. It returns the claims, or raises `BadToken` when:

1. the token doesn't have three readable parts
2. the algorithm isn't exactly `HS256` (never let the token choose)
3. the signature is wrong
4. the issuer or audience isn't the one you expect
5. it has expired, or `exp` is missing or isn't a normal number
6. it has an `nbf` (not before) time that's still in the future

Check the signature **before** you believe any claim.

## Think about

- Python reads `{"exp": NaN}` without complaint, and `NaN <= now` is `False`. What does that do to a careless check?
- What happens if you accept `"alg": "none"`?
- Read a token's middle part without the key. What does that tell you about putting secrets in it?
- The token is valid but the user was fired an hour ago. Now what?

In real projects use a maintained library. The point here is knowing what to ask it to check.
