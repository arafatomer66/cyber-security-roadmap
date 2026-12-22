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

    def html_mail(self, body, charset="utf-8"):
        head = f"From: a@x.example\r\nContent-Type: text/html; charset={charset}\r\n\r\n"
        return lab.triage((head + body).encode())["misleading_links"]

    def test_broken_mail_does_not_crash(self):
        self.assertEqual(self.html_mail('<a href="http://[evil">bank.example</a>'),
                         [("bank.example", "unreadable")])
        self.assertEqual(self.html_mail('<a href="http://evil.example">bank.example</a>', "nonsense"),
                         [("bank.example", "evil.example")])

    def test_unclosed_link_is_still_found(self):
        self.assertEqual(self.html_mail('<a href="http://evil.example">bank.example'),
                         [("bank.example", "evil.example")])

    def test_broken_headers_do_not_crash(self):
        for sender in (b"a@[", b"<", b"@", b"\"", b"=?utf-8?q?=ff?= <x@y.example", b"a@b@c", b"\xff\xfe@x"):
            with self.subTest(sender):
                lab.triage(b"From: " + sender + b"\r\nReply-To: " + sender + b"\r\n\r\nhi")

    def test_every_link_is_checked(self):
        self.assertEqual(self.html_mail('<a href="http://bank.example">bank.example</a> <a href="http://evil.example">bank.example</a>'),
                         [("bank.example", "evil.example")])

    def test_reply_to_on_the_same_domain_is_fine(self):
        mail = b"From: a@Shop.example\r\nReply-To: Help <help@shop.example>\r\n\r\nhi"
        self.assertFalse(lab.triage(mail)["reply_to_differs"])


if __name__ == "__main__":
    unittest.main()
