"""A very small SIEM: log files in, SQL questions out."""
import json
import pathlib
import sqlite3
import sys

HERE = pathlib.Path(__file__).parent
TABLES = {
    "signins": ["time", "ts", "user", "ip", "country", "result"],
    "process": ["time", "ts", "host", "user", "parent", "image", "cmdline"],
    "proxy": ["time", "ts", "host", "user", "domain", "bytes_out"],
    "firewall": ["time", "ts", "src", "dst", "dport", "action"],
}


def empty():
    db = sqlite3.connect(":memory:")
    for table, columns in TABLES.items():
        db.execute(f"CREATE TABLE {table} ({', '.join(columns)})")
    return db


def add(db, table, rows):
    columns = TABLES[table]
    marks = ", ".join("?" * len(columns))
    db.executemany(f"INSERT INTO {table} VALUES ({marks})", [[r.get(c) for c in columns] for r in rows])


def load():
    db = empty()
    for table in TABLES:
        with open(HERE / f"{table}.jsonl") as f:
            add(db, table, (json.loads(line) for line in f if line.strip()))
    return db


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit('Use: python3 siem.py "SELECT ..."')
    result = load().execute(sys.argv[1])
    print(" | ".join(c[0] for c in result.description))
    for row in result:
        print(" | ".join(str(v) for v in row))
