import hashlib
import re
from email import message_from_bytes, policy
from email.utils import parseaddr
from html.parser import HTMLParser
from urllib.parse import urlparse


class Links(HTMLParser):
    """Collects (href, visible text) pairs into self.found. Done for you."""

    def __init__(self):
        super().__init__()
        self.found, self._href, self._text = [], None, ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._finish()
            self._href, self._text = dict(attrs).get("href") or "", ""

    def handle_data(self, data):
        if self._href is not None:
            self._text += data

    def handle_endtag(self, tag):
        if tag == "a":
            self._finish()

    def close(self):
        super().close()
        self._finish()   # attackers don't always close their tags

    def _finish(self):
        if self._href is not None:
            self.found.append((self._href, self._text.strip()))
            self._href = None


def header(msg, name):
    """One header as text. Python's parser can fail on headers an attacker broke on purpose. Done for you."""
    try:
        return str(msg[name] or "")
    except Exception:
        return next((str(v) for k, v in msg.raw_items() if k.lower() == name.lower()), "")


def shown_host(text):
    """Return the host if the visible text looks like a link, otherwise None."""
    # TODO: "https://mail.shop.example/login" and "mail.shop.example" count, "click here" doesn't
    raise NotImplementedError


def triage(raw):
    msg = message_from_bytes(raw, policy=policy.default)
    # TODO: header(msg, "From"), header(msg, "Reply-To"), header(msg, "Authentication-Results")
    # TODO: msg.walk() gives every part. part.is_attachment(), part.get_filename(),
    #       part.get_payload(decode=True), part.get_content() will help
    # TODO: call links.close() after feed. And never crash: a broken link counts as host "unreadable"
    raise NotImplementedError


if __name__ == "__main__":
    for name in ("suspicious.eml", "normal.eml"):
        with open(name, "rb") as f:
            print(name, triage(f.read()))
