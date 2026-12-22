# Labs

Fourteen small labs. Python 3.8 or newer, nothing else to install (on a Mac, get Python from python.org or Homebrew, see [Setup](../SETUP.md)). Everything stays on your own machine.

| # | Lab | Module | You practise |
|---|---|---|---|
| 1 | [Log detective](01-log-detective/README.md) | 03, 10 | Parsing logs, spotting a break in |
| 2 | [Port scanner](02-port-scanner/README.md) | 02, 03 | Sockets, what a scan really is |
| 3 | [Password storage](03-password-storage/README.md) | 05 | Fast versus slow hashes, salts |
| 4 | [Token checker](04-token-checker/README.md) | 06 | Validating a JWT properly |
| 5 | [Injection and access control](05-injection-and-access/README.md) | 07 | Exploiting, then fixing, two classic bugs |
| 6 | [Policy auditor](06-policy-auditor/README.md) | 16 | Reading cloud permissions |
| 7 | [Phishing triage](07-phishing-triage/README.md) | 11 | Taking an email apart safely |
| 8 | [Incident timeline](08-incident-timeline/README.md) | 11 | Joining logs, time zones, finding the scope |
| 9 | [Safe agent](09-safe-agent/README.md) | 17 | Limits that hold when the model is fooled |
| 10 | [Secret scanner](10-secret-scanner/README.md) | 15 | Finding keys without crying wolf |
| 11 | [Kerberoast hunt](11-kerberoast-hunt/README.md) | 10, 14 | Detecting an AD attack from events |
| 12 | [Fix first](12-fix-first/README.md) | 08 | Prioritising with KEV, EPSS and context |
| 13 | [Triage queue](13-triage-queue/README.md) | 10, 11 | Ten alerts, four logs, five detections in SQL |
| 14 | [Build a login](14-build-a-login/README.md) | 07 | Sessions, cookies, CSRF, safe output. Do it before Lab 5 |

## How they work

Each folder has `starter.py` (you fill in the TODOs), `test_lab.py` (tells you when you're done) and `solution.py`. Stuck for 45 minutes? Open one hint in the lab's page. Stuck for two hours? Read the solution, then redo it tomorrow from memory.

```bash
cd labs/01-log-detective
python3 test_lab.py             # tests your starter.py
LAB=solution python3 test_lab.py   # tests the solution
```

On Windows PowerShell: `$env:LAB="solution"; python test_lab.py`

To check every solution at once: `python3 labs/run_tests.py` from the repo root.

The tests get tested too. `python3 labs/check_tests.py` feeds them 64 wrong answers, such as storing plain passwords or removing quotes instead of using parameters, and makes sure every one is rejected.
