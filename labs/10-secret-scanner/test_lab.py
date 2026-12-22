import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))

# Built from pieces so real scanners don't flag this file. None of these are real.
FAKE_AWS = "AKIA" + "IOSFODNN7EXAMPLE"
FAKE_TOKEN = "q7Rz" + "P2mXv9Lk" + "T4wBn8Ys"
PEM = "-----BEGIN RSA " + "PRIVATE KEY-----"


class SecretScanner(unittest.TestCase):
    def test_entropy(self):
        self.assertAlmostEqual(lab.entropy("aaaa"), 0)
        self.assertAlmostEqual(lab.entropy("abcd"), 2)

    def test_finds_each_kind(self):
        text = f'name = "shop"\naws_id = {FAKE_AWS}\n{PEM}\napi_token: "{FAKE_TOKEN}"'
        self.assertEqual(lab.scan(text),
                         [(2, "AWS_KEY_ID"), (3, "PRIVATE_KEY"), (4, "GENERIC_SECRET")])

    def test_json_style(self):
        self.assertEqual(lab.scan('{"API_KEY": "%s"}' % FAKE_TOKEN), [(1, "GENERIC_SECRET")])

    def test_stays_quiet(self):
        for line in ('password = "aaaaaaaaaaaaaaaaaaaa"',
                     'token = os.environ["API_TOKEN"]',
                     'title = "The quick brown fox jumps over"',
                     f'api_key = "{FAKE_TOKEN}"  # scan:ignore test value'):
            self.assertEqual(lab.scan(line), [], line)

    def test_ignore_works_for_every_rule(self):
        self.assertEqual(lab.scan(f"id = {FAKE_AWS}  # scan:ignore docs example"), [])

    def test_short_values_are_left_alone(self):
        self.assertEqual(lab.scan('pin_token = "q7RzP2mXv9LkT4w"'), [])

    def test_first_rule_wins(self):
        self.assertEqual(lab.scan(f'secret_key = "{FAKE_AWS}"'), [(1, "AWS_KEY_ID")])
        self.assertEqual(lab.scan(f'private_key = "{PEM}"'), [(1, "PRIVATE_KEY")])

    def test_entropy_limit(self):
        self.assertEqual(lab.scan('api_key = "abcdefghijabcdef"'), [], "3.25 bits is under the limit of 3.5")


if __name__ == "__main__":
    unittest.main()
