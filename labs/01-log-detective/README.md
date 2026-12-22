# Lab 1: Log detective

Someone has been guessing SSH passwords on a server. Did they get in?

## Your job

Fill in `starter.py`:

1. `parse_line(line)`: return `{"time", "result", "user", "ip"}` for a login line, or `None` for anything else
2. `failed_by_ip(lines)`: count failures for each address
3. `find_breakins(lines, threshold=5, window_minutes=10)`: the successful login events (the dicts from `parse_line`) that had at least `threshold` failures from the same address in the window right before them

Run it on `auth.log` and answer: which address got in, as which user, and when?

## Think about

- The username in the log is typed by the attacker. What if someone logs in as `x from 192.168.10.21 port 22 ssh2`? There's a test for it. This is called log injection
- One address in the log fails a few times and then logs in, and it's innocent. What's the difference?
- An attacker who tries once an hour gets past your rule. What would you add?
- What about one password tried against many users?
