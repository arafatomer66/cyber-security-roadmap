import importlib
import json
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))
KEY = b"lab-key-not-a-real-secret"
GOOD = {"sub": "sadia", "iss": "https://login.example", "aud": "shop", "exp": 2000}


class TokenChecker(unittest.TestCase):
    def check(self, token):
        return lab.verify(token, KEY, "https://login.example", "shop", now=1000)

    def rejects(self, token):
        with self.assertRaises(lab.BadToken):
            self.check(token)

    def test_good(self):
        self.assertEqual(self.check(lab.make_token(GOOD, KEY))["sub"], "sadia")

    def test_garbage(self):
        for bad in ("", "hello", "a.b", "a.b.c", "!!.!!.!!"):
            self.rejects(bad)

    def test_alg_none(self):
        self.rejects(lab.make_token(GOOD, KEY, alg="none"))
        header, body, _ = lab.make_token(GOOD, KEY, alg="none").split(".")
        self.rejects(f"{header}.{body}.")

    def test_tampered(self):
        header, _, signature = lab.make_token(GOOD, KEY).split(".")
        body = lab.b64encode(json.dumps(dict(GOOD, sub="admin")).encode())
        self.rejects(f"{header}.{body}.{signature}")

    def test_wrong_key(self):
        self.rejects(lab.make_token(GOOD, b"other"))

    def test_wrong_issuer_or_audience(self):
        self.rejects(lab.make_token(dict(GOOD, iss="https://evil.example"), KEY))
        self.rejects(lab.make_token(dict(GOOD, aud="bank"), KEY))

    def test_expiry(self):
        self.rejects(lab.make_token(dict(GOOD, exp=999), KEY))
        self.rejects(lab.make_token({k: v for k, v in GOOD.items() if k != "exp"}, KEY))


if __name__ == "__main__":
    unittest.main()
