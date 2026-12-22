# 13. Penetration testing

> **Track:** red · **Time:** 80 hours and up · **Before this:** Phase 3 and [Legal and ethics](../LEGAL-AND-ETHICS.md) · **You'll be able to:** test a scoped target methodically and write a report people act on

A pentest answers a question: "what could an attacker do to this, and what should we fix first?" Getting root is only evidence for the answer.

## The method

1. **Scope and rules.** In writing, or you don't start
2. **Recon.** Public information, domains, technology in use
3. **Enumeration.** Every service, version, user and share. This is where tests are won
4. **Exploitation.** Prove the weakness with the least harm possible
5. **Privilege escalation.** From a normal user to an admin
6. **Lateral movement.** Only where the scope allows it
7. **Clean up.** Remove your files and accounts, and list anything you couldn't
8. **Report**

When you're stuck, you usually haven't enumerated enough.

## Tools, and what they're for

| Job | Tool |
|---|---|
| Ports and services | Nmap |
| Web | Burp Suite, ffuf |
| Known exploits | Searchsploit, Metasploit |
| Password cracking, offline | Hashcat, John the Ripper |
| Privilege escalation checks | LinPEAS, WinPEAS |
| Notes | Obsidian or plain Markdown, with screenshots as you go |

Do everything by hand at least once before you automate it. Read exploit code before you run it. Some of it attacks you.

## Things that keep clients happy

- Tell them immediately about critical findings, don't save them for the report
- Take the minimum data that proves the point. One masked record, not the table
- Never run denial of service or untested exploits on production without explicit agreement
- Log your own times and source addresses, so their team can tell you from a real attacker

## The report

| Section | For whom |
|---|---|
| Summary: what was tested, overall risk, top three actions | Management, one page |
| Findings: severity, evidence, steps to reproduce, impact, fix | Engineers |
| Attack story: how small issues chained together | Both |
| Scope, dates, limits | Everyone, later |

Example finding title: "Any customer can read other customers' invoices". Not: "IDOR in /api/v2/inv".

## Practice path

PortSwigger labs, then easy Hack The Box machines with write ups, then medium ones without, then a full network range. Bug bounty is good practice but an unreliable income. Read scopes slowly.

## Do this

1. Ten machines with your own notes. No copying walkthroughs
2. One full mock pentest on a lab network with a client quality report
3. Ask someone non technical to read the summary and tell you what to fix first. If they can't, rewrite it

## You're ready when

- You have a repeatable checklist and don't panic when stuck
- Your report could be sent to a client without editing
