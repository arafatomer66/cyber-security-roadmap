"""A tiny notes site. Runs on your own machine only."""
import hashlib
import hmac
import html
import secrets
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

SESSIONS = {}
NOTES = []


def new_session(user):
    session_id = secrets.token_urlsafe(32)
    SESSIONS[session_id] = {"user": user, "csrf": secrets.token_urlsafe(32)}
    return session_id


def session_cookie(session_id):
    return f"session={session_id}; HttpOnly; SameSite=Lax; Path=/"


def current_session(cookie_header):
    for piece in cookie_header.split(";"):
        name, _, value = piece.strip().partition("=")
        if name == "session":
            return SESSIONS.get(value)
    return None


def show_note(text):
    return html.escape(text)


def csrf_ok(session, form):
    return hmac.compare_digest(session["csrf"].encode(), form.get("csrf", "").encode())


# Everything below is done for you.

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


SALT = secrets.token_bytes(16)
USERS = {"sadia": hash_password("tea-and-rain", SALT)}


def password_ok(user, password):
    # Hash even for unknown users, so the time taken doesn't reveal who exists
    return hmac.compare_digest(hash_password(password, SALT), USERS.get(user, b""))


def page(session):
    if not session:
        return """<h1>Notes</h1><form method="post" action="/login">
            <label>Name <input name="user"></label>
            <label>Password <input name="password" type="password"></label>
            <button>Log in</button></form>"""
    hidden = f'<input type="hidden" name="csrf" value="{session["csrf"]}">'
    notes = "".join(f"<li>{show_note(n)}</li>" for n in NOTES)
    return f"""<h1>Hello {html.escape(session["user"])}</h1><ul>{notes}</ul>
        <form method="post" action="/note">{hidden}
            <label>Note <input name="text"></label><button>Save</button></form>
        <form method="post" action="/logout">{hidden}<button>Log out</button></form>"""


def app(request, start_response):
    method, path = request["REQUEST_METHOD"], request["PATH_INFO"]
    session = current_session(request.get("HTTP_COOKIE", ""))
    form = {}
    if method == "POST":
        size = min(int(request.get("CONTENT_LENGTH") or 0), 10_000)
        body = request["wsgi.input"].read(size).decode("utf-8", "replace")
        form = {k: v[0] for k, v in parse_qs(body).items()}

    def reply(status, body="", **headers):
        extra = [(k.replace("_", "-"), v) for k, v in headers.items()]
        start_response(status, [("Content-Type", "text/html; charset=utf-8")] + extra)
        return [body.encode()]

    if (method, path) == ("GET", "/"):
        return reply("200 OK", page(session))
    if (method, path) == ("POST", "/login"):
        if not password_ok(form.get("user", ""), form.get("password", "")):
            return reply("401 Unauthorized", "Wrong name or password")
        return reply("303 See Other", Location="/", Set_Cookie=session_cookie(new_session(form["user"])))
    if method == "POST" and path in ("/note", "/logout"):
        if not session:
            return reply("401 Unauthorized", "Log in first")
        if not csrf_ok(session, form):
            return reply("403 Forbidden", "This form didn't come from our site")
        if path == "/note":
            NOTES.append(form.get("text", ""))
        else:
            for session_id in [k for k, v in SESSIONS.items() if v is session]:
                del SESSIONS[session_id]
        return reply("303 See Other", Location="/")
    return reply("404 Not Found", "Not found")


if __name__ == "__main__":
    print("Open http://127.0.0.1:8014 and press Ctrl+C here to stop")
    make_server("127.0.0.1", 8014, app).serve_forever()
