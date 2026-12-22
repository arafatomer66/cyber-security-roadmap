# Lab 8: Incident timeline

Sadia clicked the link from Lab 7. You have three logs from three systems, and each writes time in its own way. Put the story in order.

| File | Time format |
|---|---|
| `mail.csv` | Local time in Dhaka (UTC+6), no zone written |
| `sso.jsonl` | Unix seconds |
| `files.log` | ISO 8601 with an offset |

## Your job

Fill in `starter.py`:

1. `load_mail`, `load_sso`, `load_files`: each returns a list of `{"time", "source", "user", "ip", "action"}` with `time` as a UTC datetime. Use `None` when there's no IP
2. `timeline(*sources)`: everything in one list, oldest first
3. `attacker_ips(events, user, known_ips)`: addresses that user came from that aren't in `known_ips`, sorted
4. `scope(events, ips)`: every user touched from those addresses, sorted

Then write five sentences: how they got in, what they did, who's affected, when it started, when it ended.

## Think about

- What would the story look like if you forgot the mail log was in local time?
- One more account shows up in the scope. What does that change about containment?
- Compare yours with the [worked incident report](../../examples/03-incident-report.md)
