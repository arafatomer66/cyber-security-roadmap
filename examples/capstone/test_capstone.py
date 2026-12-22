import json
import unittest

import app
from attack import attack
from detect import detect


def quiet(text):
    pass


class Capstone(unittest.TestCase):
    def test_attack_works_then_fails(self):
        self.assertEqual(attack(app.find_vulnerable, quiet), 2)
        self.assertEqual(attack(app.find_fixed, quiet), 0)

    def test_owner_can_still_read_their_own(self):
        self.assertEqual(app.find_fixed(app.make_db(), "sadia", 1002), (1002, "sadia", 1450))

    def test_detection_on_the_sample(self):
        with open("sample.log") as f:
            events = [json.loads(line) for line in f]
        self.assertEqual(detect(events), [{"user": "sadia", "invoices": 12, "refused": 11}])

    def test_detection_works_on_the_vulnerable_version_too(self):
        events = [{"ts": i, "user": "x", "invoice": 1000 + i, "status": 200} for i in range(8)]
        self.assertEqual(detect(events), [{"user": "x", "invoices": 8, "refused": 0}])


if __name__ == "__main__":
    unittest.main()
