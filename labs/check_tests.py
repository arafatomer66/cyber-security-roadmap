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
    ("01", "a login resets the count", "            hits.append(event)\n", "            hits.append(event)\n        failures[event[\"ip\"]].clear()\n"),
    ("02", "one port at a time", "ThreadPoolExecutor(max_workers=50)", "ThreadPoolExecutor(max_workers=1)"),
    ("03", "salt from random", "secrets.token_bytes(16)", "__import__('random').getrandbits(128).to_bytes(16, 'big')"),
    ("04", "audience matches part of a name", "audience not in (aud if isinstance(aud, list) else [aud])", "audience not in (aud or '')"),
    ("06", "iam:* isn't an escalation", 'findings.add("SERVICE_WILDCARD")', 'findings.add("SERVICE_WILDCARD")\n                continue'),
    ("06", "ignores NotResource", '"NotResource" in statement or ', ""),
    ("07", "crashes on a broken From", 'return str(msg[name] or "")\n    except Exception:', 'return str(msg[name] or "")\n    except KeyError:'),
    ("08", "ignores the offset in files.log", "datetime.fromisoformat(time), \"files\"", "datetime.fromisoformat(time).replace(tzinfo=timezone.utc), \"files\""),
    ("08", "SSO time shown as local", "datetime.fromtimestamp(r[\"ts\"], timezone.utc)", "datetime.fromtimestamp(r[\"ts\"] + 21600, timezone.utc)"),
    ("10", "general rule goes first", '    if AWS_KEY_ID.search(line):', '    if any(entropy(m["value"]) >= 3.0 for m in GENERIC.finditer(line)):\n        return "GENERIC_SECRET"\n    if AWS_KEY_ID.search(line):'),
    ("10", "entropy limit too low", ">= 3.5", ">= 3.0"),
    ("11", "ignores its settings", "    window = timedelta(minutes=window_minutes)", "    min_services, window = 4, timedelta(minutes=5)"),
    ("11", "lists services outside the window", '{"services": services', '{"services": sorted({r[1] for r in requests})'),
    ("12", "ignores exposure for high EPSS", '(finding["exposed"] or finding["sensitive"])', 'finding["sensitive"]'),
    ("12", "EPSS limit too low", ">= 0.10", ">= 0.05"),
    ("13", "spray counts attempts, not users", "COUNT(DISTINCT b.user) >= 5", "COUNT(*) >= 5"),
    ("13", "MFA denials after the success count too", "BETWEEN ok.ts - 600 AND ok.ts", "BETWEEN ok.ts - 600 AND ok.ts + 600"),
    ("13", "misses upper case names", "lower(parent) IN", "parent IN"),
    ("13", "adds up uploads across domains", "GROUP BY host, domain", "GROUP BY host"),
    ("13", "scan ignores the port", " AND b.dport = a.dport", ""),
    ("13", "closes the MFA alert", '"A05": "incident"', '"A05": "close"'),
    ("14", "no escaping", "return html.escape(text)", "return text"),
    ("14", "script can read the cookie", "HttpOnly; ", ""),
    ("14", "accepts any form", 'return hmac.compare_digest(session["csrf"].encode(), form.get("csrf", "").encode())', "return True"),
    ("14", "session ID is guessable", "session_id = secrets.token_urlsafe(32)", "session_id = str(len(SESSIONS) + 1)"),
    ("14", "wrong cookie name accepted", 'if name == "session":', 'if name.endswith("session"):'),
    ("14", "part of the csrf value is enough", 'hmac.compare_digest(session["csrf"].encode(), form.get("csrf", "").encode())', 'form.get("csrf", "") in session["csrf"]'),
    ("14", "crashes on unusual csrf text", 'hmac.compare_digest(session["csrf"].encode(), form.get("csrf", "").encode())', 'hmac.compare_digest(session["csrf"], form.get("csrf", ""))'),
    ("14", "session ID from random", "session_id = secrets.token_urlsafe(32)", "session_id = '%064x' % __import__('random').getrandbits(256)"),
    ("13", "forgets wscript.exe", ", 'wscript.exe')", ")"),
    ("13", "four denials are enough", "HAVING COUNT(*) >= 5", "HAVING COUNT(*) >= 4"),
    ("13", "counts wrong passwords as denials", "no.result = 'mfa_denied'", "no.result != 'success'"),
    ("13", "counts MFA denials as wrong passwords", "a.result = 'failure' AND b.result = 'failure'", "a.result != 'success' AND b.result != 'success'"),
    ("07", "any Reply-To is suspicious", "bool(reply_domain) and reply_domain != from_domain", "bool(reply_domain)"),
    ("07", "checks the first link only", "in links.found:", "in links.found[:1]:"),
    ("06", "one action missing from the list", '    "iam:createaccesskey",\n', ""),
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
