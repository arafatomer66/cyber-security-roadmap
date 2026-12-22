# Lab 6: Policy auditor

Cloud permissions are JSON. Reading them by eye doesn't scale, so write a checker. No cloud account needed.

## Your job

Write `audit(policy)` in `starter.py`. Return a sorted list of finding codes, without repeats, looking only at `Allow` statements:

| Code | When |
|---|---|
| `ADMIN` | Action `*` or `*:*` on resource `*`. That action gets no other code, since admin already covers it |
| `SERVICE_WILDCARD` | An action like `s3:*` on resource `*` |
| `NOT_ACTION` | The statement uses `NotAction` with resource `*`, which allows everything except what's listed |
| `ESCALATION` | An action in `ESCALATION_ACTIONS` on resource `*` |

A statement with `NotResource` counts as resource `*`, because it means "everything except these".

Two traps from real policies: `Statement`, `Action` and `Resource` can each be a single value or a list, and action names aren't case sensitive.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Start with as_list</summary>

`return value if isinstance(value, list) else [value]`. Then use it on `Statement`, `Action` and `Resource`.

</details>

<details markdown="1">
<summary>Patterns like iam:Pass*</summary>

The policy holds the pattern and your list holds the real names. So ask `fnmatch(real_name, pattern)`, both in lower case, for each real name.

</details>

## Think about

- `iam:Pass*` matches `iam:PassRole`. Does your checker catch it? (There's a test. Look at `fnmatch`)
- This checker only looks at resource `*`. What about `iam:PassRole` on `arn:aws:iam::*:role/*`? Extend it
- Why is `iam:PassRole` on `*` dangerous when it looks so harmless?

This is a learning tool. The escalation list is a good start and not complete. It ignores conditions, denies and policy boundaries, which a real evaluation has to include.
