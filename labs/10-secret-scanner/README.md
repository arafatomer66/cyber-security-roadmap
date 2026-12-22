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

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Entropy</summary>

`Counter(text)` counts each character. For each count, `p = count / len(text)`, then add up `-p * math.log2(p)`. Empty text gives 0.

</details>

<details markdown="1">
<summary>The general rule</summary>

Catch the name, then `=` or `:`, then a quote, the value, and the same quote again. `(["'])(.{16,}?)\1` does the last part. Allow quotes around the name too, as in JSON.

</details>

## Think about

- You find a real key in an old commit. Why isn't deleting the file enough? What do you do first?
- `password = "changeme"` slips through. Is that right?
- Who should see the output of a scanner? Should it print the secret?

For real work use a maintained tool such as Gitleaks, and scan the full history, not just the current files.
