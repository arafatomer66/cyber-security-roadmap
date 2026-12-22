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

## Red team and AppSec

11. **How do you test for broken access control?** Two accounts, replay requests, change IDs, try functions as well as objects
12. **Explain SQL injection and the fix.** Input becomes code, parameterised queries. Escaping by hand isn't the answer
13. **Stored, reflected and DOM XSS?** Where the payload lives and how it reaches the browser
14. **You find a critical issue on day one of a test. What do you do?** Tell the contact now, with evidence, don't dig further than needed
15. **A developer says your finding isn't a real risk.** Listen, show impact, be ready to be wrong, let the risk owner decide

## Cloud and AI

16. **A cloud access key is on GitHub. First five moves?** Disable, review its activity, look for things it created, replace it, find out how it leaked. Deleting the commit isn't enough
17. **How does SSRF become a cloud breach?** Metadata service, role credentials, too many permissions, and the control at each step
18. **How would you secure an AI agent that reads email?** Untrusted content, permissions in code, human approval, limits on sending data out

## GRC

19. **ISO 27001 versus SOC 2?** Certified management system versus auditor's report, and who asks for each
20. **The business wants to launch with a known risk.** State the impact, offer options, get a named owner to accept it in writing with a date

## The personal ones

21. **Why security?** A real story, short
22. **Tell me about something you broke.** What happened, what you did, what you changed
23. **How do you keep up?** Two sources you truly read and one thing you learned lately

## A practice routine

Pick three at random. Two minutes each, recorded on your phone. Listen back once. Painful, and it works.
