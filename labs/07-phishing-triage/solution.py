import hashlib
import re
from email import message_from_bytes, policy
from email.utils import parseaddr
from html.parser import HTMLParser
from urllib.parse import urlparse


class Links(HTMLParser):
    """Collects (href, visible text) pairs into self.found."""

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
    """One header as text. Python's parser can fail on headers an attacker broke on purpose."""
    try:
        return str(msg[name] or "")
    except Exception:
        return next((str(v) for k, v in msg.raw_items() if k.lower() == name.lower()), "")


def domain(address):
    return parseaddr(address)[1].rpartition("@")[2].lower()


def shown_host(text):
    m = re.fullmatch(r"(?:https?://)?((?:[\w-]+\.)+[a-z]{2,})(?:[:/?#]\S*)?", text.strip(), re.I)
    return m[1].lower() if m else None


def real_host(href):
    try:
        return (urlparse(href.strip()).hostname or "").lower()
    except ValueError:
        return "unreadable"


def html_of(part):
    """Attackers send broken mail on purpose. Read what we can, never crash."""
    try:
        return part.get_content()
    except (LookupError, ValueError):
        return part.get_payload(decode=True).decode("utf-8", "replace")


def triage(raw):
    msg = message_from_bytes(raw, policy=policy.default)
    from_domain, reply_domain = domain(header(msg, "From")), domain(header(msg, "Reply-To"))
    results = header(msg, "Authentication-Results").lower()

    misleading, attachments = [], []
    for part in msg.walk():
        if part.get_content_type() == "message/rfc822":
            inner = part.get_payload(0).as_bytes()
            attachments.append((part.get_filename(), hashlib.sha256(inner).hexdigest()))
        elif part.is_multipart():
            continue
        elif part.is_attachment():
            digest = hashlib.sha256(part.get_payload(decode=True)).hexdigest()
            attachments.append((part.get_filename(), digest))
        elif part.get_content_type() == "text/html":
            links = Links()
            links.feed(html_of(part))
            links.close()
            for href, text in links.found:
                shown, real = shown_host(text), real_host(href)
                if shown and shown != real:
                    misleading.append((shown, real))

    return {
        "from_domain": from_domain,
        "reply_to_differs": bool(reply_domain) and reply_domain != from_domain,
        "auth_failed": sorted(set(re.findall(r"\b(spf|dkim|dmarc)=fail\b", results))),
        "misleading_links": misleading,
        "attachments": attachments,
    }


if __name__ == "__main__":
    for name in ("suspicious.eml", "normal.eml"):
        with open(name, "rb") as f:
            print(name, triage(f.read()))
