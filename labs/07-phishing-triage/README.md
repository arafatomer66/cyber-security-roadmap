# Lab 7: Phishing triage

A colleague at Quillmere Books (a made up shop used across this repo) forwards you an email and asks "is this real?" Answer without clicking anything.

## Your job

Fill in `starter.py`. `triage(raw)` gets the raw email as bytes and returns a dict:

| Key | Value |
|---|---|
| `from_domain` | Domain of the From address, lower case |
| `reply_to_differs` | `True` if there's a Reply-To on a different domain |
| `auth_failed` | Sorted list of the checks that say `fail` in Authentication-Results: any of `dkim`, `dmarc`, `spf` |
| `misleading_links` | List of `(shown_host, real_host)` where a link shows one host and goes to another |
| `attachments` | List of `(filename, sha256)` |

Attackers send broken mail on purpose, so it must not crash. If a link's address can't be read, use `"unreadable"` as the real host.

Then run it on `suspicious.eml` and `normal.eml` and write a two line verdict for each.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Domains</summary>

`parseaddr(header(msg, "From"))[1]` gives the address. Take what's after the last `@`, in lower case. A missing header comes back as empty text.

</details>

<details markdown="1">
<summary>Shown host</summary>

If the text has no `://`, put `https://` in front and give it to `urlparse`. A host has a dot and no spaces. `urlparse(...).hostname` can raise `ValueError`.

</details>

<details markdown="1">
<summary>Attachments</summary>

Loop over `msg.walk()`, keep the ones where `is_attachment()` is true, and hash `get_payload(decode=True)`.

</details>

## Think about

- Only trust an Authentication-Results header added by **your own** mail server. Why?
- A phishing mail can pass SPF, DKIM and DMARC. How?
- What do you do next if someone already typed their password?
