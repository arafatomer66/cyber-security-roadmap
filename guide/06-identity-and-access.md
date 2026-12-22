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
3. Password plus authenticator app code
4. App push with number matching. Stops people approving by accident
5. **Passkeys and hardware keys (FIDO2).** Bound to the real site, so a fake site gets nothing useful

**Numbers 1 to 4 can all be phished.** A fake site can pass your password, your code and even the matching number to the real one while you watch. Only number 5 stops that, because the key checks the address itself. Any MFA still beats none. For admins, aim for number 5.

## Protocols you'll meet

| Protocol | What for | Remember |
|---|---|---|
| Kerberos | Windows domains | Tickets instead of sending passwords around |
| SAML | Company single sign on, older apps | XML assertions |
| OAuth 2.0 | Letting an app act for you | It's authorisation, not login |
| OpenID Connect | Login on top of OAuth | Adds the ID token |
| SCIM | Creating and removing accounts automatically | Solves leavers keeping access |

## The login flow, step by step

This is the OAuth authorisation code flow with PKCE, which is what "Log in with Google" style buttons use. Learn to draw it.

```mermaid
sequenceDiagram
    accTitle: The OAuth login flow with PKCE, between you, the app and the login server
    participant U as You
    participant A as App
    participant L as Login server
    Note over A: Makes a random secret (the verifier)<br/>and its hash (the challenge)
    U->>A: Click "Log in"
    A->>L: Send you there with the challenge and a random state
    U->>L: Password and MFA, only ever typed here
    L->>A: Send you back with a short lived code and the state
    Note over A: Is this the state I sent?
    A->>L: Code plus the original verifier
    Note over L: Does the hash of the verifier<br/>match the challenge?
    L->>A: Access token, and an ID token if it's OpenID Connect
```

Each odd looking piece stops one attack:

| Piece | Stops |
|---|---|
| Password typed only at the login server | The app never sees it, so it can't leak it |
| Exact list of allowed redirect addresses | The code being sent to an attacker's site |
| `state` | Someone tricking you into finishing **their** login |
| **PKCE** (verifier and challenge) | A stolen code being useful. Without the verifier it's worthless |
| Short lived code swapped for a token | Tokens sitting in browser history and logs |

Say it out loud once: "The app proves it's the same one that started the login." That's PKCE.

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

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [OAuth 2.0 Simplified](https://www.oauth.com/), free online | The background, authorisation code and PKCE chapters | 6 |
| PortSwigger, [authentication and OAuth labs](https://portswigger.net/web-security/learning-paths) | Apprentice level | 5 |
| [IAM Architect roadmap](https://github.com/arafatomer66/iam-architect-roadmap) | Stage 2, the pages on MFA and passkeys | 3 |
| Lab 4 and the exercises below |  | 8 |

### Watch a real login

Keycloak is a free login server. This runs a practice copy on your own computer:

```bash
docker run --rm -p 127.0.0.1:8080:8080 \
  -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin \
  quay.io/keycloak/keycloak:latest start-dev
```

1. Open `http://localhost:8080` and log in as `admin` with `admin`
2. Create a **realm** called `myrealm`. A realm is a separate set of users and apps
3. In it, create a **user** called `myuser`. On the Credentials tab set a password and turn **Temporary** off
4. Create a **client** called `myclient`. A client is an app that uses this login. Keep **Standard flow** on, set the valid redirect URI to `https://www.keycloak.org/app/*` and the web origin to `https://www.keycloak.org`
5. Press F12, open **Network**, tick **Preserve log**, then go to [Keycloak's test app](https://www.keycloak.org/app/), press Save, and sign in as `myuser`

Now find these in the traffic: the redirect with `code_challenge` and `state`, the return with `code`, and the request that swaps the code for a token. Match each one to the diagram above. Press Ctrl+C in the terminal when you're done, and everything is deleted.

If your browser blocks the test page from reaching your computer, allow it when asked, or follow [Keycloak's own guide](https://www.keycloak.org/getting-started/getting-started-docker).

## Do this

1. [Lab 4: Token checker](../labs/04-token-checker/README.md)
2. Do the Keycloak walkthrough above and save the three requests in your notes, with the secrets removed
3. List every account you own that can reset another account. Secure those first

For a full deep dive, see [How to become an IAM Architect](https://github.com/arafatomer66/iam-architect-roadmap).

## You're ready to move on when

- You can draw the OAuth authorisation code flow with PKCE
- You can explain why a passkey resists phishing and a six digit code doesn't
