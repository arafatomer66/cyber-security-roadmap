# Lab 6: Policy auditor

Cloud permissions are JSON. Reading them by eye doesn't scale, so write a checker. No cloud account needed.

## Your job

Write `audit(policy)` in `starter.py`. Return a sorted list of finding codes, without repeats, looking only at `Allow` statements:

| Code | When |
|---|---|
| `ADMIN` | Action `*` on resource `*` |
| `SERVICE_WILDCARD` | An action like `s3:*` on resource `*` |
| `ESCALATION` | An action in `ESCALATION_ACTIONS` on resource `*` |

Two traps from real policies: `Statement`, `Action` and `Resource` can each be a single value or a list, and action names aren't case sensitive.

## Think about

- `iam:Pass*` matches `iam:PassRole`. Does your checker catch it? (Bonus: look at `fnmatch`)
- What does `NotAction` do, and why is it risky with `Allow`?
- Why is `iam:PassRole` on `*` dangerous when it looks so harmless?

This is a learning tool. It ignores conditions, denies and policy boundaries, which a real evaluation has to include.
