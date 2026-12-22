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

PortSwigger labs, then easy machines with write ups, then medium ones without, then a full network range.

| Where | Cost | Good to know |
|---|---|---|
| [VulnHub](https://www.vulnhub.com/) | Free | You download the machine and run it yourself. Most need an Intel or AMD processor |
| [Hack The Box](https://www.hackthebox.com/) | Free plan, paid plan | Free gives you the current machines, which have no official write up yet. The older ones with write ups mostly need the paid plan |
| [TryHackMe](https://tryhackme.com/) | Free rooms, paid plan | The most guided of the three |

Plans change, so check before you pay. One paid month, used every day, beats a year you forget about.

**Which machine first?** Metasploitable 2 is old, free and full of holes, which makes it good for the walkthrough below. Host only network, always. On Apple silicon it runs in UTM with **Emulate**, slowly.

 Bug bounty is good practice but an unreliable income. Read scopes slowly.

## Walkthrough: enumeration on one machine

On a lab target at `192.168.56.10`, in this order:

```bash
nmap -p- --min-rate 1000 -oN all-ports.txt 192.168.56.10
nmap -sV -sC -p 22,80,445 -oN services.txt 192.168.56.10   # only the ports you found
```

Then ask the same questions of every service:

| Service | First questions |
|---|---|
| Web | What technology? Which hidden paths, subdomains, login pages? Default passwords? |
| SMB | Can I list shares without a login? Can I write anywhere? |
| SSH | Which version? Are passwords allowed? Rarely the way in, often the way back |
| Database | Why is this reachable at all? Default login? |
| Anything unknown | What does its banner say? What's the documentation called? |

Write down every username, version and odd thing. On a hard machine, the answer is usually something you saw an hour ago and ignored.

## Walkthrough: from user to root

Build this one yourself, in a throwaway container, so you see both sides:

```bash
docker run --rm -it ubuntu:24.04 bash
# inside the container, as root: make the mistake
useradd -m learner
chmod u+s /usr/bin/find
su - learner
# now you're the attacker
id
find / -perm -4000 -type f 2>/dev/null
find /etc/hostname -exec /bin/bash -p -c id \;
```

The last line shows `euid=0(root)`. The setuid bit made `find` run as root, and `find` can start other programs. [GTFOBins](https://gtfobins.github.io/) lists what each program can be abused for.

**Fix:** `chmod u-s /usr/bin/find`. **Detect:** keep a list of setuid files and alert when it changes.

The usual checklist on Linux: `sudo -l`, setuid files, writable scripts run by cron, passwords in config files and history, group membership (being in `docker` is as good as root), old kernels last. On Windows: service permissions, stored credentials, privileges from `whoami /priv`, unattended install files.

## Rating a finding

Use CVSS if the client wants it, but always add your own sentence about **this** system. Ask four questions:

1. Who can do it? Anyone on the internet, a customer, or only an admin?
2. How hard is it?
3. What do they get?
4. What's stopping them today?

Finding 3 in the [example report](../examples/02-pentest-report.md) shows a scary bug class that ends up medium, with the reason written down. That's what a client pays for.

## When you're stuck

1. Go back to your notes. What haven't you tried?
2. Scan again, all ports, UDP too
3. Try passwords you found on other logins **in scope**. Check the lockout rules first and go slowly, or you'll lock out the whole company
4. Say out loud what you **know** and what you're **assuming**
5. Take a walk. It works more than it should

## Study this

Eighty hours gets you a solid base. The mock pentest later in the plan goes on top.

| Resource | Which part | Hours |
|---|---|---|
| [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) | Read the contents page, then the parts you're using | 6 |
| [PortSwigger](https://portswigger.net/web-security/learning-paths) | Practitioner labs on access control, SQL injection and SSRF | 20 |
| [HackTricks](https://book.hacktricks.wiki/) | A reference. Look up each service you find | 4 |
| Ten easy machines | About 4 hours each, notes included | 40 |
| Your mock pentest and report |  | 10 |

## Do this

1. Read the [example report](../examples/02-pentest-report.md), then keep it open while you write yours
2. Ten machines with your own notes. No copying walkthroughs
3. One full mock pentest on a lab network with a client quality report
4. Ask someone non technical to read the summary and tell you what to fix first. If they can't, rewrite it

## You're ready when

- You have a repeatable checklist and don't panic when stuck
- Your report could be sent to a client without editing
