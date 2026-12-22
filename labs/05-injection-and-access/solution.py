import sqlite3

# The quote ends the string early and -- turns the password check into a comment
LOGIN_BYPASS = "admin' --"
OTHERS_ORDER = 100


def make_db():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE users (id INTEGER, name TEXT, password TEXT);
        INSERT INTO users VALUES (1, 'admin', 'x9!long-random'), (2, 'sadia', 'tea-and-rain'),
            (3, 'o''brien', 'it''s-raining');
        CREATE TABLE orders (id INTEGER, user_id INTEGER, item TEXT);
        INSERT INTO orders VALUES (100, 1, 'server rack'), (101, 2, 'notebook');
    """)
    return db


def login_bad(db, name, password):
    query = f"SELECT name FROM users WHERE name = '{name}' AND password = '{password}'"
    row = db.execute(query).fetchone()
    return row[0] if row else None


def get_order_bad(db, current_user_id, order_id):
    row = db.execute("SELECT item FROM orders WHERE id = ?", (order_id,)).fetchone()
    return row[0] if row else None


def login(db, name, password):
    row = db.execute(
        "SELECT name FROM users WHERE name = ? AND password = ?", (name, password)
    ).fetchone()
    return row[0] if row else None


def get_order(db, current_user_id, order_id):
    row = db.execute(
        "SELECT item FROM orders WHERE id = ? AND user_id = ?", (order_id, current_user_id)
    ).fetchone()
    return row[0] if row else None
