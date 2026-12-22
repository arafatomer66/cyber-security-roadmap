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

    def test_only_hs256(self):
        for alg in ("HS512", "RS256", "hs256", "", None):
            self.rejects(lab.make_token(GOOD, KEY, alg=alg))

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

    def test_expiry_must_be_a_real_number(self):
        for bad in (float("nan"), float("inf"), "9999", None):
            self.rejects(lab.make_token(dict(GOOD, exp=bad), KEY))

    def test_not_before(self):
        self.rejects(lab.make_token(dict(GOOD, nbf=1500), KEY))
        self.assertEqual(self.check(lab.make_token(dict(GOOD, nbf=500), KEY))["sub"], "sadia")

    def test_audience_must_match_exactly(self):
        for wrong in ("shop-admin", "my shop", ["bank", "shop-admin"], None, {"shop": 1}):
            self.rejects(lab.make_token(dict(GOOD, aud=wrong), KEY))
        self.assertEqual(self.check(lab.make_token(dict(GOOD, aud=["bank", "shop"]), KEY))["sub"], "sadia")


if __name__ == "__main__":
    unittest.main()
