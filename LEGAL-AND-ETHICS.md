# Legal and ethics

The same command can be a normal day at work or a crime. The difference is permission.

## The one rule

**Only test systems you own, or have written permission to test.** "I was just checking" and "I didn't break anything" don't help. In many countries unauthorised access is an offence even when nothing is damaged. Laws differ and change, so look up the current computer misuse law where you live **and** where the target is.

This page is orientation, not legal advice.

## What permission looks like

Before any real test you need, in writing:

- **Who** is authorising it, and that they have the authority to
- **What** is in scope: exact domains, IP ranges, accounts, apps
- **What's out of scope**: often denial of service, social engineering and third party services
- **When**: start and end dates, allowed hours
- **Who to call** if something breaks
- **How data is handled**: what you may keep, and when you delete it

Cloud and hosting providers have their own testing policies too. Check them even when the customer says yes.

## Where you can practise freely

- Your own virtual machines on an isolated network
- Deliberately vulnerable apps such as OWASP Juice Shop, on your own laptop
- Training platforms, inside their rules
- Bug bounty programmes, strictly inside the published scope

## If you find a hole by accident

1. Stop. Don't dig to see how deep it goes.
2. Don't download, change or share data. Note only what you need to describe it.
3. Look for a `/.well-known/security.txt` file or a disclosure policy.
4. Report it privately with clear steps. Give them reasonable time.
5. Never ask for money as a condition of telling them. That can look like extortion.

## Personal rules worth having

- Don't use company access to look at things out of curiosity
- Don't test your employer, school or bank without written permission
- Handle other people's data the way you'd want yours handled
- When you're unsure whether something is allowed, it isn't, until someone with authority says so in writing
