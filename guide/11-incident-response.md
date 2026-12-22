# 11. Incident response and forensics

> **Track:** blue · **Time:** 40 hours · **Before this:** module 10 · **You'll be able to:** run a small incident and keep the evidence usable

## The flow

**Prepare → Detect and analyse → Contain → Remove → Recover → Learn.** It loops. You'll find something new while containing and go back a step.

NIST's current guide, SP 800-61 Revision 3 (April 2025), maps this work onto the CSF 2.0 functions and treats response as part of everyday risk management. The older four phase diagram from Revision 2 is still what many teams and interviewers use.

## The first hour

1. **Start a log.** Time in UTC, who, what. Every action from here on
2. **Name one incident lead.** Not a committee
3. **Scope it.** Which accounts, machines and data? What do we know, and what are we guessing?
4. **Move to a safe channel** if email or chat might be compromised
5. **Contain, but think first.** Isolate from the network rather than powering off, because memory holds evidence
6. **Call the people you're obliged to call.** Legal decides about notifications. Some deadlines are as short as 72 hours or less

Common mistake: cleaning one machine quickly while the attacker still holds five accounts. Scope first, then remove everything together.

## Forensics basics

Collect the things that vanish first: memory, then network state and processes, then disk, then remote logs and backups. Hash evidence when you collect it, work on copies, and record who had it and when. That's the chain of custody.

| Question | Where to look on Windows |
|---|---|
| What ran? | Prefetch, Amcache, event 4688, Sysmon 1 |
| Who logged in? | Events 4624 and 4625, with logon type |
| What survives a reboot? | Run keys, services, scheduled tasks |
| What was opened? | LNK files, jump lists, browser history |

Tools: Volatility 3 for memory, Autopsy for disks, Eric Zimmerman's tools for Windows artefacts, Velociraptor for many machines at once.

## Three playbooks worth writing

- **Phishing:** who got it, who clicked, who typed a password, pull the mail, reset, check mailbox forwarding rules
- **Ransomware:** isolate, protect the backups, find the way in, don't restore into a compromised network
- **Stolen cloud key:** disable the key, review everything it did, look for new users and keys it created, replace it

## After it's over

Blameless review within two weeks. What happened, why did it make sense at the time, what do we change, who owns it and by when. "Be more careful" isn't an action.

## Worked example: a phished account

You'll meet this one more than any other. The order matters, because attackers leave themselves ways back in.

1. **Block sign in** for the account. If you can't, reset the password right away
2. **Reset the password**
3. **Remove MFA methods** the user doesn't recognise
4. **End all sessions,** so anything the attacker already has open stops working
5. **Check mailbox rules, forwarding, delegates and apps** the user gave consent to. Hiding replies is a classic trick, and a malicious app can survive a password reset
6. **Search for the attacker's address and device across every account**
7. **Let the user back in,** then look at what was read, sent and downloaded

Why not end sessions first? Because someone who still has the password **and** their own MFA device just logs in again a minute later.

Step 6 is the one people skip. In the [worked incident report](../examples/03-incident-report.md) it's the step that found the second victim.

## Collecting from a live Linux machine

Save the output somewhere other than the machine you're investigating. Memory disappears first, so **if you need it, capture it before anything else**, with a tool such as [AVML](https://github.com/microsoft/avml). Every command you run changes it a little.

Then run these as root. Without `sudo` they leave things out and don't tell you:

```bash
date -u                                   # what this machine thinks the time is
sudo ps auxww                             # processes with full command lines
sudo ss -tunap                            # connections and who owns them
who -a                                    # who's logged in
sudo ls -la /tmp /var/tmp /dev/shm        # favourite hiding places
sudo ls -laR /etc/crontab /etc/cron.* /var/spool/cron      # scheduled jobs
systemctl list-timers --all               # the newer kind of scheduled job
sudo find /etc /usr/local /home /root -ctime -3 -type f 2>find-errors.txt   # changed in the last 3 days
sudo find /home /root -name authorized_keys -exec ls -la {} \;  # added SSH keys
```

Read `find-errors.txt` too, because a folder you couldn't read is a gap in your report. We use `-ctime` because attackers can set the normal change date (`-mtime`) to anything with one command.

A process whose program was deleted after it started is worth a hard look:

```bash
sudo ls -l /proc/[0-9]*/exe 2>/dev/null | grep '(deleted)'
```

It also shows up after normal updates, so check before you shout. And remember that a clever attacker can change the tools on the machine, so compare with logs kept elsewhere.

## Deciding how serious it is

| Level | Looks like | Who gets woken up |
|---|---|---|
| 1 | Data is leaving, or the business has stopped | Everyone, including legal and leadership |
| 2 | An attacker is inside but limited | Incident lead and system owners |
| 3 | One account or machine, already contained | The team, in working hours |
| 4 | An attempt that failed | Nobody. Write it down |

Agree the levels before you need them. At three in the morning nobody wants a debate.

## Writing updates while it's happening

Every update has the same four lines, at a time you promised:

> **What we know:** two staff accounts were used by someone else this morning.
>
> **What we're doing:** both are locked, and we're checking what was opened.
>
> **What we need from you:** call before paying any changed bank details.
>
> **Next update:** 14:00.

No guesses about who did it. That's almost never useful in the first day.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [The DFIR Report](https://thedfirreport.com/) | Three full reports. Draw the timeline of each before you read theirs | 6 |
| [Volatility 3 docs](https://volatility3.readthedocs.io/en/stable/) | The tutorial for your system, then one public memory image | 8 |
| [Eric Zimmerman's tools](https://ericzimmerman.github.io/) | Read what each one collects, then run two on your own Windows machine | 4 |
| [Malware Traffic Analysis](https://www.malware-traffic-analysis.net/) | Two of the traffic exercises, in a VM. Some files there are real malware, so keep to the captures | 8 |
| Labs 7, 8 and 13, the playbooks and the tabletop |  | 14 |

## Do this

1. [Lab 13: Triage queue](../labs/13-triage-queue/README.md) if you skipped it, then [Lab 7: Phishing triage](../labs/07-phishing-triage/README.md) and [Lab 8: Incident timeline](../labs/08-incident-timeline/README.md)
2. Write the three playbooks, one page each
3. Run a tabletop with two friends. One plays the attacker and drops surprises
4. Analyse a public memory image with Volatility 3 and write a timeline

## You're ready when

- You can produce a clear timeline from messy logs
- You can brief a manager in three sentences: what happened, what we're doing, what we need
