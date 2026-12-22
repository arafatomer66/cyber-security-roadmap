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

## Do this

1. Take an open source or personal project and build a pipeline with secret scanning, SAST and dependency checks. Free tiers have limits, so check them, or run the tools locally
2. Write one custom Semgrep rule for a bug you actually found
3. Write authorisation tests that prove user A can't touch user B's data

## You're ready when

- You can review a pull request for security in 30 minutes and leave comments developers thank you for
