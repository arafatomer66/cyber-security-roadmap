import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def event(minute, service, encryption="0x12"):
    return {"time": f"2026-03-04T03:{minute:02}:00", "account": "x",
            "service": service, "encryption": encryption, "ip": "10.0.0.1"}


class KerberoastHunt(unittest.TestCase):
    def test_finds_the_attacker_only(self):
        found = lab.hunt(lab.load("events.jsonl"))
        self.assertEqual(list(found), ["karim"])
        self.assertTrue(found["karim"]["rc4"])
        self.assertEqual(found["karim"]["services"],
                         ["svc-files", "svc-intranet", "svc-print", "svc-reports", "svc-sql"])

    def test_aes_only_is_still_found(self):
        found = lab.hunt([event(i, f"svc-{i}") for i in range(4)])
        self.assertFalse(found["x"]["rc4"])

    def test_computers_do_not_count(self):
        self.assertEqual(lab.hunt([event(1, f"PC{i}$") for i in range(9)]), {})

    def test_slow_requests_are_outside_the_window(self):
        self.assertEqual(lab.hunt([event(i * 10, f"svc-{i}") for i in range(5)]), {})

    def test_order_does_not_matter(self):
        events = [event(i, f"svc-{i}") for i in (3, 0, 2, 1)]
        self.assertIn("x", lab.hunt(events))


if __name__ == "__main__":
    unittest.main()
