import csv
import json
from datetime import datetime, timedelta, timezone

DHAKA = timezone(timedelta(hours=6))


def event(time, source, user, ip, action):
    return {"time": time.astimezone(timezone.utc), "source": source,
            "user": user, "ip": ip, "action": action}


def load_mail(path):
    with open(path, newline="") as f:
        return [event(datetime.fromisoformat(r["time"]).replace(tzinfo=DHAKA),
                      "mail", r["user"], None, r["action"]) for r in csv.DictReader(f)]


def load_sso(path):
    with open(path) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return [event(datetime.fromtimestamp(r["ts"], timezone.utc),
                  "sso", r["user"], r["ip"], r["action"]) for r in rows]


def load_files(path):
    events = []
    with open(path) as f:
        for line in f:
            if line.strip():
                time, user, ip, action = line.strip().split(" ", 3)
                events.append(event(datetime.fromisoformat(time), "files", user, ip, action))
    return events


def timeline(*sources):
    return sorted((e for source in sources for e in source), key=lambda e: e["time"])


def attacker_ips(events, user, known_ips):
    return sorted({e["ip"] for e in events
                   if e["user"] == user and e["ip"] and e["ip"] not in known_ips})


def scope(events, ips):
    return sorted({e["user"] for e in events if e["ip"] in ips})


if __name__ == "__main__":
    events = timeline(load_mail("mail.csv"), load_sso("sso.jsonl"), load_files("files.log"))
    for e in events:
        print(f"{e['time']:%H:%M:%S}Z {e['source']:5} {e['user']:6} {e['ip'] or '':14} {e['action']}")
    ips = attacker_ips(events, "sadia", {"192.168.10.21"})
    print("Attacker addresses:", ips, "Accounts touched:", scope(events, ips))
