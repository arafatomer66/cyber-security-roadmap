# Lab 1: Log detective

Someone has been guessing SSH passwords on a server. Did they get in?

## Your job

Fill in `starter.py`:

1. `parse_line(line)`: return `{"time", "result", "user", "ip"}` for a login line, or `None` for anything else
2. `failed_by_ip(lines)`: count failures for each address
3. `find_breakins(lines, threshold=5, window_minutes=10)`: the successful login events (the dicts from `parse_line`) that had at least `threshold` failures from the same address in the window right before them

Two details from real servers: newer versions write `sshd-session[...]` instead of `sshd[...]`, and logins with a key have more text after `ssh2`. The tests check both.

Run it on `auth.log` and answer: which address got in, as which user, and when?

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Warm up first</summary>

Take one line from `auth.log` and get only the address out of it: `re.search(r"from (\S+) port", line)`. Print `match[1]`. Then add the user, then the time. Build the pattern one piece at a time, and test after every piece.

</details>

<details markdown="1">
<summary>The username trick</summary>

The real address is the **last** `from ... port ... ssh2` on the line. Tie your pattern to the end with `$` (after `ssh2` there may be `: ED25519 SHA256:...`), and let the username be greedy (`.*`).

</details>

<details markdown="1">
<summary>The time window</summary>

Keep a list of failure times for each address. When you see a success, count the ones where `success_time - failure_time <= window`. `timedelta(minutes=10)` gives you the window.

</details>

## Think about

- The username in the log is typed by the attacker. What if someone logs in as `x from 192.168.10.21 port 22 ssh2`? There's a test for it. This is called log injection
- One address in the log fails a few times and then logs in, and it's innocent. What's the difference?
- An attacker who tries once an hour gets past your rule. What would you add?
- What about one password tried against many users?
