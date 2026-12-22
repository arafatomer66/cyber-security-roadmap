"""Alert when one user asks for many different invoices in a short time."""
import json
import sys
from collections import defaultdict


def detect(events, min_invoices=8, window_seconds=60):
    by_user = defaultdict(list)
    for e in events:
        by_user[e["user"]].append((e["ts"], e["invoice"], e["status"]))

    alerts = []
    for user, asked in by_user.items():
        asked.sort()
        for start, _, _ in asked:
            inside = [a for a in asked if start <= a[0] <= start + window_seconds]
            invoices = {invoice for _, invoice, _ in inside}
            if len(invoices) >= min_invoices:
                alerts.append({"user": user, "invoices": len(invoices),
                               "refused": sum(status == 404 for _, _, status in inside)})
                break
    return alerts


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Use: python3 detect.py sample.log")
    with open(sys.argv[1]) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    for a in detect(rows):
        print(f"ALERT {a['user']} asked for {a['invoices']} different invoices in 60 seconds, "
              f"{a['refused']} refused")
