# 18. Governance, risk and compliance

> **Track:** GRC · **Time:** 40 hours · **Before this:** module 04 · **You'll be able to:** run a risk assessment and prepare a small company for an audit

GRC answers: what are we protecting, how much risk is acceptable, and can we prove we do what we say? Done well it gets security funded. Done badly it's a folder of documents nobody reads.

## The three words

- **Governance:** who decides, and what the rules are
- **Risk:** what could go wrong and what we're doing about it
- **Compliance:** proof we meet laws, standards and contracts

Compliant and secure are not the same thing. Aim for security and let the evidence fall out of it.

## Which standard, and when

| Name | What it is | Who asks |
|---|---|---|
| ISO/IEC 27001 | Certifiable security management system | International customers |
| SOC 2 | Auditor's report on your controls. Type 1 is a point in time, Type 2 covers a period | US business customers |
| PCI DSS | Rules for payment card data | Anyone handling cards |
| GDPR and local privacy laws | Law on personal data | Regulators |
| HIPAA | US health data law | US healthcare |
| NIST CSF 2.0 | Voluntary framework | Management, for structure |

## A risk register row that works

| Field | Example |
|---|---|
| Risk | A former employee uses an old account to take customer data |
| Cause | Accounts are removed by hand, on average 12 days late |
| Likelihood and impact | Medium, high |
| Today's controls | MFA, a quarterly review |
| Treatment | Connect HR to single sign on, remove access the same day |
| Owner and date | Head of IT, 31 March |
| Risk afterwards | Low |

Write risks as "cause leads to event leads to impact". "Hackers" isn't a risk, and neither is "no MFA".

## Policies people follow

Short, plain, with an owner and a review date. Policy says what and why, standards say how much, procedures say how. If everyone breaks a policy, the policy is wrong or the tooling is.

## Vendor reviews

Ask what data they'll hold, how access is controlled, what happens in a breach, and how you get your data back. Read the SOC 2 report itself, especially the exceptions and the parts it says are **your** job. Match the effort to the risk: the lunch supplier doesn't need 300 questions.

## Talking to management

Skip "critical CVE". Try: "There's a realistic chance our order system is down for three days. Fixing it costs two weeks of one engineer. I recommend we do it this quarter." Then stop talking.

## Do this

1. Invent a 30 person online shop. Write its asset list, ten risks, and a one page plan for the year
2. Compare it to CIS Controls v8.1, Implementation Group 1, and list the gaps
3. Write a one page acceptable use policy a normal person would read

## You're ready when

- You can turn a technical finding into a business risk in two sentences
- You can explain ISO 27001 versus SOC 2 without notes
