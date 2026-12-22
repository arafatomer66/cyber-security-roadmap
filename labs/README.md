# Labs

Six small labs. Python 3.8 or newer, nothing to install, everything stays on your own machine.

| # | Lab | Module | You practise |
|---|---|---|---|
| 1 | [Log detective](01-log-detective/README.md) | 03, 10 | Parsing logs, spotting a break in |
| 2 | [Port scanner](02-port-scanner/README.md) | 02, 03 | Sockets, what a scan really is |
| 3 | [Password storage](03-password-storage/README.md) | 05 | Fast versus slow hashes, salts |
| 4 | [Token checker](04-token-checker/README.md) | 06 | Validating a JWT properly |
| 5 | [Injection and access control](05-injection-and-access/README.md) | 07 | Exploiting, then fixing, two classic bugs |
| 6 | [Policy auditor](06-policy-auditor/README.md) | 16 | Reading cloud permissions |

## How they work

Each folder has `starter.py` (you fill in the TODOs), `test_lab.py` (tells you when you're done) and `solution.py` (try for 45 minutes before you look).

```bash
cd labs/01-log-detective
python3 test_lab.py             # tests your starter.py
LAB=solution python3 test_lab.py   # tests the solution
```

On Windows PowerShell: `$env:LAB="solution"; python test_lab.py`

To check every solution at once: `python3 labs/run_tests.py` from the repo root.
