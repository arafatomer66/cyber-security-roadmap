# 14. Active Directory

> **Track:** red and blue · **Time:** 40 hours · **Before this:** modules 01, 06 and 10 · **You'll be able to:** explain the common AD attack paths and shut them down

AD decides who can do what in most medium and large companies. Whoever controls it controls the company, so both sides care.

## The parts

Domain, domain controllers, users, groups, computers, organisational units, group policy, trusts, and Kerberos. Many companies sync it to Microsoft Entra ID, so one side falling can take the other with it.

## Kerberos in four lines

1. You log in and get a ticket granting ticket
2. You show it and ask for a ticket to a service
3. The service ticket is encrypted with the service account's key
4. You hand that ticket to the service

Most of the attacks below abuse one of those lines.

## Attack, defence, detection

| Attack | Why it works | Defence | Look for |
|---|---|---|---|
| Password spraying | Someone always uses Season+Year | MFA, banned password lists | One source failing on many accounts |
| Kerberoasting | Any user can request service tickets and crack them offline | Long random passwords or managed service accounts, no RC4 | Many event 4769s from one user |
| AS-REP roasting | Preauthentication turned off on an account | Turn it on | Accounts with that flag |
| Pass the hash | NTLM accepts the hash itself | Unique local admin passwords (Windows LAPS), Credential Guard | Odd NTLM logons between workstations |
| Certificate service abuse | Loose certificate templates | Audit the templates | Unusual certificate requests |
| DCSync | Too many accounts hold replication rights | Remove those rights | Replication requests from something that isn't a DC |

## Paths, not lists

One misconfiguration rarely wins. A chain does: a help desk user can reset a password, that account is admin on a server, and a domain admin is logged in there. BloodHound draws these chains, and defenders should run it before attackers do.

## The big fix: tiering

Domain admins only log in to domain controllers. Server admins only to servers. Nobody privileged ever logs in to a normal workstation. It's inconvenient and it kills most attack paths.

## Do this

1. Build a lab: one Windows Server as DC, one client, isolated network. Evaluation licences are free
2. Create a weak service account, Kerberoast it in the lab, detect it with event 4769, then fix it
3. Run BloodHound or PingCastle on the lab, fix the worst path, run it again

## You're ready when

- You can explain Kerberoasting from attack to detection to fix in three minutes
