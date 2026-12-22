import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def finding(**changes):
    return dict(dict(cvss=5.0, epss=0.0, kev=False, exposed=False, sensitive=False), **changes)


class FixFirst(unittest.TestCase):
    def test_buckets(self):
        for expected, changes in [
            ("today", dict(kev=True, exposed=True)),
            ("this_week", dict(kev=True)),
            ("this_week", dict(epss=0.10, sensitive=True)),
            ("this_week", dict(epss=0.10, exposed=True)),
            ("batch", dict(epss=0.09, exposed=True, sensitive=True)),
            ("batch", dict(epss=0.9)),
            ("normal_cycle", dict(cvss=7.0)),
            ("batch", dict(cvss=6.9)),
        ]:
            self.assertEqual(lab.bucket(finding(**changes)), expected, changes)

    def test_order(self):
        ids = [f["id"] for f in lab.prioritise(lab.load("findings.csv"))]
        self.assertEqual(ids, ["F2", "F3", "F6", "F5", "F8", "F1", "F4", "F7"])

    def test_ties(self):
        rows = [finding(id="a", cvss=7.1), finding(id="b", cvss=9.0), finding(id="c", cvss=7.5, epss=0.05)]
        self.assertEqual([f["id"] for f in lab.prioritise(rows)], ["c", "b", "a"])

    def test_highest_cvss_is_not_first(self):
        self.assertNotEqual(lab.prioritise(lab.load("findings.csv"))[0]["cvss"], 9.8)


if __name__ == "__main__":
    unittest.main()
