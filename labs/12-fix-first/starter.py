import csv

ORDER = ["today", "this_week", "normal_cycle", "batch"]


def load(path):
    """Numbers become floats, yes and no become True and False."""
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["cvss"], r["epss"] = float(r["cvss"]), float(r["epss"])
        for flag in ("kev", "exposed", "sensitive"):
            r[flag] = r[flag] == "yes"
    return rows


def bucket(finding):
    # TODO
    raise NotImplementedError


def prioritise(findings):
    # TODO: sorted() with a key that returns a tuple
    raise NotImplementedError


if __name__ == "__main__":
    for f in prioritise(load("findings.csv")):
        print(f"{bucket(f):13} {f['id']}  CVSS {f['cvss']}  EPSS {f['epss']:.2f}  {f['asset']}: {f['title']}")
