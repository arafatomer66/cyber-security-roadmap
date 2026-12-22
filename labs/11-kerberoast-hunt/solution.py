import json
from collections import defaultdict
from datetime import datetime, timedelta


def load(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def hunt(events, min_services=4, window_minutes=5):
    window = timedelta(minutes=window_minutes)
    by_account = defaultdict(list)
    for e in events:
        if not e["service"].endswith("$") and e["service"].lower() != "krbtgt":
            by_account[e["account"]].append(
                (datetime.fromisoformat(e["time"]), e["service"], e["encryption"]))

    found = {}
    for account, requests in by_account.items():
        requests.sort()
        for start, _, _ in requests:
            inside = [r for r in requests if start <= r[0] <= start + window]
            services = sorted({service for _, service, _ in inside})
            if len(services) >= min_services:
                found[account] = {"services": services,
                                  "rc4": any(enc == "0x17" for _, _, enc in inside)}
                break
    return found


if __name__ == "__main__":
    for account, found in hunt(load("events.jsonl")).items():
        print(account, found)
