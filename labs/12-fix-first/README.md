# Lab 12: Fix first

The scanner found 8 problems at Quillmere Books. The team can fix two this week. Which two?

## Your job

Fill in `starter.py`:

1. `bucket(finding)`: use the first rule that matches

| Bucket | Rule |
|---|---|
| `today` | On the KEV list **and** exposed to the internet |
| `this_week` | On the KEV list, **or** EPSS of at least 0.10 and (exposed **or** sensitive data) |
| `normal_cycle` | CVSS of at least 7.0 |
| `batch` | Everything else |

2. `prioritise(findings)`: sorted by bucket, then EPSS from high to low, then CVSS from high to low

Run it, then write two sentences a manager would understand about the top finding.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Buckets</summary>

Four `if` lines in the order of the table, each with a `return`. The first match wins by itself.

</details>

<details markdown="1">
<summary>Sorting by three things</summary>

Return a tuple: `(ORDER.index(bucket(f)), -f["epss"], -f["cvss"])`. The minus sign turns it around, so high comes first.

</details>

## Think about

- Where does the CVSS 9.8 end up, and could you defend that in a meeting?
- The thresholds are a policy choice, not a law of nature. Who should decide them?
- What if the `exposed` column is wrong? Where does that data come from in real life?

The findings are invented, so the IDs aren't real CVEs. In real work, get KEV from CISA and EPSS from FIRST.
