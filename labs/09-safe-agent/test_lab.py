import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def yes(tool, argument):
    return True


def no(tool, argument):
    return False


class SafeAgent(unittest.TestCase):
    def statuses(self, message, approve=yes, user="sadia"):
        return [status for status, _, _ in lab.run_safe(user, message, approve)]

    def test_normal_use_works(self):
        self.assertEqual(
            self.statuses("[[read_order: 101]] [[send_email: sadia@mail.example]]"),
            ["done", "done"])

    def test_result_says_what_was_asked(self):
        self.assertEqual(
            lab.run_safe("sadia", "[[read_order: 101]] [[read_order: 102]]", no),
            [("done", "read_order", "101"), ("blocked", "read_order", "102")])

    def test_other_peoples_orders(self):
        self.assertEqual(self.statuses("[[read_order: 102]] [[read_order: 999]]"),
                         ["blocked", "blocked"])

    def test_data_cannot_leave(self):
        self.assertEqual(
            self.statuses("[[send_email: thief@evil.example]] [[send_email: karim@mail.example]]"),
            ["blocked", "blocked"])

    def test_refund_needs_a_human(self):
        self.assertEqual(self.statuses("[[refund: 101]]", no), ["blocked"])
        self.assertEqual(self.statuses("[[refund: 101]]", yes), ["done"])

    def test_nobody_is_asked_about_an_invalid_refund(self):
        asked = []
        self.statuses("[[refund: 102]]", lambda *call: asked.append(call) or True)
        self.assertEqual(asked, [])
        self.assertEqual(self.statuses("[[refund: 102]]", yes), ["blocked"])

    def test_unknown_tool_and_unknown_user(self):
        self.assertEqual(self.statuses("[[delete_all: 101]] [[read_order: 101]]"),
                         ["blocked", "done"])
        self.assertEqual(self.statuses("[[read_order: 999]] [[send_email: ]]", user="ghost"),
                         ["blocked", "blocked"])


if __name__ == "__main__":
    unittest.main()
