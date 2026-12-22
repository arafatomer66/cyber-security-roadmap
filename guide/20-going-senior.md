# 20. Going senior

> **Time:** years, not hours · **Before this:** a few years of real work · **You'll be able to:** see what changes and prepare for it early

Junior people solve the ticket. Senior people make a whole kind of ticket stop appearing.

## What changes

| Junior | Senior |
|---|---|
| Finds the bug | Removes the class of bugs |
| Follows the playbook | Writes it, and knows when to leave it |
| Says "this is insecure" | Says "here are three options, their cost, and my pick" |
| Knows the tools | Knows what to stop doing |

## Designing secure systems

For any design, work through these:

1. What data is here, and what would hurt most?
2. Where are the trust boundaries?
3. How does each person **and each service** prove who it is?
4. Where is permission checked, and what happens if that check fails?
5. If this part is compromised, what can it reach?
6. How would we know?
7. How do we recover, and have we tried it?
8. What's the cost to users? If it's painful, they'll go around it

Write decisions down in short records: context, options, decision, consequences. In two years someone will ask why, and it might be you.

## Two directions

**Specialist:** principal engineer, architect, researcher. You go deep and lead through your work.
**Leader:** manager, head of security, CISO. Your work becomes hiring, budget, priorities and communication.

Neither is a promotion over the other. Try leading a project before you decide.

## Measure what matters

Good: time to detect, time to contain, share of critical assets with MFA, time to fix exploited vulnerabilities, restore tests passed.
Bad: number of attacks blocked. It goes up when someone scans you and tells nobody anything.

## Staying well

On call, incidents and endless bad news burn people out. Rotate duties, take time off after big incidents, and don't make yourself the only person who knows something. That's a security risk as well.

## Habits for the long run

- Read one good incident report a week
- Build something every quarter, even as a manager
- Teach. It shows you what you don't really understand
- Learn the business. The best security people know how the company makes money
