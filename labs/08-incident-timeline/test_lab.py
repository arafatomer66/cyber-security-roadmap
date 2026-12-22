import importlib
import os
import unittest
from datetime import timedelta

lab = importlib.import_module(os.environ.get("LAB", "starter"))


class Timeline(unittest.TestCase):
    def setUp(self):
        self.events = lab.timeline(
            lab.load_mail("mail.csv"), lab.load_sso("sso.jsonl"), lab.load_files("files.log"))

    def test_everything_is_there_in_order(self):
        times = [e["time"] for e in self.events]
        self.assertEqual(len(times), 12)
        self.assertEqual(times, sorted(times))

    def test_all_times_are_utc(self):
        self.assertTrue(all(e["time"].utcoffset() == timedelta(0) for e in self.events))
        first_mail = next(e for e in self.events if e["source"] == "mail")
        self.assertEqual(first_mail["time"].strftime("%H:%M"), "02:12")

    def test_click_comes_before_attacker_login(self):
        actions = [e["action"] for e in self.events]
        click = next(i for i, a in enumerate(actions) if a.startswith("clicked"))
        login = next(i for i, e in enumerate(self.events) if e["ip"] == "203.0.113.77")
        self.assertLess(click, login)

    def test_scope(self):
        ips = lab.attacker_ips(self.events, "sadia", {"192.168.10.21"})
        self.assertEqual(ips, ["203.0.113.77"])
        self.assertEqual(lab.scope(self.events, ips), ["karim", "sadia"])

    def test_exact_utc_time_from_each_source(self):
        def when(source, text):
            event = next(e for e in self.events if e["source"] == source and text in e["action"])
            return event["time"].strftime("%Y-%m-%d %H:%M:%S")
        self.assertEqual(when("mail", "clicked"), "2026-03-03 02:20:30")
        self.assertEqual(when("sso", "new MFA"), "2026-03-03 02:28:00")
        self.assertEqual(when("files", "customer-export"), "2026-03-03 02:44:00", "this line has +06:00 in it")
        self.assertEqual(when("files", "supplier"), "2026-03-03 02:41:10")


if __name__ == "__main__":
    unittest.main()
