# 15. AppSec and DevSecOps

> **Track:** AppSec · **Time:** 50 hours · **Before this:** module 07 and comfort with one programming language · **You'll be able to:** make the secure way the easy way for a development team

There may be one of you for a hundred developers. You can't review everything, so your real product is guardrails, good defaults and trust.

## Security at each step

| Step | What to add | Example tools |
|---|---|---|
| Design | A short threat model for risky features | A whiteboard |
| Code | Secure libraries, review checklist | Framework defaults |
| Commit | Secret scanning | Gitleaks |
| Build | SAST and dependency checks | Semgrep, CodeQL, Trivy |
| Test | DAST, authorisation tests | ZAP, your own tests |
| Deploy | Infrastructure and image checks, signing | Checkov, Cosign |
| Run | Logs, alerts, a way to report bugs | `security.txt` |

Start with secret scanning and dependency updates. They have the best return for the least annoyance.

## Rolling out a scanner without being hated

1. Run it quietly and look at the results yourself
2. Turn off the noisy rules
3. Show developers only **new** issues in the code they changed
4. Block the build only for high confidence, serious issues
5. Work through the old backlog separately

Turning on every rule and blocking every build on day one is how security teams lose their welcome.

## Supply chain

- Commit lock files and pin versions, including CI actions, ideally to a commit hash
- Give build jobs short lived credentials with minimal rights
- Keep an SBOM, a list of what's in your software, so you can answer "are we affected?" in minutes
- Protect the main branch and the pipeline config like production, because they are production

## Reviewing code

Follow untrusted input from where it enters to where it's used. Read these first: login, permission checks, file handling, raw queries, shell calls, deserialisation, payments. For every endpoint ask: "who is allowed to call this, and where is that checked?"

If you find one bug, look for its siblings. Then ask how to make the whole class impossible.

## AI written code

Treat it like code from a fast, confident new joiner. Same review, same tests, same scanners. Watch especially for missing authorisation checks, invented packages and outdated patterns.

## Worked example: reviewing a pull request

A developer adds an invoice download. Find the problems before you read on. There are five.

```python
@app.get("/invoices/<id>/download")
@login_required
def download_invoice(id):
    row = db.execute(f"SELECT path, total FROM invoices WHERE id = {id}").fetchone()
    name = request.args.get("name", "invoice.pdf")
    try:
        return send_file("/data/invoices/" + row["path"], download_name=name)
    except Exception as e:
        return str(e), 500
```

1. **SQL injection.** `id` goes straight into the query
2. **No ownership check.** Any logged in customer can download any invoice
3. **Missing row not handled.** `row` can be `None`, which ends up in the next problem
4. **Errors go to the user,** with paths and internal details
5. **The user picks the download name.** With `?name=invoice.exe`, a link to your trusted site saves a file with a name the attacker chose

Is there a path traversal too? Only if a user can control `path` in the database. That's a question for the developer, not a finding yet.

A better version:

```python
@app.get("/invoices/<int:id>/download")
@login_required
def download_invoice(id):
    row = db.execute(
        "SELECT path FROM invoices WHERE id = ? AND customer_id = ?",
        (id, current_user.id),
    ).fetchone()
    if row is None:
        abort(404)
    return send_from_directory("/data/invoices", row["path"], download_name="invoice.pdf")
```

And a comment that helps instead of scolding:

> This lets any logged in customer download any invoice, because we don't check who owns it. Could you add `customer_id` to the lookup, like `get_order` does? A test where user A asks for user B's invoice would keep it that way. Happy to pair on it.

## Turn that bug into a rule

Now make sure nobody writes it again. A Semgrep rule for queries built from f-strings:

```yaml
rules:
  - id: sql-from-fstring
    languages: [python]
    severity: ERROR
    message: Query built from an f-string. Use parameters instead.
    pattern: $DB.execute(f"...", ...)
```

```bash
semgrep scan --config sql-rule.yml --metrics=off .
```

It won't catch a query built on one line and run on the next, so it's a safety net, not proof. No simple rule can catch the missing ownership check. That's why you need tests and people.

## The test that matters most

```python
def test_customer_cannot_download_someone_elses_invoice(client_a, invoice_of_b):
    response = client_a.get(f"/invoices/{invoice_of_b.id}/download")
    assert response.status_code == 404
```

Write one for every endpoint with an ID in it. It's cheap and it covers the number one web risk.

## Local checks before every push

You don't need a paid pipeline to start. Gitleaks, Semgrep and Trivy all run on your laptop:

```bash
gitleaks git .                 # secrets, including history
semgrep scan --config sql-rule.yml --metrics=off .
trivy fs --scanners vuln .     # known problems in dependencies
```

## Your first 90 days in an AppSec job

| When | What |
|---|---|
| Month 1 | List the apps, who owns them, what data they hold. Meet every team. Fix nothing yet |
| Month 2 | Secret scanning, dependency updates, and a way to ask security a question |
| Month 3 | Threat model the riskiest app with its team. Pick one bug class to get rid of |

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/) | Method, then the parts on injection and authorisation | 6 |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | Level 1. Check one app you wrote against it | 6 |
| [Semgrep's rule docs](https://semgrep.dev/docs/writing-rules/overview) | Pattern syntax, then write two rules | 6 |
| [SLSA](https://slsa.dev/) | The overview and the threats page | 2 |
| PortSwigger, access control and injection | Read the source of each bug and write the fix | 10 |
| Lab 10, your pipeline and your authorisation tests |  | 20 |

## Do this

1. [Lab 10: Secret scanner](../labs/10-secret-scanner/README.md)
2. Take an open source or personal project and build a pipeline with secret scanning, SAST and dependency checks. Free tiers have limits, so check them, or run the tools locally
3. Write one custom Semgrep rule for a bug you actually found
4. Write authorisation tests that prove user A can't touch user B's data

## You're ready when

- You can review a pull request for security in 30 minutes and leave comments developers thank you for
