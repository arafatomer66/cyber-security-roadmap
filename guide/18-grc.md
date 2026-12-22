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

## Walkthrough: from finding to decision

Start with a technical finding: "SMB signing not required on file server." Now translate, one step at a time.

1. **So what?** Someone already on the office network could pretend to be another user to the file server
2. **And then?** They could read or change shared files, including payroll
3. **How likely?** They need to be inside first. We had a phishing incident in March, so that's possible
4. **What does it cost to fix?** Half a day, and one old scanner may stop working
5. **What do I recommend?** Fix it this month, replace the scanner

The version for the manager: "If someone gets onto our office network, they could read payroll files. It takes half a day to close and may break the old scanner. I'd do it this month."

A complete register is in the [worked risk assessment](../examples/04-risk-assessment.md).

## How ISO 27001 works

It's a management system, which means a loop: decide the scope, assess the risks, choose controls, run them, check, improve. The main standard has the requirements. Annex A lists 93 controls (2022 edition) in four groups: organisational, people, physical and technological.

The documents an auditor asks for first:

- Scope: which part of the company, which systems
- Risk assessment and treatment plan
- **Statement of Applicability:** each Annex A control, whether you use it and why
- Policies, with approval
- Internal audit and management review records

Certification has two stages, documents first and then practice, followed by yearly checks and a new full audit every three years.

## Evidence is the job

"We review access every quarter" is a claim. Evidence is the dated export, the reviewer's name, what they changed, and the ticket.

| Control | Weak evidence | Good evidence |
|---|---|---|
| Access review | "We do that" | Export with date, reviewer, three removals, tickets |
| Backups | A screenshot saying "enabled" | A restore test report with how long it took |
| Leavers | The policy | Five random leavers with HR date and account closed date |
| Training | Slides | Attendance list and what changed afterwards |

Collect it as you go. Building a year of evidence in the week before an audit is miserable, and making it up is fraud.

## When you find something bad in an audit

Say it plainly, early and to the right person. Write what the rule is, what you found, why it matters and what you suggest. An auditor who finds a gap **you already logged, with an owner and a date** usually sees a system that works.

## A year for a small company

| Quarter | Focus |
|---|---|
| 1 | Asset list, top ten risks, MFA, tested backup |
| 2 | Joiner and leaver process, vendor list, incident plan and one tabletop |
| 3 | Policies people can read, training that isn't a slideshow, patch routine |
| 4 | Internal audit, fix the gaps, management review, plan next year |

Get the basics running before you chase a certificate. A certificate on top of a working system is easy. The other way round is theatre.

## Privacy, the short version

Know what personal data you hold, why, where, who gets it and when you delete it. The best control is not having it: the old customer export in the [incident example](../examples/03-incident-report.md) hurt because nobody had deleted it. Laws differ by country and change, so get proper legal advice for real decisions.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [NIST SP 800-30](https://csrc.nist.gov/pubs/sp/800/30/r1/final) | How to do a risk assessment. Chapters 2 and 3 | 6 |
| [CIS Controls](https://www.cisecurity.org/controls/implementation-groups) | Implementation Group 1, every safeguard | 6 |
| UK NCSC, [small business guide](https://www.ncsc.gov.uk/collection/small-business-guide) | All of it. Notice how plainly it's written | 2 |
| [NIST Privacy Framework](https://www.nist.gov/privacy-framework) | The overview, then your own country's privacy law | 4 |
| Two public SOC 2 or ISO pages from companies you use | What do they claim, and what don't they say? | 2 |
| The exercises below |  | 20 |

## Do this

1. Invent a small company that isn't an online shop. Write its asset list, ten risks, and a one page plan for the year. Then compare with the [example](../examples/04-risk-assessment.md)
2. Compare it to CIS Controls v8.1, Implementation Group 1, and list the gaps
3. Write a one page acceptable use policy a normal person would read

## You're ready when

- You can turn a technical finding into a business risk in two sentences
- You can explain ISO 27001 versus SOC 2 without notes
