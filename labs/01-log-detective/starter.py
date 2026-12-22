import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta


def parse_line(line):
    """Return a dict with time (datetime), result ("failed" or "accepted"), user, ip. Or None."""
    # TODO: a regular expression helps. Watch out for "invalid user admin".
    raise NotImplementedError


def failed_by_ip(lines):
    """Return a Counter of failed logins for each address."""
    # TODO
    raise NotImplementedError


def find_breakins(lines, threshold=5, window_minutes=10):
    """Return a list of the accepted logins that came right after many failures."""
    # TODO: remember recent failures per address, check them when you see a success.
    raise NotImplementedError


if __name__ == "__main__":
    with open("auth.log") as f:
        log = f.readlines()
    print(failed_by_ip(log).most_common())
    for hit in find_breakins(log):
        print("BREAK IN:", hit)
