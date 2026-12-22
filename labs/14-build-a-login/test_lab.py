import importlib
import io
import os
import random
import unittest
from urllib.parse import urlencode

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def send(method, path, cookie="", **form):
    body = urlencode(form).encode()
    seen = {}

    def start(status, headers):
        seen.update(status=int(status[:3]), headers=dict(headers))
    out = lab.app({"REQUEST_METHOD": method, "PATH_INFO": path, "HTTP_COOKIE": cookie,
                   "CONTENT_LENGTH": str(len(body)), "wsgi.input": io.BytesIO(body)}, start)
    return seen["status"], seen["headers"], b"".join(out).decode()


def login():
    _, headers, _ = send("POST", "/login", user="sadia", password="tea-and-rain")
    return headers["Set-Cookie"].split(";")[0]


class Login(unittest.TestCase):
    def setUp(self):
        lab.SESSIONS.clear()
        lab.NOTES.clear()

    def csrf(self):
        return next(iter(lab.SESSIONS.values()))["csrf"]

    def test_login_works(self):
        self.assertIn("Hello sadia", send("GET", "/", login())[2])

    def test_wrong_password(self):
        self.assertEqual(send("POST", "/login", user="sadia", password="no")[0], 401)
        self.assertEqual(lab.SESSIONS, {})

    def test_session_ids_are_long_and_different(self):
        ids = {lab.new_session("sadia") for _ in range(50)}
        self.assertEqual(len(ids), 50)
        self.assertGreaterEqual(min(len(i) for i in ids), 22)
        self.assertFalse(any("sadia" in i for i in ids), "the ID shouldn't contain the name")
        values = {s["csrf"] for s in lab.SESSIONS.values()}
        self.assertEqual(len(values), 50, "each session needs its own csrf value")
        self.assertFalse(values & ids, "the csrf value is visible in the page, so it can't be the session ID")

    def test_cookie_flags(self):
        parts = [p.strip().lower() for p in lab.session_cookie("abc").split(";")]
        self.assertEqual(parts[0], "session=abc")
        for flag in ("httponly", "samesite=lax", "path=/"):
            self.assertIn(flag, parts)

    def test_finds_the_right_cookie(self):
        session_id = lab.new_session("sadia")
        for header in (f"session={session_id}", f"theme=dark; session={session_id}", f"session={session_id}; a=b"):
            self.assertEqual((lab.current_session(header) or {}).get("user"), "sadia", header)

    def test_strange_cookies(self):
        session_id = lab.new_session("sadia")
        for header in ("", ";;;", "session", "session=", "session=wrong", "=", f"oldsession={session_id}", f"x={session_id}"):
            self.assertIsNone(lab.current_session(header), header)

    def test_note_cannot_become_script(self):
        cookie = login()
        self.assertEqual(send("POST", "/note", cookie, csrf=self.csrf(), text="<script>x</script> tea & rain")[0], 303)
        body = send("GET", "/", cookie)[2]
        self.assertNotIn("<script>", body)
        self.assertIn("&lt;script&gt;", body, "show the text, don't throw it away")
        self.assertIn("tea &amp; rain", body)

    def test_csrf(self):
        cookie = login()
        self.assertEqual(send("POST", "/note", cookie, text="x")[0], 403)
        self.assertEqual(send("POST", "/note", cookie, csrf="guess", text="x")[0], 403)
        self.assertEqual(lab.NOTES, [])
        self.assertEqual(send("POST", "/note", cookie, csrf=self.csrf(), text="x")[0], 303)

    def test_logout_ends_it_on_the_server(self):
        cookie = login()
        send("POST", "/logout", cookie, csrf=self.csrf())
        self.assertNotIn("Hello", send("GET", "/", cookie)[2])

    def test_csrf_needs_the_whole_value(self):
        cookie = login()
        for part in (self.csrf()[0], self.csrf()[:-1], self.csrf() + "x", "", "\u00e9"):
            self.assertEqual(send("POST", "/note", cookie, csrf=part, text="x")[0], 403, part)

    def test_session_ids_cannot_be_predicted(self):
        random.seed(1)
        first = lab.new_session("sadia")
        random.seed(1)
        self.assertNotEqual(first, lab.new_session("sadia"), "use secrets, not random")


if __name__ == "__main__":
    unittest.main()
