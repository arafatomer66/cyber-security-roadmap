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

    def test_threshold_and_window_are_used(self):
        lines = [line(f"08:00:0{i}", "Failed") for i in range(3)] + [line("08:02:00", "Accepted")]
        self.assertEqual(lab.find_breakins(lines), [])
        self.assertEqual(len(lab.find_breakins(lines, threshold=3)), 1)
        self.assertEqual(lab.find_breakins(lines, threshold=3, window_minutes=1), [])

    def test_failures_from_elsewhere_do_not_count(self):
        lines = [line(f"08:00:0{i}", "Failed", ip="198.51.100.1") for i in range(6)]
        self.assertEqual(lab.find_breakins(lines + [line("08:01:00", "Accepted")]), [])

    def test_username_cannot_fake_the_address(self):
        evil = ("2026-03-02T08:00:00 web1 sshd[1]: Failed password for invalid user "
                "x from 192.168.10.21 port 22 ssh2 from 203.0.113.9 port 4000 ssh2")
        self.assertEqual(lab.parse_line(evil)["ip"], "203.0.113.9")

    def test_an_ordinary_login_does_not_reset_the_count(self):
        lines = ([line(f"08:00:0{i}", "Failed") for i in range(4)] + [line("08:00:10", "Accepted")]
                 + [line(f"08:00:2{i}", "Failed") for i in range(4)] + [line("08:00:30", "Accepted")])
        self.assertEqual([h["time"].second for h in lab.find_breakins(lines)], [30],
                         "the attacker logged in to their own account in between")

    def test_newer_ssh_and_key_logins(self):
        new = "2026-03-02T08:00:00 web1 sshd-session[7]: Accepted publickey for bob from 203.0.113.9 port 1 ssh2: ED25519 SHA256:abc"
        self.assertEqual(lab.parse_line(new)["ip"], "203.0.113.9")


if __name__ == "__main__":
    unittest.main()
