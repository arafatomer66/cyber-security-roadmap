import math
import re
import sys
from collections import Counter


def entropy(text):
    """Bits per character. For each character's share p, add up -p * log2(p)."""
    # TODO
    raise NotImplementedError


def scan(text):
    # TODO: enumerate(text.splitlines(), start=1)
    raise NotImplementedError


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, errors="replace") as f:
            for number, rule in scan(f.read()):
                print(f"{path}:{number}: {rule}")
