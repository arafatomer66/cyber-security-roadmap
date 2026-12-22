# Example 6: Attack, fix, detect

The one project I'd do if I could only do one. Everything here really runs, and the code is in [examples/capstone](capstone/README.md). The output below is copied from an actual run.

> Use it as the bar, not as your portfolio. Pick a different bug and a different app, because an interviewer will know this one.

---

## Reading other people's invoices, and catching whoever tries

**In short:** I built a small invoice API with a missing owner check, read every invoice as a normal customer, fixed it with a one line change to the query, and wrote a detection that flags the attack **before and after** the fix.

## The app

Python standard library, one endpoint, three customers, twelve invoices. You log in with a token and ask for `/invoices/<number>`.

## Attack

I'm Sadia. My invoice is number 1002. What about the others?

```text
$ python3 attack.py vulnerable
1001 -> 200 {"id": 1001, "customer": "karim", "total": 900}
1002 -> 200 {"id": 1002, "customer": "sadia", "total": 1070}
1003 -> 200 {"id": 1003, "customer": "nadia", "total": 1240}
1004 -> 200 {"id": 1004, "customer": "karim", "total": 1410}
...
Read 11 invoices that belong to someone else
The server's log is in access.log
```

I'm logged in correctly the whole time. The server knows who I am and never asks whether the invoice is mine. That's OWASP A01, Broken Access Control.

**Impact:** any customer can collect everyone's names and purchases by counting upwards.

## Fix

```diff
-    "SELECT id, customer, total FROM invoices WHERE id = ?", (invoice_id,)
+    "SELECT id, customer, total FROM invoices WHERE id = ? AND customer = ?", (invoice_id, user)
```

A missing invoice and someone else's invoice now both give 404, so the answer doesn't reveal which numbers exist.

```text
$ python3 attack.py fixed
1001 -> 404 {"error": "not found"}
1002 -> 200 {"id": 1002, "customer": "sadia", "total": 1070}
1003 -> 404 {"error": "not found"}
1004 -> 404 {"error": "not found"}
...
Read 0 invoices that belong to someone else
The server's log is in access.log
```

A test keeps it that way: user A asks for user B's invoice and must get 404.

## Detect

The fix stops this bug. The detection tells me someone is looking for the next one.

**Logic:** one user asks for at least 8 **different** invoice numbers within 60 seconds.

The API writes one line of JSON for each invoice request. Here's the detection on the log of each attack above:

```text
$ python3 attack.py vulnerable > /dev/null && python3 detect.py access.log
ALERT sadia asked for 12 different invoices in 60 seconds, 0 refused
$ python3 attack.py fixed > /dev/null && python3 detect.py access.log
ALERT sadia asked for 12 different invoices in 60 seconds, 11 refused
```

One attacker alone is easy. So I wrote a second log, `sample.log`, with two busy but honest customers around the same attack:

| Case in the sample log | Alert? | Right? |
|---|---|---|
| Sadia counts from 1001 to 1012 | Yes | Yes |
| Karim refreshes the same invoice 20 times | No | Yes, it's one invoice |
| Nadia opens 5 invoices in a minute at month end | No | Yes, under the limit |

I count different numbers and not refusals, because on the vulnerable version nothing is refused. The number of refusals goes in the alert, since it helps with triage.

## What it misses

- Slow counting, one invoice every ten minutes
- Someone using many accounts at once
- A customer who really does open more than 8 at once. I'd check real traffic before choosing the number

## What I'd do next

Put the owner check in one shared function, so the next endpoint can't forget it. Then test every endpoint with an ID in it the same way.

---

## Why this is the bar

- **You can run it.** Three commands, and the output matches the text
- **All three sides are there:** attacker, developer, defender
- **The fix is small and explained,** with a test
- **The detection has cases that should stay quiet,** not only the one that should fire
- **It says what it misses**
