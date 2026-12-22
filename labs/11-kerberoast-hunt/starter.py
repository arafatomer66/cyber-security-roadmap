import json
from collections import defaultdict
from datetime import datetime, timedelta


def load(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def hunt(events, min_services=4, window_minutes=5):
    # TODO: group by account, sort by time, then look at the window starting at each event
    raise NotImplementedError


if __name__ == "__main__":
    for account, found in hunt(load("events.jsonl")).items():
        print(account, found)
