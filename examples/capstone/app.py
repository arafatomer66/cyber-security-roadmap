"""A tiny invoice API. Deliberately broken in one place: never put it on a network."""
import json
import sqlite3
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOKENS = {"token-karim": "karim", "token-sadia": "sadia", "token-nadia": "nadia"}


def make_db():
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.execute("CREATE TABLE invoices (id INTEGER, customer TEXT, total INTEGER)")
    db.executemany("INSERT INTO invoices VALUES (?, ?, ?)",
                   [(1001 + i, "sadia" if i == 1 else ("karim", "nadia")[i % 4 == 2], 900 + i * 170) for i in range(12)])
    return db


def find_vulnerable(db, user, invoice_id):
    return db.execute(
        "SELECT id, customer, total FROM invoices WHERE id = ?", (invoice_id,)
    ).fetchone()


def find_fixed(db, user, invoice_id):
    return db.execute(
        "SELECT id, customer, total FROM invoices WHERE id = ? AND customer = ?", (invoice_id, user)
    ).fetchone()


def make_server(find, log, port=0):
    """log is a list. Every invoice request adds one line of JSON to it."""
    db = make_db()

    class Api(BaseHTTPRequestHandler):
        def do_GET(self):
            user = TOKENS.get(self.headers.get("Authorization", "").replace("Bearer ", "", 1))
            kind, _, number = self.path.strip("/").partition("/")
            if not user:
                return self.reply(401, {"error": "log in first"})
            row = None
            if kind == "invoices" and number.isdecimal() and len(number) < 12:
                row = find(db, user, int(number))
                log.append(json.dumps({"ts": int(time.time()), "user": user, "invoice": int(number),
                                       "status": 200 if row else 404}))
            if row is None:
                return self.reply(404, {"error": "not found"})
            self.reply(200, dict(zip(("id", "customer", "total"), row)))

        def reply(self, status, data):
            body = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Api)
