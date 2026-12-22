# Interview questions

Answer out loud before you read the hint. The hint is what a good answer touches, not a script.

## Foundations

1. **What happens when you type a web address and press enter?** DNS, TCP, TLS, HTTP, and where each could be attacked
2. **TCP versus UDP?** Connection and ordering versus speed, one example each
3. **A server is slow and you suspect a compromise. What do you look at?** Processes, connections, recent logins, scheduled jobs, what changed, and preserving evidence
4. **Hashing versus encryption?** One way versus reversible, plus why passwords need a slow hash with a salt
5. **Threat, vulnerability and risk?** Use one example across all three
6. **Authentication versus authorisation?** Give a bug that comes from confusing them

## Blue team

7. **An alert says a user logged in from two countries in an hour. Go.** VPN? Check device, MFA, session activity, talk to the user, contain if needed
8. **Someone clicked a phishing link. First steps?** Did they enter anything? If so: block sign in, reset, remove unknown MFA devices, end sessions, check mailbox rules. Who else got it? Pull the mail
9. **A rule fires 200 times a day and it's always wrong. What do you do?** Find the pattern, tune narrowly, test you still catch the bad case, document it
10. **Isolate a machine or switch it off?** Isolate usually, memory is evidence. Mention when you'd still switch off, such as active encryption with no other way to stop it

11. **Someone denied seven MFA prompts, then accepted one. What do you do?** The password is already known to the attacker. Block sign in, reset, remove unknown MFA devices, end sessions, look at what the session did, then ask how the password leaked
12. **You see a laptop trying port 445 on 25 machines. What next?** Which process, who's logged in, is it an approved scanner, isolate, then look at what happened in the hour before
13. **Which three logs do you want first in a new company?** Identity, endpoint process starts, then DNS or proxy. Say what each lets you answer
14. **How do you hand over at the end of a shift?** What's open, what you've ruled out, what to watch for, and when it was last checked

## Red team and AppSec

15. **How do you test for broken access control?** Two accounts, replay requests, change IDs, try functions as well as objects
16. **Explain SQL injection and the fix.** Input becomes code, parameterised queries. Escaping by hand isn't the answer
17. **Stored, reflected and DOM XSS?** Where the payload lives and how it reaches the browser
18. **You find a critical issue on day one of a test. What do you do?** Tell the contact now, with evidence, don't dig further than needed
19. **A developer says your finding isn't a real risk.** Listen, show impact, be ready to be wrong, let the risk owner decide

## Cloud and AI

20. **A cloud access key is on GitHub. First five moves?** Disable, review its activity, look for things it created, replace it, find out how it leaked. Deleting the commit isn't enough
21. **How does SSRF become a cloud breach?** Metadata service, role credentials, too many permissions, and the control at each step
22. **How would you secure an AI agent that reads email?** Untrusted content, permissions in code, human approval, limits on sending data out

## GRC

23. **ISO 27001 versus SOC 2?** Certified management system versus auditor's report, and who asks for each
24. **The business wants to launch with a known risk.** State the impact, offer options, get a named owner to accept it in writing with a date

## The personal ones

25. **Why security?** A real story, short
26. **Tell me about something you broke.** What happened, what you did, what you changed
27. **How do you keep up?** Two sources you truly read and one thing you learned lately

## Practical tasks

Many companies give you one. Set a timer, and write as if someone else has to use it.

| Track | Task | Time |
|---|---|---|
| Blue | Take three alerts from [Lab 13](labs/13-triage-queue/README.md) you haven't looked at for a month. Write a ticket for each | 45 min |
| Red | One easy machine you've never seen. Hand in one finding, written for a client | 3 hours |
| AppSec | Review 200 lines of an open source pull request. Three comments, most important first | 45 min |
| Cloud | You're given an IAM policy with 60 lines. Say what it really allows and write a smaller one | 30 min |
| GRC | A supplier sends their SOC 2 summary. Write five questions and a recommendation | 45 min |
| AI | An agent can read email, search files and send messages. Draw it, list the top three risks and the control for each | 45 min |

You're scored on clear writing and good priorities at least as much as on being right. If you run out of time, write down what you'd do next.

## A practice routine

Pick three at random. Two minutes each, recorded on your phone. Listen back once. Painful, and it works.
