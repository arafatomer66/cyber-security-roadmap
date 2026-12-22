# The week by week plan

This assumes 10 to 12 hours a week. In the first weeks about half of that is reading and watching. From week 23 it's mostly hands on. If a week takes you two, that's fine. Move on when you pass the checkpoint, not when the calendar says so.

**What this gets you:** ready to apply, with proof. It doesn't promise a job in a year. The search itself often takes months, and many people start in IT support, networking or a managed service provider and move across. That counts.

**How long, honestly?** 52 weeks for most tracks and 56 for red team. Security+ adds 5 to 10 weeks if you need it.

## The full plan (52 weeks)

### Foundations (weeks 1 to 14)

| Weeks | Learn | Do |
|---|---|---|
| 1 | [Set up your lab](SETUP.md), [Module 00](guide/00-the-field.md), [Legal and ethics](LEGAL-AND-ETHICS.md) | One Ubuntu VM, one notes repo |
| 2 to 5 | [Module 01](guide/01-operating-systems.md) | OverTheWire Bandit, levels 0 to 20 |
| 6 to 9 | [Module 02](guide/02-networking.md) | Capture and explain DNS, TCP and TLS in Wireshark |
| 10 to 14 | [Module 03](guide/03-scripting-and-sql.md) | [Lab 1](labs/01-log-detective/README.md) and [Lab 2](labs/02-port-scanner/README.md) |

**Checkpoint:** you can explain, without notes, everything that happens when you type a web address and press enter. You can write a 50 line Python script that parses a log file.

### Security core (weeks 15 to 22)

| Weeks | Learn | Do |
|---|---|---|
| 15 to 16 | [Module 04](guide/04-security-fundamentals.md) | Threat model an app you use daily, then compare with the [example](examples/01-threat-model.md) |
| 17 to 18 | [Module 05](guide/05-cryptography.md) | [Lab 3](labs/03-password-storage/README.md) |
| 19 to 20 | [Module 06](guide/06-identity-and-access.md) | [Lab 4](labs/04-token-checker/README.md) |
| 21 to 22 | Review everything so far | Optional: sit ISC2 CC, which this block prepares you for |

**Checkpoint:** given a small system diagram, you can list the likely threats, rank them, and propose a control for each.

### Hands on security (weeks 23 to 34)

| Weeks | Learn | Do |
|---|---|---|
| 23 to 27 | [Module 07](guide/07-web-and-api-security.md) | [Lab 14](labs/14-build-a-login/README.md) first, then [Lab 5](labs/05-injection-and-access/README.md), PortSwigger apprentice labs, Juice Shop |
| 28 | [Module 08](guide/08-vulnerability-management.md) | [Lab 12](labs/12-fix-first/README.md). Scan an old image, write a prioritised fix list, scan again |
| 29 to 30 | [Module 09](guide/09-hardening-and-defence.md) | Harden the VM, scan it again, compare |
| 31 to 34 | [Module 10](guide/10-logging-and-detection.md) | [Lab 13](labs/13-triage-queue/README.md), then the home SIEM (16 GB) or your own detections on the lab's data (8 GB) |

**Checkpoint:** you attacked a deliberately vulnerable app, fixed one flaw in code, and wrote a detection that catches the attack. Write it up, using [this example](examples/06-attack-fix-detect.md) as the bar. This is your first portfolio piece.

**Security+?** Take it here if your local adverts ask for it. Plan another 60 to 100 hours on top, because it covers a lot of ground this plan doesn't. Details in [Certifications](CERTIFICATIONS.md).

### Pick one track (weeks 35 to 46)

One track, twelve weeks. Every track has a check halfway, so you find out early if it isn't for you.

#### Blue team

| Weeks | What | You end up with |
|---|---|---|
| 35 to 38 | [Module 11](guide/11-incident-response.md), Labs 7 and 8 | Three one page playbooks |
| 39 to 40 | [Module 14](guide/14-active-directory.md), the first half and Lab 11 | **Halfway check:** one AD attack, detected and explained |
| 41 to 42 | [Module 12](guide/12-malware-analysis.md), levels 1 and 2 only | One page report on a training sample |
| 43 to 46 | Two [projects](PROJECTS.md), plus two CyberDefenders investigations | Two write ups |

#### Red team (16 weeks, so your plan is 56)

| Weeks | What | You end up with |
|---|---|---|
| 35 to 38 | [Module 13](guide/13-penetration-testing.md), five easy machines | Your own checklist |
| 39 to 42 | Five more machines, PortSwigger practitioner labs | **Halfway check:** a machine solved without hints, written up as a client report |
| 43 to 46 | [Module 14](guide/14-active-directory.md), all of it | One AD path: attack, detection, fix |
| 47 to 50 | A full mock pentest on a small lab network | A report like the [example](examples/02-pentest-report.md) |

#### AppSec

| Weeks | What | You end up with |
|---|---|---|
| 35 to 39 | [Module 15](guide/15-appsec-and-devsecops.md), Lab 10 | A repo with secret, code and dependency checks |
| 40 to 41 | PortSwigger practitioner labs on access control, injection and XSS | **Halfway check:** a code review of an open source app, ten comments you'd stand behind |
| 42 to 46 | Two [projects](PROJECTS.md) | A custom rule, authorisation tests, two write ups |

#### Cloud security

| Weeks | What | You end up with |
|---|---|---|
| 35 to 37 | [Module 16](guide/16-cloud-security.md), the first half, Lab 6 | Your own account locked down |
| 38 to 39 | [Terraform basics](https://developer.hashicorp.com/terraform/tutorials/aws-get-started), then rebuild that account as code | **Halfway check:** destroy it and rebuild it from code in ten minutes |
| 40 to 41 | The rest of 16: flaws.cloud, containers | The leaked key runbook, tried once |
| 42 to 46 | Two [projects](PROJECTS.md) | The leaked key drill, two write ups |

#### GRC

| Weeks | What | You end up with |
|---|---|---|
| 35 to 38 | [Module 18](guide/18-grc.md) | A risk register for a made up company |
| 39 to 40 | Compare that company with CIS Controls Implementation Group 1 | **Halfway check:** a gap report someone non technical understood |
| 41 to 42 | Vendor reviews, evidence and audit practice | Two vendor reviews from public documents |
| 43 to 46 | Two [projects](PROJECTS.md) | A tabletop kit, a one year plan |

#### AI security

| Weeks | What | You end up with |
|---|---|---|
| 35 to 37 | [Module 15](guide/15-appsec-and-devsecops.md): reviewing code and the test that matters most | A code review with five comments, one authorisation test |
| 38 to 41 | [Module 17](guide/17-ai-security.md), Lab 9, the [practice chatbot](examples/chatbot/README.md) | **Halfway check:** a bot attacked, with a measured success rate |
| 42 to 46 | Two [projects](PROJECTS.md) | Before and after numbers, a threat model, two write ups |

**Checkpoint for everyone:** two finished projects in your track, each with a report a stranger can follow.

### Career (weeks 47 to 52)

[Module 19](guide/19-getting-the-job.md) and the [interview questions](INTERVIEW.md). Polish your write ups, do five mock interviews, apply every week. Start applying earlier if you passed the hands on checkpoint. Many people do.

## The developer route

33 weeks. You already have code, HTTP and databases. AppSec, cloud and AI security are the natural landing spots.

| Weeks | What |
|---|---|
| 1 | [Setup](SETUP.md), module 00, legal page, [skills matrix](SKILLS-MATRIX.md) |
| 2 to 4 | Your gaps in 01 and 02. Skip 03. Most developers are weaker at networking than they think |
| 5 to 6 | Module 04 |
| 7 to 10 | Modules 05 and 06, Labs 3 and 4 |
| 11 to 14 | Module 07 and Lab 5 (Lab 14 is optional for you). You'll be faster than the label, because you know how the apps work |
| 15 | Module 08 and Lab 12 |
| 16 to 17 | Module 09 |
| 18 to 20 | Module 10, without the home SIEM: Lab 13, and one detection written in three query languages |
| 21 to 25 | One of 15, 16 or 17, with its lab |
| 26 to 29 | Two projects |
| 30 to 33 | Module 19, write ups, applications |

Quickest win: become the security person on the team you're already on. Offer to own dependency updates, threat modelling and the login code. That's real experience and it goes on your CV.

## The IT route

35 weeks. You know systems, users and outages. Blue team and cloud are the natural landing spots.

| Weeks | What |
|---|---|
| 1 | [Setup](SETUP.md), module 00, legal page, [skills matrix](SKILLS-MATRIX.md) |
| 2 to 6 | Module 03 with care, Labs 1 and 2. Scripting is usually the gap. Dip into 01 and 02 where you're rusty |
| 7 to 8 | Module 04 |
| 9 to 12 | Modules 05 and 06, Labs 3 and 4 |
| 13 to 15 | Module 07 in short: the web on one page, the Top 10, access control, injection and XSS, with Labs 14 and 5. Skip the rest for now |
| 16 | Module 08 and Lab 12 |
| 17 to 18 | Module 09 |
| 19 to 22 | Module 10 with Lab 13 and the home SIEM |
| 23 to 27 | Module 11 with Labs 7 and 8, or module 16 with Lab 6. Blue teamers add the first half of 14 |
| 28 to 31 | Two projects |
| 32 to 35 | Module 19, write ups, applications |

## Keeping going

- **Keep a weekly log.** Three lines: what I learned, what I built, what confused me.
- **Stuck for more than 45 minutes on a lab?** Open one hint. Stuck for two hours? Read the solution, then redo it from scratch the next day.
- **Missed a few weeks?** Don't restart. Redo the last checkpoint and carry on.
