import math
import re
import sys
from collections import Counter

AWS_KEY_ID = re.compile(r"\bAKIA[A-Z0-9]{16}\b")
PRIVATE_KEY = re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")
GENERIC = re.compile(
    r"""\w*(?:key|secret|token|password)["']?\s*[:=]\s*(["'])(?P<value>.{16,}?)\1""", re.I)


def entropy(text):
    if not text:
        return 0.0
    total = len(text)
    return -sum(n / total * math.log2(n / total) for n in Counter(text).values())


def rule_for(line):
    if "scan:ignore" in line:
        return None
    if AWS_KEY_ID.search(line):
        return "AWS_KEY_ID"
    if PRIVATE_KEY.search(line):
        return "PRIVATE_KEY"
    if any(entropy(m["value"]) >= 3.5 for m in GENERIC.finditer(line)):
        return "GENERIC_SECRET"
    return None


def scan(text):
    checked = ((n, rule_for(line)) for n, line in enumerate(text.splitlines(), start=1))
    return [(n, rule) for n, rule in checked if rule]


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, errors="replace") as f:
            for number, rule in scan(f.read()):
                print(f"{path}:{number}: {rule}")
