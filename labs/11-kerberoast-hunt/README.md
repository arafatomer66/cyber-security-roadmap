# Lab 11: Kerberoast hunt

Any domain user can ask for a ticket to any service, then try to crack the service account's password offline. It leaves a trace: event 4769 on the domain controller. Find it.

You don't need a Windows machine. `events.jsonl` holds a morning of simplified 4769 events.

| Field | Meaning |
|---|---|
| `time` | ISO time, UTC |
| `account` | Who asked for the ticket |
| `service` | Which service it's for. Names ending in `$` are computers |
| `encryption` | `0x12` is AES256, `0x17` is RC4, which is much faster to crack |
| `ip` | Where the request came from |

## Your job

Write `hunt(events, min_services=4, window_minutes=5)` in `starter.py`:

1. Ignore services ending in `$` and the service `krbtgt`. Computer passwords are long and random, so they aren't useful targets
2. Flag an account that asks for at least `min_services` **different** services inside a window of that length. A window starts at one of the account's requests and includes everything up to `window_minutes` later
3. Return `{account: {"services": [...], "rc4": bool}}`, with the services from the first matching window sorted. `rc4` says whether any request in that window used RC4

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Group first</summary>

Build a dictionary of account to events, leaving out the services you ignore. Then deal with one account at a time.

</details>

<details markdown="1">
<summary>The window</summary>

For each event, take all events from its time up to `window_minutes` later. Put the services in a `set`, because only different ones count.

</details>

## Think about

- `backup-svc` asks again and again and isn't flagged. Why not? What would make it a false positive?
- An attacker who asks for one ticket an hour gets past you. What about a honeypot service account nobody should ever ask for?
- A detection is good, but what's the actual fix? See [module 14](../../guide/14-active-directory.md)
