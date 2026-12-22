import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta

# The username is whatever the attacker typed, so it can contain " from 10.0.0.1 port 22".
# Greedy .* plus the $ at the end means we read the LAST address, which sshd wrote.
LOGIN = re.compile(
    r"^(?P<time>\S+) \S+ sshd\[\d+\]: (?P<result>Failed|Accepted) \S+ "
    r"for (?:invalid user )?(?P<user>.*) from (?P<ip>\S+) port \d+(?: ssh2)?$"
)


def parse_line(line):
    m = LOGIN.match(line.rstrip())
    if not m:
        return None
    return {
        "time": datetime.fromisoformat(m["time"]),
        "result": m["result"].lower(),
        "user": m["user"],
        "ip": m["ip"],
    }


def failed_by_ip(lines):
    events = filter(None, map(parse_line, lines))
    return Counter(e["ip"] for e in events if e["result"] == "failed")


def find_breakins(lines, threshold=5, window_minutes=10):
    window = timedelta(minutes=window_minutes)
    failures = defaultdict(list)
    hits = []
    for event in filter(None, map(parse_line, lines)):
        if event["result"] == "failed":
            failures[event["ip"]].append(event["time"])
            continue
        recent = [t for t in failures[event["ip"]] if event["time"] - t <= window]
        if len(recent) >= threshold:
            hits.append(event)
        failures[event["ip"]].clear()
    return hits


if __name__ == "__main__":
    with open("auth.log") as f:
        log = f.readlines()
    print(failed_by_ip(log).most_common())
    for hit in find_breakins(log):
        print(f"BREAK IN: {hit['ip']} as {hit['user']} at {hit['time']}")
