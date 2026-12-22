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

## Do this

1. Write the three playbooks, one page each
2. Run a tabletop with two friends. One plays the attacker and drops surprises
3. Analyse a public memory image with Volatility 3 and write a timeline

## You're ready when

- You can produce a clear timeline from messy logs
- You can brief a manager in three sentences: what happened, what we're doing, what we need
