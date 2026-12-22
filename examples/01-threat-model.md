# Example 1: Threat model for the refund feature

> **Quillmere Books (made up)** · 12 January 2026 · 45 minutes, with one developer, the product owner and one security person

## What are we building?

Customers can ask for a refund from their order page. Support approves it, and the payment provider sends the money back.

```mermaid
flowchart LR
    accTitle: How a refund moves between the customer, support, our API, the payment provider and the database
    C["Customer browser"] -->|"1: ask for refund"| A["Shop API"]
    S["Support portal"] -->|"2: approve"| A
    A -->|"3: refund call"| P["Payment provider"]
    P -->|"4: webhook: done"| A
    A --> D[("Orders database")]
```

**Trust boundaries:** the internet to our API, support staff to admin functions, our API to the payment provider in both directions.

**What matters most:** money, customers' addresses, and being able to prove who approved what.

## What can go wrong, and what do we do?

| # | STRIDE | Threat | Risk | Decision | Owner |
|---|---|---|---|---|---|
| 1 | Elevation | A customer calls the approve endpoint directly | High | Check the support role on the server, with a test that a customer gets refused | Rafi |
| 2 | Information | A customer changes the order ID and sees someone else's order | High | Look up orders by ID **and** owner | Rafi |
| 3 | Spoofing | Someone sends a fake "refund done" webhook | High | Verify the provider's signature, reject old timestamps | Nadia |
| 4 | Tampering | Refund amount is higher than what was paid | High | Calculate the amount on the server, never accept it from the browser | Rafi |
| 5 | Tampering | Double click sends two refunds | Medium | One idempotency key for each refund | Nadia |
| 6 | Repudiation | Support says "I never approved that" | Medium | Log who, when, order and amount, where support can't edit it | Nadia |
| 7 | Elevation | One support person refunds a friend | Medium | Second approval above 5,000 taka, weekly report | Product owner |
| 8 | Denial | Someone floods the form | Low | Existing rate limit is enough. Accepted by the product owner | Product owner |

## Did we do a good job?

- Threats 1 to 4 must be fixed before launch, each with an automated test
- **Open question:** do the older invoice endpoints have the same problem as threat 2? Nobody in the room knew. Rafi will check by 19 January

> That check was never done. See finding 1 in the [pentest report](02-pentest-report.md).

## Why it's written this way

- **One page.** People will read it and update it
- **Every threat has a decision and a name.** Without those it's just a worrying list
- **One was accepted,** by the person who owns the product. If every threat is "must fix", nobody believes you
- **The open question has a date.** It still slipped, because nobody put it in the ticket system. That's the real lesson
