import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


class Shop(unittest.TestCase):
    def setUp(self):
        self.db = lab.make_db()

    def tearDown(self):
        self.db.close()

    def test_1_you_bypassed_login(self):
        self.assertEqual(lab.login_bad(self.db, lab.LOGIN_BYPASS, "wrong"), "admin")

    def test_1_you_read_someone_elses_order(self):
        self.assertEqual(lab.get_order_bad(self.db, 2, lab.OTHERS_ORDER), "server rack")

    def test_2_login_fixed(self):
        self.assertEqual(lab.login(self.db, "sadia", "tea-and-rain"), "sadia")
        self.assertIsNone(lab.login(self.db, "sadia", "wrong"))
        for attack in ("admin' --", "admin'/*", "' OR 1=1 --"):
            self.assertIsNone(lab.login(self.db, attack, "wrong"))
        self.assertIsNone(lab.login(self.db, "admin", "' OR '1'='1"))

    def test_2_orders_fixed(self):
        self.assertEqual(lab.get_order(self.db, 2, 101), "notebook")
        self.assertIsNone(lab.get_order(self.db, 2, 100))
        self.assertIsNone(lab.get_order(self.db, 2, 999))


if __name__ == "__main__":
    unittest.main()
