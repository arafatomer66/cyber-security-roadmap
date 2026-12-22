import csv
import json
from datetime import datetime, timedelta, timezone

DHAKA = timezone(timedelta(hours=6))


def load_mail(path):
    # TODO: csv.DictReader, then attach DHAKA with .replace(tzinfo=...) and convert to UTC
    raise NotImplementedError


def load_sso(path):
    # TODO: one JSON object on each line. datetime.fromtimestamp(ts, timezone.utc)
    raise NotImplementedError


def load_files(path):
    # TODO: split into at most 4 pieces, datetime.fromisoformat understands the offset
    raise NotImplementedError


def timeline(*sources):
    # TODO
    raise NotImplementedError


def attacker_ips(events, user, known_ips):
    # TODO
    raise NotImplementedError


def scope(events, ips):
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    events = timeline(load_mail("mail.csv"), load_sso("sso.jsonl"), load_files("files.log"))
    for e in events:
        print(f"{e['time']:%H:%M:%S}Z {e['source']:5} {e['user']:6} {e['ip'] or '':14} {e['action']}")
    ips = attacker_ips(events, "sadia", {"192.168.10.21"})
    print("Attacker addresses:", ips, "Accounts touched:", scope(events, ips))
