import base64
import hashlib
import hmac
import json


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


def verify(token, key, issuer, audience, now):
    """Return the claims if every check passes, otherwise raise BadToken."""
    # TODO: the five checks in the README, in order
    raise NotImplementedError
