# 03. Scripting and SQL

> **Time:** 50 to 55 hours · **Before this:** modules 01 and 02 · **You'll be able to:** automate small security jobs and understand injection properly later

You don't need to be a software engineer. You need to read code, change it, and glue things together.

## Python, in this order

1. Variables, lists, dictionaries, loops, functions
2. Files, exceptions, command line arguments with `argparse`
3. Regular expressions, JSON and CSV
4. HTTP with `requests`
5. Virtual environments and `git`

The most common security script is this shape: read, parse, count, report.

```python
import re
from collections import Counter

pattern = re.compile(r"Failed password .* from (\S+)")
hits = Counter()
with open("auth.log") as f:
    for line in f:
        if m := pattern.search(line):
            hits[m.group(1)] += 1

for ip, count in hits.most_common(5):
    print(f"{ip:15} {count}")
```

(`:=` needs Python 3.8 or newer.)

## Shell

Learn Bash variables, `if`, `for`, exit codes and quoting. Always quote your variables. `rm -rf $DIR/` with an empty `DIR` is a famous way to ruin a day. PowerShell matters just as much if you're heading to blue team in a Windows company.

## SQL

You need `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `INSERT`, `UPDATE`, and an idea of users and permissions inside a database. Understand this and SQL injection explains itself:

```python
# Bad: the input becomes part of the command
db.execute(f"SELECT * FROM users WHERE name = '{name}'")

# Good: the input is only ever data
db.execute("SELECT * FROM users WHERE name = ?", (name,))
```

SQL pays twice, because the query languages in SIEM tools (SPL, KQL) use the same way of thinking.

## Using AI to write scripts

Use it, but be able to explain every line before you run it, never paste secrets or customer data into a tool your company hasn't approved, and check that any package it suggests really exists and is the one you meant. Attackers register names that look right.

## Do this

1. [Lab 1: Log detective](../labs/01-log-detective/README.md)
2. [Lab 2: Port scanner](../labs/02-port-scanner/README.md)
3. Write a script that checks a list of your own sites for certificate expiry dates
4. Put all of it on GitHub with a README. Check there are no passwords in it before you push

## You're ready to move on when

- You can write a log parser without copying one
- You can explain why the first SQL example is dangerous
