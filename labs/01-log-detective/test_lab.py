import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))
with open("auth.log") as f:
    LOG = f.readlines()


def line(time, result, ip="203.0.113.9"):
    return f"2026-03-02T{time} web1 sshd[1]: {result} password for bob from {ip} port 1 ssh2"


class LogDetective(unittest.TestCase):
    def test_parses_invalid_user(self):
        self.assertEqual(lab.parse_line(LOG[3])["user"], "admin")

    def test_ignores_other_lines(self):
        self.assertIsNone(lab.parse_line(LOG[10]))

    def test_counts(self):
        counts = lab.failed_by_ip(LOG)
        self.assertEqual((counts["203.0.113.50"], counts["198.51.100.7"]), (6, 3))

    def test_finds_only_the_breakin(self):
        hits = lab.find_breakins(LOG)
        self.assertEqual([(h["ip"], h["user"]) for h in hits], [("203.0.113.50", "deploy")])

    def test_old_failures_do_not_count(self):
        lines = [line(f"08:00:0{i}", "Failed") for i in range(5)] + [line("09:00:00", "Accepted")]
        self.assertEqual(lab.find_breakins(lines), [])


if __name__ == "__main__":
    unittest.main()
