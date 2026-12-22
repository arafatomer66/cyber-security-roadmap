# The week by week plan

This assumes 10 to 12 hours a week. Split it roughly like this: one third reading, two thirds hands on. If a week takes you two, that's fine. Move on when you pass the checkpoint, not when the calendar says so.

## The full plan (52 weeks)

### Phase 1: Foundations (weeks 1 to 14)

| Weeks | Learn | Do |
|---|---|---|
| 1 | [Module 00](guide/00-the-field.md), [Legal and ethics](LEGAL-AND-ETHICS.md) | Set up VirtualBox or UTM, one Ubuntu VM, a GitHub repo for notes |
| 2 to 5 | [Module 01](guide/01-operating-systems.md) | OverTheWire Bandit, levels 0 to 20 |
| 6 to 9 | [Module 02](guide/02-networking.md) | Capture and explain DNS, TCP and TLS in Wireshark |
| 10 to 14 | [Module 03](guide/03-scripting-and-sql.md) | [Lab 1](labs/01-log-detective/README.md) and [Lab 2](labs/02-port-scanner/README.md) |

**Checkpoint:** you can explain, without notes, everything that happens when you type a web address and press enter. You can write a 50 line Python script that parses a log file.

### Phase 2: Security core (weeks 15 to 22)

| Weeks | Learn | Do |
|---|---|---|
| 15 to 16 | [Module 04](guide/04-security-fundamentals.md) | Threat model an app you use daily, then compare with the [example](examples/01-threat-model.md) |
| 17 to 18 | [Module 05](guide/05-cryptography.md) | [Lab 3](labs/03-password-storage/README.md) |
| 19 to 20 | [Module 06](guide/06-identity-and-access.md) | [Lab 4](labs/04-token-checker/README.md) |
| 21 to 22 | Review for an entry certification | Sit it, or do the practice exams and save the money |

**Checkpoint:** given a small system diagram, you can list the likely threats, rank them, and propose a control for each.

### Phase 3: Hands on (weeks 23 to 34)

| Weeks | Learn | Do |
|---|---|---|
| 23 to 27 | [Module 07](guide/07-web-and-api-security.md) | [Lab 5](labs/05-injection-and-access/README.md), PortSwigger apprentice labs, Juice Shop |
| 28 | [Module 08](guide/08-vulnerability-management.md) | [Lab 12](labs/12-fix-first/README.md). Scan your own lab VM and write a prioritised fix list |
| 29 to 30 | [Module 09](guide/09-hardening-and-defence.md) | Harden the VM, scan it again, compare |
| 31 to 34 | [Module 10](guide/10-logging-and-detection.md) | Home SIEM: ship logs, write five detections |

**Checkpoint:** you attacked a deliberately vulnerable app, fixed one flaw in code, and wrote a detection that catches the attack. Write it up. This is your first portfolio piece.

### Phase 4: One track (weeks 35 to 46)

Pick **one**.

| Track | Modules | Main practice | Certification that fits |
|---|---|---|---|
| Blue team | 11, 12, skim 14 | Labs 7, 8 and 11, CyberDefenders, home SIEM | CySA+ or SC-200 |
| Red team | 13, 14 | Hack The Box, PortSwigger practitioner labs | PenTest+, later OSCP |
| AppSec | 15, back through 07 | Lab 10, review open source code, build a secure pipeline | Portfolio beats certificates here |
| Cloud | 16, back through 06 | Lab 6, flaws.cloud, your own locked down account | AWS Security Specialty |
| GRC | 18, back through 04 | Write a full risk assessment for a made up company | ISO 27001 Lead Implementer, later CISM |
| AI security | 17, plus 07 and 15 | Lab 9, attack and fix your own LLM app | None matters yet, build things |

**Checkpoint:** two finished projects from [PROJECTS.md](PROJECTS.md) in your track, each with a written report a stranger can follow.

### Phase 5: Job (weeks 47 to 52)

[Module 19](guide/19-getting-the-job.md) and [interview questions](INTERVIEW.md). Polish three write ups, do five mock interviews, apply every week. Start applying earlier if you pass the Phase 3 checkpoint. Many people do.

## The developer route

24 weeks. You already have code, HTTP and databases, and that's a big head start. AppSec, cloud and AI security are the natural landing spots.

| Weeks | What |
|---|---|
| 1 | Modules 00 and 04, legal page, skills matrix |
| 2 to 4 | Gaps only in 01 and 02. Most developers are weaker at networking than they think |
| 5 to 7 | Modules 05 and 06, labs 3 and 4 |
| 8 to 12 | Module 07 properly. Lab 5 and all PortSwigger apprentice labs |
| 13 to 14 | Modules 08 and 10 |
| 15 to 21 | Module 15, then 16 or 17. Two projects |
| 22 to 24 | Module 19, write ups, applications |

Quickest win: become the security person on the team you're already on. Offer to own dependency updates, threat modelling and the login code. That's real experience and it goes on your CV.

## The IT route

28 weeks. You know systems, users and outages. Blue team and cloud are the natural landing spots.

| Weeks | What |
|---|---|
| 1 | Modules 00 and 04, legal page, skills matrix |
| 2 to 7 | Module 03 with care. Scripting is usually the gap. Labs 1 and 2 |
| 8 to 11 | Modules 05 and 06, labs 3 and 4 |
| 12 to 15 | Module 07, enough to understand the attacks you'll be detecting |
| 16 to 20 | Modules 08, 09 and 10, the home SIEM |
| 21 to 25 | Module 11, plus 14 or 16. Two projects |
| 26 to 28 | Module 19, write ups, applications |

## Keeping going

- **Keep a weekly log.** Three lines: what I learned, what I built, what confused me.
- **Stuck for more than 45 minutes on a lab?** Read a hint. Stuck for two hours? Read the solution, then redo it from scratch the next day.
- **Missed a few weeks?** Don't restart. Redo the last checkpoint and carry on.
