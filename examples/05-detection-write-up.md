# Example 5: Portfolio write up

This is the size and style to aim for in your own portfolio. It's based on [Lab 1](../labs/01-log-detective/README.md).

---

## Catching password guessing that worked

**In short:** I wrote a detection for SSH password guessing that only fires when the attacker gets in. On my sample log it finds the one real break in and stays quiet on two harmless cases.

## The problem

Servers on the internet get password guesses all day. An alert for every failure is noise, and people learn to ignore it. The question worth waking someone up for is: did one of them work?

## What I did

My rule: at least 5 failed logins from one address, then a success from the same address, within 10 minutes. It maps to ATT&CK T1110, Brute Force.

I wrote it in Python first, to be sure I understood the logic.

## Results

| Case in the log | Failures | Then success? | Alert? | Right? |
|---|---|---|---|---|
| 203.0.113.50 guesses `admin`, `root`, then `deploy` | 6 in 17 seconds | Yes | Yes | Yes |
| Sadia mistypes her password | 2 | Yes | No | Yes |
| 198.51.100.7 tries `root` | 3 | No | No | Yes, nothing happened |

## What it misses

- Slow guessing, one attempt an hour
- An attacker who switches address each time
- Stolen passwords that work first time

I'd cover the second one by counting failures for each **account** as well. The third needs a different idea, such as a login from a place that user has never been.

## What didn't work

My first version counted failures for the whole day. A colleague who mistyped five times in the morning and logged in at lunch looked like an attacker. Adding the time window fixed it, and I kept that case as a test.

## If this alert fires

1. Look at what the session did after logging in
2. Contact the account owner on a known channel
3. If it wasn't them: end the session, disable the login, look for new keys, users and scheduled jobs
4. Then turn off password login on that server, which is the real fix

## Next

Move it into my home SIEM and measure false positives for two weeks.

---

## Why this works in an interview

- A reader gets the point in ten seconds
- It has a results table, not "it worked great"
- It's honest about gaps, which is exactly what they'll ask about
- "What didn't work" proves you did it yourself, so it has to be true. Write your own, don't copy this one
