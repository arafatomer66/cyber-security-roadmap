import json
import unittest

import app
from attack import attack
from detect import detect


def quiet(text):
    pass


class Capstone(unittest.TestCase):
    def test_attack_works_then_fails(self):
        self.assertEqual(attack(app.find_vulnerable, quiet)[0], 11)
        self.assertEqual(attack(app.find_fixed, quiet)[0], 0)

    def test_the_detection_catches_this_attack_on_both_versions(self):
        for find, refused in ((app.find_vulnerable, 0), (app.find_fixed, 11)):
            _, log = attack(find, quiet)
            self.assertEqual(detect(map(json.loads, log)), [{"user": "sadia", "invoices": 12, "refused": refused}])

    def test_owner_can_still_read_their_own(self):
        self.assertEqual(app.find_fixed(app.make_db(), "sadia", 1002), (1002, "sadia", 1070))

    def test_detection_on_the_sample(self):
        with open("sample.log") as f:
            events = [json.loads(line) for line in f]
        self.assertEqual(detect(events), [{"user": "sadia", "invoices": 12, "refused": 11}])

    def test_limits(self):
        def events(n, gap):
            return [{"ts": i * gap, "user": "x", "invoice": i, "status": 200} for i in range(n)]
        self.assertEqual(len(detect(events(8, 1))), 1)
        self.assertEqual(detect(events(7, 1)), [])
        self.assertEqual(detect(events(8, 20)), [])


if __name__ == "__main__":
    unittest.main()
