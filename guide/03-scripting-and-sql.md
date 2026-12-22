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

Learn Bash variables, `if`, `for`, exit codes and quoting. Quote your variables, so a space in a file name doesn't split it in two. Quoting does **not** save you from an empty one: with `DIR` empty, `rm -rf "$DIR"/` still means `rm -rf /`. Make the script stop instead:

```bash
set -u                                  # stop on a variable that was never set
rm -rf -- "${DIR:?DIR is empty}/cache"   # stop on one that's set but empty
```

 PowerShell matters just as much if you're heading to blue team in a Windows company.

## SQL

You need `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `INSERT`, `UPDATE`, and an idea of users and permissions inside a database. Understand this and SQL injection explains itself:

```python
# Bad: the input becomes part of the command
db.execute(f"SELECT * FROM users WHERE name = '{name}'")

# Good: the input is only ever data
db.execute("SELECT * FROM users WHERE name = ?", (name,))
```

SQL pays twice, because the query languages in SIEM tools (SPL, KQL) use the same way of thinking.

### Practise: ask a database security questions

Python comes with SQLite, so there's nothing to install. Save this as `practice.py`:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE users (id INTEGER, name TEXT, role TEXT);
CREATE TABLE logins (user_id INTEGER, ip TEXT, ok INTEGER);
INSERT INTO users VALUES (1,'sadia','staff'), (2,'karim','staff'), (3,'rafi','admin');
INSERT INTO logins VALUES (1,'10.0.0.5',1), (1,'10.0.0.5',0), (2,'203.0.113.9',0),
  (2,'203.0.113.9',0), (2,'203.0.113.9',0), (2,'203.0.113.9',1);
""")
print(db.execute("""
SELECT users.name, logins.ip, COUNT(*) AS failures
FROM logins JOIN users ON users.id = logins.user_id
WHERE logins.ok = 0
GROUP BY users.name, logins.ip
ORDER BY failures DESC
""").fetchall())
```

It prints `[('karim', '203.0.113.9', 3), ('sadia', '10.0.0.5', 1)]`. Now write these yourself:

1. Which users have never logged in? (`LEFT JOIN`, then look for `NULL`)
2. Which addresses had both a failure and a success?
3. Show only users with 3 or more failures (`HAVING`)

The answers are `rafi`, both addresses, and `karim`.

## Using AI to write scripts

Use it, but be able to explain every line before you run it, never paste secrets or customer data into a tool your company hasn't approved, and check that any package it suggests really exists and is the one you meant. Attackers register names that look right.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [Automate the Boring Stuff](https://automatetheboringstuff.com/), free online | The basics, then files, regular expressions, CSV and JSON | 24 |
| [SQLBolt](https://sqlbolt.com/) | Lessons 1 to 12 | 6 |
| [The Linux Command Line](https://linuxcommand.org/tlcl.php) | Part 4, shell scripts | 8 |
| [Pro Git](https://git-scm.com/book/en/v2) | Chapters 1 to 3 | 4 |
| Labs 1 and 2, and the exercises below |  | 10 |

## Do this

1. [Lab 1: Log detective](../labs/01-log-detective/README.md)
2. [Lab 2: Port scanner](../labs/02-port-scanner/README.md)
3. Write a script that checks a list of your own sites for certificate expiry dates
4. Put all of it on GitHub with a README. Check there are no passwords in it before you push

## You're ready to move on when

- You can write a log parser without copying one
- You can explain why the first SQL example is dangerous
