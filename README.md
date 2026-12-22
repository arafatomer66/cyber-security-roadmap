# Cyber Security Roadmap

**From zero to ready for your first security job, one step at a time.**

Most roadmaps are a picture with fifty tool names on it. This one tells you what to learn, in what order, what to build to prove it, and when you're ready to move on. Mostly free resources, everything runs on a laptop.

[![Read the site](https://img.shields.io/badge/read-the%20site-0a6b4a?style=for-the-badge)](https://arafatomer66.github.io/cyber-security-roadmap/)

![modules](https://img.shields.io/badge/modules-21-1f2430?style=flat-square)
![labs](https://img.shields.io/badge/runnable%20labs-14-1f2430?style=flat-square)
![examples](https://img.shields.io/badge/worked%20examples-6-1f2430?style=flat-square)
![tracks](https://img.shields.io/badge/career%20tracks-6-1f2430?style=flat-square)
![license](https://img.shields.io/badge/license-CC%20BY%204.0-1f2430?style=flat-square)

## The whole road in one picture

```mermaid
flowchart TD
    A["Phase 1: Foundations<br/>Linux, Windows, networking, scripting"] --> B["Phase 2: Security core<br/>risk, crypto, identity"]
    B --> C["Phase 3: Hands on<br/>web, vulnerabilities, hardening, detection"]
    C --> D{"Phase 4: Pick one track"}
    D --> E["Blue team<br/>SOC, incident response"]
    D --> F["Red team<br/>pentesting, Active Directory"]
    D --> G["AppSec<br/>secure code, pipelines"]
    D --> H["Cloud security"]
    D --> I["GRC<br/>risk and compliance"]
    D --> J["AI security"]
    E & F & G & H & I & J --> K["Phase 5: Portfolio and job"]
    K --> L["Senior: architecture and leadership"]
```

## Start here

| You are | Do this | Rough time |
|---|---|---|
| **Everyone, first** | [Set up your lab](SETUP.md) | One evening |
| **New to tech** | [The full plan](ROADMAP.md) from week 1 | 52 weeks at 10 to 12 hours a week |
| **A developer** | [The developer route](ROADMAP.md#the-developer-route) | 33 weeks |
| **In IT support, sysadmin or networking** | [The IT route](ROADMAP.md#the-it-route) | 35 weeks |
| **Not sure where you stand** | [Skills matrix](SKILLS-MATRIX.md), ten minutes | |

It gets you ready to apply, with proof. How long the job search takes depends on where you live, and starting in IT support is a normal way in.

Before you touch any hacking tool, read [Legal and ethics](LEGAL-AND-ETHICS.md). It's short and it matters more than any module.

## The course

### Phase 1: Foundations

| # | Module | You'll be able to |
|---|---|---|
| 00 | [The field and its jobs](guide/00-the-field.md) | Choose a direction with open eyes |
| 01 | [Operating systems](guide/01-operating-systems.md) | Work in Linux and Windows from the command line |
| 02 | [Networking](guide/02-networking.md) | Read a packet capture and explain it |
| 03 | [Scripting and SQL](guide/03-scripting-and-sql.md) | Automate a boring security task |

### Phase 2: Security core

| # | Module | You'll be able to |
|---|---|---|
| 04 | [Security fundamentals](guide/04-security-fundamentals.md) | Threat model a real system |
| 05 | [Cryptography](guide/05-cryptography.md) | Choose the right primitive and spot misuse |
| 06 | [Identity and access](guide/06-identity-and-access.md) | Explain login, tokens and least privilege |

### Phase 3: Hands on security

| # | Module | You'll be able to |
|---|---|---|
| 07 | [Web and API security](guide/07-web-and-api-security.md) | Find and fix the OWASP Top 10 |
| 08 | [Vulnerability management](guide/08-vulnerability-management.md) | Decide what gets patched first |
| 09 | [Hardening and defence](guide/09-hardening-and-defence.md) | Lock down a server and a network |
| 10 | [Logging and detection](guide/10-logging-and-detection.md) | Write a detection and triage its alerts |

### Phase 4: Specialise

| # | Module | Track |
|---|---|---|
| 11 | [Incident response and forensics](guide/11-incident-response.md) | Blue |
| 12 | [Malware analysis](guide/12-malware-analysis.md) | Blue |
| 13 | [Penetration testing](guide/13-penetration-testing.md) | Red |
| 14 | [Active Directory](guide/14-active-directory.md) | Red and blue |
| 15 | [AppSec and DevSecOps](guide/15-appsec-and-devsecops.md) | AppSec |
| 16 | [Cloud security](guide/16-cloud-security.md) | Cloud |
| 17 | [AI and LLM security](guide/17-ai-security.md) | AI |
| 18 | [Governance, risk and compliance](guide/18-grc.md) | GRC |

### Phase 5: Career

| # | Module | You'll be able to |
|---|---|---|
| 19 | [Getting the job](guide/19-getting-the-job.md) | Apply with proof, not claims |
| 20 | [Going senior](guide/20-going-senior.md) | Design systems and influence decisions |

## Everything else

- [Labs](labs/README.md): fourteen small Python labs with 111 tests, no installs beyond Python
- [Worked examples](examples/README.md): a finished threat model, pentest report, incident report, risk assessment, portfolio write up, and an attack, fix, detect project with code
- [Projects](PROJECTS.md): portfolio projects for each track
- [Certifications](CERTIFICATIONS.md): which ones, in what order, and which to skip
- [Interview questions](INTERVIEW.md): with what a good answer covers
- [Resources](RESOURCES.md): the short list, not a link dump
- [Glossary](GLOSSARY.md)

## Five things I'd tell anyone starting

1. **Foundations are the shortcut.** People who skip networking and Linux get stuck later and don't know why.
2. **Build and break the same thing.** Attack it, fix it, then detect the attack. You learn three jobs at once.
3. **Write everything down.** Reports are the actual product of most security jobs.
4. **One track, one year.** Being decent at everything gets fewer interviews than being good at one thing.
5. **Tools change, ideas don't.** Learn why the tool works.

Go deeper on identity: [How to become an IAM Architect](https://github.com/arafatomer66/iam-architect-roadmap).

## License

[CC BY 4.0](LICENSE). Use it, teach from it, adapt it, credit it. Exam codes, prices and versions were checked in December 2026, so confirm on the official page before you pay for anything.
