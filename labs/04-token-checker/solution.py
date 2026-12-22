import base64
import hashlib
import hmac
import json
import math


class BadToken(Exception):
    pass


def b64encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64decode(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sign(message, key):
    return hmac.new(key, message.encode(), hashlib.sha256).digest()


def make_token(claims, key, alg="HS256"):
    header = b64encode(json.dumps({"alg": alg, "typ": "JWT"}).encode())
    body = b64encode(json.dumps(claims).encode())
    return f"{header}.{body}.{b64encode(sign(f'{header}.{body}', key))}"


def is_time(value):
    """Python's JSON reader accepts NaN, and NaN is never smaller than now."""
    return type(value) in (int, float) and math.isfinite(value)


def verify(token, key, issuer, audience, now):
    try:
        header_part, body_part, signature_part = token.split(".")
        header = json.loads(b64decode(header_part))
        signature = b64decode(signature_part)
    except (ValueError, RecursionError):
        raise BadToken("not a readable token")
    if not isinstance(header, dict) or header.get("alg") != "HS256":
        raise BadToken("unexpected algorithm")
    if not hmac.compare_digest(signature, sign(f"{header_part}.{body_part}", key)):
        raise BadToken("bad signature")

    try:
        claims = json.loads(b64decode(body_part))
    except (ValueError, RecursionError):
        raise BadToken("unreadable claims")
    if not isinstance(claims, dict):
        raise BadToken("unreadable claims")
    if claims.get("iss") != issuer:
        raise BadToken("wrong issuer")
    aud = claims.get("aud")
    if audience not in (aud if isinstance(aud, list) else [aud]):
        raise BadToken("wrong audience")
    if not is_time(claims.get("exp")) or claims["exp"] <= now:
        raise BadToken("expired or no expiry")
    if "nbf" in claims and (not is_time(claims["nbf"]) or claims["nbf"] > now):
        raise BadToken("not valid yet")
    return claims
