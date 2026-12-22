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
        self.assertEqual(list(found), ["imran"])
        self.assertTrue(found["imran"]["rc4"])
        self.assertEqual(found["imran"]["services"],
                         ["svc-files", "svc-intranet", "svc-print", "svc-reports", "svc-sql"])

    def test_aes_only_is_still_found(self):
        found = lab.hunt([event(i, f"svc-{i}") for i in range(4)])
        self.assertFalse(found["x"]["rc4"])

    def test_computers_do_not_count(self):
        self.assertEqual(lab.hunt([event(1, f"PC{i}$") for i in range(9)]), {})
        self.assertEqual(lab.hunt([event(1, s) for s in ("svc-a", "svc-b", "svc-c", "krbtgt")]), {})

    def test_slow_requests_are_outside_the_window(self):
        self.assertEqual(lab.hunt([event(i * 10, f"svc-{i}") for i in range(5)]), {})

    def test_window_slides(self):
        self.assertIn("x", lab.hunt([event(m, f"svc-{m}") for m in (3, 4, 6, 7)]))

    def test_same_service_again_is_not_a_new_service(self):
        self.assertEqual(lab.hunt([event(i, "svc-sql") for i in range(5)]), {})

    def test_order_does_not_matter(self):
        events = [event(i, f"svc-{i}") for i in (3, 0, 2, 1)]
        self.assertIn("x", lab.hunt(events))

    def test_settings_are_used(self):
        events = [event(m, f"svc-{m}") for m in (0, 4, 8)]
        self.assertEqual(lab.hunt(events), {})
        self.assertEqual(lab.hunt(events, min_services=3), {})
        self.assertIn("x", lab.hunt(events, min_services=3, window_minutes=8))

    def test_only_what_is_inside_the_window(self):
        found = lab.hunt([event(i, f"svc-{i}") for i in range(4)] + [event(40, "svc-late", "0x17")])
        self.assertEqual(found, {"x": {"services": ["svc-0", "svc-1", "svc-2", "svc-3"], "rc4": False}})


if __name__ == "__main__":
    unittest.main()
