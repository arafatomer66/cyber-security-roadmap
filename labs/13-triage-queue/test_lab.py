import hashlib
import importlib
import os
import unittest

import siem

lab = importlib.import_module(os.environ.get("LAB", "starter"))

# Hashed, so you don't see the answers by accident
ANSWERS = ("fd3b54fcf00e b10f8c702ee0 78a3c5ea7048 18c6fe11153d 8f7ec8911167 "
           "8d8aa83284ba 78b3683fde14 96df6dd5e759 65afc85ee6b6 dcc6c3192b69")
CHAIN_ANSWER = "3b61e17bbd5a"


def digest(text):
    return hashlib.sha256(("quillmere " + text).encode()).hexdigest()[:12]


def run(name, table=None, rows=None):
    if table:
        db = siem.empty()
        siem.add(db, table, rows)
    else:
        db = siem.load()
    return sorted(row[0] for row in db.execute(lab.DETECTIONS[name]))


def signins(*rows):
    return [{"ts": ts, "user": user, "ip": ip, "result": result} for ts, user, ip, result in rows]


def five():
    return signins(*[(i * 60, f"u{i}", "x", "failure") for i in range(5)])


class Detect(unittest.TestCase):
    def test_password_spray(self):
        self.assertEqual(run("password_spray"), ["203.0.113.77"])
        self.assertEqual(run("password_spray", "signins", five()), ["x"])
        self.assertEqual(run("password_spray", "signins", five()[:4]), [])

    def test_password_spray_stays_quiet(self):
        one_user = signins(*[(i, "u", "x", "failure") for i in range(9)])
        slow = signins(*[(i * 1000, f"u{i}", "x", "failure") for i in range(5)])
        worked = signins(*[(i, f"u{i}", "x", "success") for i in range(9)])
        spread = signins(*[(i, f"u{i}", f"ip{i}", "failure") for i in range(9)])
        for name, rows in (("one user", one_user), ("too slow", slow), ("no failures", worked), ("many addresses", spread),
                           ("only MFA denials", [dict(r, result="mfa_denied") for r in five()])):
            with self.subTest(name):
                self.assertEqual(run("password_spray", "signins", rows), [])

    def test_mfa_fatigue(self):
        self.assertEqual(run("mfa_fatigue"), ["karim"])
        denied = [(i, "u", "x", "mfa_denied") for i in range(5)]
        self.assertEqual(run("mfa_fatigue", "signins", signins(*denied, (60, "u", "y", "success"))), ["u"])

    def test_mfa_fatigue_stays_quiet(self):
        denied = [(100 + i, "u", "x", "mfa_denied") for i in range(5)]
        for name, extra in (("no success", []), ("success came first", [(50, "u", "x", "success")]),
                            ("too late", [(2000, "u", "x", "success")]), ("someone else", [(110, "v", "x", "success")])):
            with self.subTest(name):
                self.assertEqual(run("mfa_fatigue", "signins", signins(*denied, *extra)), [])
        done = (200, "u", "x", "success")
        self.assertEqual(run("mfa_fatigue", "signins", signins(*denied[:4], done)), [], "four is under the limit")
        wrong_password = [(100 + i, "u", "x", "failure") for i in range(6)]
        self.assertEqual(run("mfa_fatigue", "signins", signins(*wrong_password, done)), [], "these aren't MFA denials")

    def test_office_child(self):
        self.assertEqual(run("office_child"), ["LAPTOP-07", "LAPTOP-12"])
        rows = [{"host": "a", "parent": "WINWORD.EXE", "image": "PowerShell.exe"},
                {"host": "b", "parent": "explorer.exe", "image": "powershell.exe"},
                {"host": "c", "parent": "excel.exe", "image": "splwow64.exe"},
                {"host": "d", "parent": "excel.exe", "image": "wscript.exe"},
                {"host": "e", "parent": "winword.exe", "image": "cmd.exe"}]
        self.assertEqual(run("office_child", "process", rows), ["a", "d", "e"])

    def test_rare_upload(self):
        self.assertEqual(run("rare_upload"), ["LAPTOP-12", "SRV-BACKUP"])
        rows = [{"host": "a", "domain": "rare", "bytes_out": 60_000_000}] * 2 + [
            {"host": "b", "domain": "shared", "bytes_out": 900_000_000}, {"host": "c", "domain": "shared", "bytes_out": 5},
            {"host": "d", "domain": "small", "bytes_out": 60_000_000}, {"host": "d", "domain": "small2", "bytes_out": 60_000_000}]
        self.assertEqual(run("rare_upload", "proxy", rows), ["a"])

    def test_internal_scan(self):
        self.assertEqual(run("internal_scan"), ["10.0.2.31", "10.0.5.20"])

        def hits(n, gap=1, port=445):
            return [{"ts": i * gap, "src": "s", "dst": f"d{i}", "dport": port} for i in range(n)]
        self.assertEqual(run("internal_scan", "firewall", hits(20)), ["s"])
        mixed = [dict(h, dport=i) for i, h in enumerate(hits(30))]
        same = [dict(h, dst="d") for h in hits(30)]
        for name, rows in (("only 19", hits(19)), ("too slow", hits(20, gap=60)), ("many ports", mixed), ("one machine", same)):
            with self.subTest(name):
                self.assertEqual(run("internal_scan", "firewall", rows), [])


class Triage(unittest.TestCase):
    def test_verdicts(self):
        self.assertEqual(set(lab.VERDICTS.values()) - {"incident", "close"}, set(), 'use "incident" or "close"')
        right = sum(digest(f"{k} {lab.VERDICTS.get(k)}") in ANSWERS.split() for k in lab.VERDICTS)
        self.assertEqual(right, 10, f"{right} of 10 verdicts are right. Go back to the logs")

    def test_chain(self):
        self.assertEqual(digest(" ".join(lab.CHAIN)), CHAIN_ANSWER, "Not the right three, or not in the right order")


if __name__ == "__main__":
    unittest.main()
