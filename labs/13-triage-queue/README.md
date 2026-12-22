# Lab 13: Triage queue

It's 14 April, you're on shift at Quillmere Books, and ten alerts are waiting. Some are attacks. Most queues are like this one: a few that matter, hidden among normal work.

This lab is also **the home SIEM for a small laptop**. The logs go into a database, you write detections as queries, and nothing needs a virtual machine.

## The logs

`siem.py` loads four files into SQLite tables. Every row has `time` (UTC text) and `ts` (the same moment in Unix seconds, easier for sums).

| Table | Other columns | Like |
|---|---|---|
| `signins` | `user, ip, country, result` | Entra ID or Google sign in logs |
| `process` | `host, user, parent, image, cmdline` | EDR or Sysmon |
| `proxy` | `host, user, domain, bytes_out` | Web proxy |
| `firewall` | `src, dst, dport, action` | Internal firewall |

In `signins`, `result` is `success`, `failure` (wrong password) or `mfa_denied` (right password, but the person said no on their phone).

Look around first. This is half the job:

```bash
python3 siem.py "SELECT result, COUNT(*) FROM signins GROUP BY result"
python3 siem.py "SELECT * FROM process WHERE host = 'LAPTOP-07'"
```

## Your job

**Part 1, detect.** In `starter.py`, write five queries. Each returns one column.

| Name | Returns | When |
|---|---|---|
| `password_spray` | `ip` | Failures on at least 5 **different** users within 60 minutes |
| `mfa_fatigue` | `user` | At least 5 `mfa_denied`, then a `success`, all within 10 minutes |
| `office_child` | `host` | `winword.exe` or `excel.exe` started `powershell.exe`, `cmd.exe` or `wscript.exe` |
| `rare_upload` | `host` | More than 100,000,000 bytes in total to a domain that no other host has ever contacted |
| `internal_scan` | `src` | At least 20 different `dst` on the same `dport` within 5 minutes |

**Part 2, triage.** Read `alerts.md` and `context.md`. For each alert, check the logs and set `VERDICTS` to `"incident"` or `"close"`.

**Part 3, connect.** Three of the alerts are one attack. Put their IDs in `CHAIN`, in the order things happened.

The tests tell you how many verdicts are right, but not which ones. That's how it feels at work.

## Hints

<details markdown="1">
<summary>How do I count things inside a time window?</summary>

Join the table to itself. `a` is where the window starts, `b` is everything inside it:

```sql
SELECT DISTINCT a.ip
FROM signins a JOIN signins b
  ON b.ip = a.ip AND b.ts BETWEEN a.ts AND a.ts + 3600
WHERE ...
GROUP BY a.rowid
HAVING COUNT(DISTINCT b.user) >= 5
```

</details>

<details markdown="1">
<summary>MFA fatigue needs two things in order</summary>

Start from the success, then look back 600 seconds and count the denials for the same user.

</details>

<details markdown="1">
<summary>An alert looks bad but I'm not sure</summary>

Ask three questions. Has this happened on other days at the same time? Does `context.md` explain it, including the exact machine and address? What happened on that machine just after?

</details>

## Turn it into a portfolio piece

These answers are public, so the lab itself doesn't count. This does:

1. Write **five detections of your own** on this data or your own logs, each mapped to an ATT&CK technique, with one test that should fire and one that shouldn't
2. Rewrite two of them in KQL or SPL
3. Write the ticket for the attack in part 3, using [the example in module 10](../../guide/10-logging-and-detection.md)
4. Say what your rules miss

## Think about

- Two of your detections fire on things you closed. Would you change the rule, add an exception, or leave it? What could hide behind that exception?
- `password_spray` counts failures. Which question do you ask next, every time?
- Which log would you miss most if it stopped arriving? How would you notice?
