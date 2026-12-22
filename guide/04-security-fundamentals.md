# 04. Security fundamentals

> **Time:** 20 to 24 hours · **Before this:** Phase 1 · **You'll be able to:** threat model a system and rank its risks

This is the vocabulary and the thinking everyone in the field shares.

## The core ideas

- **CIA:** confidentiality (only the right people see it), integrity (it hasn't been tampered with), availability (it's there when needed)
- **Least privilege:** give the minimum access, for the minimum time
- **Defence in depth:** assume any one control will fail
- **Secure by default:** the lazy path should be the safe one
- **Zero trust:** being on the inside network proves nothing. Check every request

## Risk, in plain words

| Word | Meaning | Example |
|---|---|---|
| Asset | What you care about | Customer database |
| Threat | Who or what could hurt it | Criminal group after card data |
| Vulnerability | The weakness | Admin panel with no MFA |
| Risk | How likely, times how bad | High: easy to find, serious impact |
| Control | What lowers the risk | MFA, limited network access, alerts |

You can do four things with a risk: **reduce** it, **transfer** it (insurance, contracts), **avoid** it (stop doing the thing) or **accept** it. Accepting is fine when the right person does it knowingly, in writing.

## Threat modelling

Four questions, from Adam Shostack:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good job?

For question 2, use **STRIDE**:

| Letter | Threat | Typical control |
|---|---|---|
| S | Spoofing, pretending to be someone | Strong authentication |
| T | Tampering, changing data | Signatures, access control |
| R | Repudiation, "it wasn't me" | Audit logs |
| I | Information disclosure | Encryption, access control |
| D | Denial of service | Rate limits, capacity |
| E | Elevation of privilege | Authorisation checks, least privilege |

### A small example: password reset by email

| What can go wrong | Control |
|---|---|
| Reset link can be guessed | Long random token |
| Link works forever | Short expiry, single use |
| Page reveals who has an account | Same message either way |
| Attacker floods someone's inbox | Rate limit per account and address |
| Old sessions stay alive after reset | End all sessions |

Ten minutes of thinking, five real bugs avoided. That's why it's worth it.

## How attacks usually start

Stolen or reused passwords, phishing, unpatched systems facing the internet, misconfiguration, and suppliers. The clever zero day is rare. Boring basics stop most of it.

## Frameworks to recognise

- **NIST CSF 2.0:** Govern, Identify, Protect, Detect, Respond, Recover. Good for talking to management
- **MITRE ATT&CK:** a catalogue of what attackers do. Good for detection work
- **CIS Controls v8.1:** a prioritised to do list. Good for small companies
- **ISO/IEC 27001:** a certifiable management system. More in [module 18](18-grc.md)

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) | All of it | 2 |
| [NIST CSF](https://www.nist.gov/cyberframework) | The quick start guides | 3 |
| [MITRE ATT&CK](https://attack.mitre.org/) | The getting started page, then read five techniques | 4 |
| Three public incident reports, for example from [The DFIR Report](https://thedfirreport.com/) | Mark the first control that would have stopped each one | 5 |
| The exercises below |  | 7 |

## Do this

1. Threat model a food delivery app: diagram, trust boundaries, ten threats, top three fixes. One page. Then compare with the [worked example](../examples/01-threat-model.md).
2. Read one public incident report. Mark the point where one boring control would have stopped it.

## You're ready to move on when

- You use threat, vulnerability and risk correctly without thinking
- You can run STRIDE on a login page in fifteen minutes
