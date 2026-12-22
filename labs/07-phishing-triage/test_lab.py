import hashlib
import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def read(name):
    with open(name, "rb") as f:
        return lab.triage(f.read())


class PhishingTriage(unittest.TestCase):
    def test_sender(self):
        result = read("suspicious.eml")
        self.assertEqual(result["from_domain"], "quillmere.example")
        self.assertTrue(result["reply_to_differs"])
        self.assertEqual(result["auth_failed"], ["dmarc", "spf"])

    def test_misleading_link(self):
        self.assertEqual(read("suspicious.eml")["misleading_links"],
                         [("mail.quillmere.example", "login.billing-desk.example")])

    def test_attachment_hash(self):
        expected = hashlib.sha256(b"<p>Harmless lab file</p>").hexdigest()
        self.assertEqual(read("suspicious.eml")["attachments"], [("invoice.html", expected)])

    def test_normal_mail_is_clean(self):
        result = read("normal.eml")
        self.assertFalse(result["reply_to_differs"])
        self.assertEqual((result["auth_failed"], result["misleading_links"], result["attachments"]),
                         ([], [], []))

    def test_shown_host(self):
        self.assertEqual(lab.shown_host("https://Shop.example/a?b=1"), "shop.example")
        self.assertIsNone(lab.shown_host("click here"))


if __name__ == "__main__":
    unittest.main()
