# Lab 10: Secret scanner

Keys in git are one of the most common ways into a cloud account. Write a small scanner, and learn why the hard part is being quiet.

## Your job

Fill in `starter.py`:

1. `entropy(text)`: Shannon entropy in bits per character. Random strings score high, words score low
2. `scan(text)`: list of `(line_number, rule)` in line order, one finding for each line, first matching rule wins:

| Rule | Matches |
|---|---|
| `AWS_KEY_ID` | `AKIA` followed by 16 capital letters or digits |
| `PRIVATE_KEY` | A line with `-----BEGIN ... PRIVATE KEY-----` |
| `GENERIC_SECRET` | A name ending in `key`, `secret`, `token` or `password`, then `=` or `:`, then a quoted value of 16 or more characters with entropy of at least 3.5 |

Skip any line that contains `scan:ignore`.

## Think about

- You find a real key in an old commit. Why isn't deleting the file enough? What do you do first?
- `password = "changeme"` slips through. Is that right?
- Who should see the output of a scanner? Should it print the secret?

For real work use a maintained tool such as Gitleaks, and scan the full history, not just the current files.
