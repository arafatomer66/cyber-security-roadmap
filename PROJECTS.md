# Portfolio projects

Two finished projects beat ten started ones. Each needs a write up: problem, approach, evidence, result, what's next. Only use your own lab or systems you have permission for.

## Everyone (after Phase 3)

**Attack, fix, detect.** Run a vulnerable app, exploit one flaw, fix it in code, and write a detection that catches the attack. Show all three sides. If you only do one project, do this.

## Blue team

1. **Home SIEM.** Two machines, central logs, five detections with ATT&CK mapping, test steps and false positive notes
2. **Investigation report.** Take a public forensic image or capture and write a timeline, findings and recommendations
3. **Phishing toolkit.** A script that pulls links, domains and attachment hashes out of an email file without opening anything

## Red team

1. **Full mock pentest.** A small lab network and a client quality report
2. **AD attack path.** Build it, exploit it, detect it, fix it
3. **Your own methodology.** A checklist you really use, improved after every machine

## AppSec

1. **Secure pipeline.** Secret scanning, SAST, dependency and image checks on a real project, with tuning notes
2. **Code review.** Review an open source project. Report anything real privately and publish only after it's fixed
3. **Kill a bug class.** Pick one, write a custom rule and a safe helper function, show the before and after

## Cloud

1. **Secure account in Terraform.** Logging, guardrails, least privilege, budget alert
2. **Leaked key drill.** Leak a harmless key inside your own test account, investigate through the audit logs, write the playbook
3. **Extend [Lab 6](labs/06-policy-auditor/README.md)** to read real policies from your own account

## GRC

1. **Risk assessment** for a made up 30 person company, with register and yearly plan
2. **Gap analysis** against CIS Controls Implementation Group 1
3. **Incident tabletop kit.** Scenario, surprises, facilitator notes and a review template

## AI security

1. **Break and fix a chatbot.** Indirect prompt injection with measured success rates before and after
2. **Safe agent design.** A small agent with permissions enforced in code and human approval, plus its threat model
3. **Retrieval with permissions.** Prove that user A can never get user B's documents

## Check before you publish

- [ ] No real company data, secrets, keys or personal details, **including in git history**
- [ ] A stranger can follow it
- [ ] It says what didn't work
- [ ] Two pages or less, with a three line summary on top
