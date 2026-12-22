# 06. Identity and access

> **Time:** 20 to 24 hours · **Before this:** module 05 · **You'll be able to:** explain login, tokens and permissions, and see where they break

Attackers often don't break in. They log in. In cloud companies identity does the job the firewall used to do.

## Two questions, never mix them up

- **Authentication:** who are you?
- **Authorisation:** are you allowed to do this?

Many serious web bugs are apps that check the first and forget the second.

## Authentication, weakest to strongest

1. Password alone
2. Password plus SMS code. Better, but SIM swaps and phishing beat it
3. Password plus authenticator app code. Still phishable
4. App push with number matching
5. **Passkeys and hardware keys (FIDO2).** Bound to the real site, so a fake site gets nothing useful

Any MFA beats none. For admins, aim for number 5.

## Protocols you'll meet

| Protocol | What for | Remember |
|---|---|---|
| Kerberos | Windows domains | Tickets instead of sending passwords around |
| SAML | Company single sign on, older apps | XML assertions |
| OAuth 2.0 | Letting an app act for you | It's authorisation, not login |
| OpenID Connect | Login on top of OAuth | Adds the ID token |
| SCIM | Creating and removing accounts automatically | Solves leavers keeping access |

## Tokens

A JWT is **signed, not encrypted**. Anyone holding one can read it. Before trusting one, check: the algorithm is the one you expect, the signature, the issuer, the audience, and the expiry. Skip any of those and you have a bug. [Lab 4](../labs/04-token-checker/README.md) makes you do each check.

## Authorisation models

- **RBAC:** by role. Simple, until there are more roles than people
- **ABAC:** by attributes such as department, time or device
- **ReBAC:** by relationship, like "editors of this document"

## Where it goes wrong in real companies

- People leave and their accounts stay
- People change jobs and keep every old permission
- Service accounts with admin rights and passwords nobody has changed in years
- Shared admin logins, so nobody knows who did it
- Help desks that reset MFA for anyone who sounds stressed enough

The fix is mostly process: a joiner, mover, leaver flow, regular access reviews, and just in time admin rights.

## Do this

1. [Lab 4: Token checker](../labs/04-token-checker/README.md)
2. Run Keycloak in Docker, create a user, log in to a test app with OpenID Connect and look at each redirect
3. List every account you own that can reset another account. Secure those first

For a full deep dive, see [How to become an IAM Architect](https://github.com/arafatomer66/iam-architect-roadmap).

## You're ready to move on when

- You can draw the OAuth authorisation code flow with PKCE
- You can explain why a passkey resists phishing and a six digit code doesn't
