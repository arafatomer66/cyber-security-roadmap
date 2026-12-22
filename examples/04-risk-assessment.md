# Example 4: Risk assessment

> **Quillmere Books (made up)** · 20 March 2026 · Prepared for the Managing Director · Next review September 2026

## The message

Two risks need action now. **A stolen staff login still gives access to customer data and payments**, and it already happened once. **A flaw in the shop could expose every customer**, and the February test found one. Fixing both, plus a tested backup, takes about 10 weeks of work and 180,000 taka. I recommend we approve it today and finish before June.

## How we score

| Score | Likelihood in the next year | Impact |
|---|---|---|
| 1 | Would surprise us | Annoying, gone in a day |
| 2 | Possible | Costs up to 5 lakh taka, or a day offline |
| 3 | Likely | Costs up to 25 lakh, several days offline, or customer data exposed |
| 4 | Expect it | Could end the business |

Risk is likelihood times impact. **9 and up:** act now. **6 to 8:** plan it this year. **5 and under:** accept and watch. These are judgements, not measurements. They help us compare, nothing more.

## Register

| # | Risk | Today's controls | L | I | Score | Treatment | Owner | Due | After |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A phished staff login leads to customer data theft or payment fraud | App codes, call back on bank changes | 4 | 3 | **12** | Reduce: passkeys, new device alert, less shared data | Head of IT | 30 April | 4 |
| 2 | A flaw in the shop exposes customer data | Yearly pentest | 3 | 3 | **9** | Reduce: shared permission check, authorisation tests, dependency updates | Lead developer | 15 May | 3 |
| 3 | Ransomware stops the shop and office, and backups are hit too | Daily backup in the same cloud account | 2 | 4 | **8** | Reduce: separate copy that can't be changed, restore test each quarter | Head of IT | 31 May | 4 |
| 4 | A former employee uses an old account | Removed by hand, 12 days late on average | 2 | 3 | **6** | Reduce: HR tells IT the same day, monthly check | HR | 30 April | 3 |
| 5 | The delivery partner leaks customer addresses | Contract only | 2 | 3 | **6** | Reduce and transfer: send less data, breach clause at renewal | Operations | 31 August | 4 |
| 6 | The only person who knows the cloud setup leaves | None | 2 | 3 | **6** | Reduce: written setup, second person trained | Managing Director | 31 July | 2 |
| 7 | The shop is knocked offline by a flood of traffic | Content delivery network | 2 | 2 | **4** | Accept | Managing Director | Review in September | 4 |

## The plan

| Quarter | What | Cost |
|---|---|---|
| April to June | Risks 1, 2, 3 and 4 | About 6 weeks for risks 1 and 3, 4 weeks of developer time for risk 2, 180,000 taka for keys and backup storage |
| July to September | Risks 5 and 6, then review everything | 2 weeks |

**What we're not doing, and why.** No 24 hour monitoring service this year. It costs more than all of the above together, and passkeys and backups lower more risk for less.

## Decision needed

- [ ] Approve the April to June plan and budget
- [ ] Accept risk 7 as it is

Signed by: ______________ Date: ______________

## Why it's written this way

- **The ask is in the first paragraph,** with a price
- **Risks read as "this leads to that",** so a non technical person can argue with them
- **It says what we won't do.** That's what makes it a plan
- **A person accepts the risk by signing.** Security advises, the business decides
- **Residual scores aren't zero.** If yours are, nobody will trust the rest
