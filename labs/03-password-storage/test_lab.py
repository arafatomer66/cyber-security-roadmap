import hashlib
import importlib
import os
import unittest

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


if __name__ == "__main__":
    unittest.main()
