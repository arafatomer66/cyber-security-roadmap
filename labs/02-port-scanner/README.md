# Lab 2: Port scanner

A port scanner sounds clever. It's a loop that tries to connect. Write one and nmap stops being magic.

**Only scan your own machine or lab.** The starter refuses anything that isn't this computer. Leave that check in.

## Your job

Fill in `starter.py`:

1. `is_open(host, port, timeout=0.5)`: `True` if a TCP connection succeeds
2. `scan(host, ports)`: sorted list of open ports, checked in parallel

Try it: run `python3 -m http.server 8000 --bind 127.0.0.1` in one terminal and scan in another.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Is it open?</summary>

`socket.create_connection((host, port), timeout=timeout)` inside `try`. It works: close it and return `True`. It raises `OSError`: return `False`. Use `with` so it always closes.

</details>

<details markdown="1">
<summary>Many at once</summary>

`with ThreadPoolExecutor(100) as pool: results = pool.map(...)`. `map` gives results in the same order as the ports, so you can `zip` them together.

</details>

## Think about

- What do you see in Wireshark for an open port? A closed one?
- How would a defender notice your scan? Which log would show it?
- "Closed" and "filtered" are different answers. Why?
