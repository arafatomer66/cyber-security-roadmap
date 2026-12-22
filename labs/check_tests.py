"""Test the tests: each wrong answer below must be rejected by its lab's tests.

Spoilers inside. Run from anywhere: python3 labs/check_tests.py
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).parent
# (lab, what's wrong with it, text in solution.py, what it becomes)
WRONG = [
    ("01", "address can be faked from the username", "(?P<user>.*) from", r"(?P<user>\S+) from"),
    ("01", "ignores the window", "if event[\"time\"] - t <= window", ""),
    ("01", "mixes up addresses", 'failures[event["ip"]]', 'failures["all"]'),
    ("02", "not sorted", "sorted(p for", "list(p for"),
    ("03", "stores the plain password", 'digest = hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)', 'digest = password.encode()'),
    ("03", "fast hash", 'digest = hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)', 'digest = hashlib.sha256(salt + password.encode()).digest()'),
    ("03", "plain comparison", "hmac.compare_digest(digest, bytes.fromhex(digest_hex))", "digest == bytes.fromhex(digest_hex)"),
    ("04", "only blocks alg none", 'header.get("alg") != "HS256"', 'header.get("alg") == "none"'),
    ("04", "accepts NaN expiry", "math.isfinite(value)", "True"),
    ("04", "skips the audience", 'raise BadToken("wrong audience")', "pass"),
    ("04", "skips the signature", 'raise BadToken("bad signature")', "pass"),
    ("05", "removes quotes instead of using parameters", '"SELECT name FROM users WHERE name = ? AND password = ?", (name, password)',
     '"SELECT name FROM users WHERE name = \'%s\' AND password = \'%s\'" % (name.replace("\'", ""), password.replace("\'", ""))'),
    ("05", "order lookup built from text", '"SELECT item FROM orders WHERE id = ? AND user_id = ?", (order_id, current_user_id)',
     'f"SELECT item FROM orders WHERE user_id = {current_user_id} AND id = {order_id}"'),
    ("05", "no owner check", "WHERE id = ? AND user_id = ?\", (order_id, current_user_id)", "WHERE id = ?\", (order_id,)"),
    ("06", "returns one finding only", "return sorted(findings)", "return sorted(findings)[:1]"),
    ("06", "case sensitive", "a.lower() for a", "a for a"),
    ("07", "misses unclosed links", "links.close()", "pass"),
    ("07", "never compares hosts", "shown and shown != real", "shown"),
    ("08", "forgets the mail log is local time", "tzinfo=DHAKA", "tzinfo=timezone.utc"),
    ("09", "no owner check", "if ORDERS.get(argument) != user:", "if False:"),
    ("09", "sends anywhere", "user in USERS and argument == USERS[user]", "True"),
    ("09", "never asks a person", "approve(tool, argument) is True", "True"),
    ("10", "no entropy check", ">= 3.5", ">= 0"),
    ("10", "flags short values", ".{16,}?", ".{1,}?"),
    ("11", "counts krbtgt", ' and e["service"].lower() != "krbtgt"', ""),
    ("11", "counts requests, not services", "if len(services) >= min_services", "if len(inside) >= min_services"),
    ("12", "ignores CVSS in ties", ', -f["cvss"]', ""),
    ("12", "sorts by CVSS first", 'ORDER.index(bucket(f)), -f["epss"]', '-f["cvss"], ORDER.index(bucket(f)), -f["epss"]'),
]


def check(case):
    number, problem, old, new = case
    folder = next(ROOT.glob(f"{number}-*"))
    code = (folder / "solution.py").read_text()
    if old not in code:
        return f"STALE  lab {number}: {problem}"
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "lab"
        shutil.copytree(folder, work, ignore=shutil.ignore_patterns("__pycache__"))
        (work / "wrong.py").write_text(code.replace(old, new))
        result = subprocess.run([sys.executable, "test_lab.py"], cwd=work, capture_output=True,
                                env=dict(os.environ, LAB="wrong"))
    return f"{'caught' if result.returncode else 'MISSED'} lab {number}: {problem}"


with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(check, WRONG))
print("\n".join(results))
bad = [r for r in results if not r.startswith("caught")]
print(f"{len(results) - len(bad)} of {len(results)} wrong answers caught")
sys.exit(bool(bad))
