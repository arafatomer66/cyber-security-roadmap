import hashlib
import importlib
import os
import random
import unittest
from unittest import mock

lab = importlib.import_module(os.environ.get("LAB", "starter"))
WORDS = ["123456", "password", "dragon", "letmein"]


class PasswordStorage(unittest.TestCase):
    def test_cracks_weak_password(self):
        self.assertEqual(lab.crack_sha256(hashlib.sha256(b"dragon").hexdigest(), WORDS), "dragon")

    def test_unknown_password(self):
        target = hashlib.sha256(b"correct horse battery").hexdigest()
        self.assertIsNone(lab.crack_sha256(target, WORDS))

    def test_same_password_different_hash(self):
        self.assertNotEqual(lab.hash_password("dragon"), lab.hash_password("dragon"))

    def test_verify(self):
        stored = lab.hash_password("dragon")
        self.assertTrue(lab.verify_password("dragon", stored))
        self.assertFalse(lab.verify_password("Dragon", stored))

    def test_really_uses_scrypt_with_a_salt(self):
        salt_hex, digest_hex = lab.hash_password("dragon").split("$")
        salt = bytes.fromhex(salt_hex)
        self.assertEqual(len(salt), 16)
        self.assertEqual(digest_hex, hashlib.scrypt(b"dragon", salt=salt, **lab.SCRYPT).hex())

    def test_compares_in_constant_time(self):
        stored = lab.hash_password("dragon")
        compare = mock.Mock(return_value=True)
        with mock.patch("hmac.compare_digest", compare), mock.patch("secrets.compare_digest", compare), \
                mock.patch.object(lab, "compare_digest", compare, create=True):
            lab.verify_password("dragon", stored)
        self.assertTrue(compare.called, "use hmac.compare_digest or secrets.compare_digest")

    def test_salt_cannot_be_predicted(self):
        random.seed(1)
        first = lab.hash_password("dragon")
        random.seed(1)
        self.assertNotEqual(first, lab.hash_password("dragon"), "use secrets, not random")


if __name__ == "__main__":
    unittest.main()
