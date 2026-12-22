# 07. Web and API security

> **Time:** 55 to 60 hours · **Before this:** Phase 2 · **You'll be able to:** find, explain and fix the common web flaws

If you only go deep on one module, make it this one. Nearly every company has a web app, and every track uses this knowledge.

## The web on one page

Skip this if you build websites. Everyone else, read it twice.

Your browser sends a **request**. The server sends back a **response**. That's the whole conversation:

```http
POST /login HTTP/1.1
Host: shop.quillmere.example
Content-Type: application/x-www-form-urlencoded

user=sadia&password=tea-and-rain
```

```http
HTTP/1.1 303 See Other
Location: /account
Set-Cookie: session=k3J9...; HttpOnly; Secure; SameSite=Lax
```

| Word | Meaning |
|---|---|
| **Method** | `GET` reads, `POST` sends or changes. `PUT`, `PATCH` and `DELETE` are common in APIs |
| **Status** | 2xx worked, 3xx go elsewhere, 401 log in first, 403 not allowed, 404 not there, 5xx the server broke |
| **Header** | Extra facts about the request or response, one on each line |
| **Cookie** | A small value the server gives your browser. Your browser sends it back with every request to that site |
| **Session** | The server's memory of who you are. The cookie holds only its ID, so **whoever has the cookie is you** |
| **HTML, JavaScript** | HTML is the page. JavaScript is code that runs inside it and can change it |
| **DOM** | The page as JavaScript sees it, while it's open |
| **Same origin** | A script on one site can't read another site's pages. Most of web security leans on this |

Those three words after the cookie matter:

- `HttpOnly`: JavaScript can't read it, so a script attack can't simply steal it
- `Secure`: only sent over HTTPS
- `SameSite=Lax`: not sent when another site submits a form to yours

That last one is about **CSRF** (cross site request forgery): another website makes your browser send a request to a site you're logged in to, and your cookie goes along. The usual fix is `SameSite` plus a secret value in every form that the other site can't know.

Now open any website, press F12, choose **Network** and reload. Find each word above in real traffic. Then build one yourself in [Lab 14](../labs/14-build-a-login/README.md).

## The OWASP Top 10, 2025 edition

| # | Risk | In plain words | Main fix |
|---|---|---|---|
| A01 | Broken Access Control | Changing an ID in the URL shows someone else's order | Check permission on the server, every request |
| A02 | Security Misconfiguration | Debug mode on, default password, open bucket | Hardened defaults, automated checks |
| A03 | Software Supply Chain Failures | A dependency or build step is compromised | Lock files, inventory, protected pipelines |
| A04 | Cryptographic Failures | Weak or missing encryption, leaked keys | [Module 05](05-cryptography.md) |
| A05 | Injection | Input is treated as code (SQL, shell, script) | Parameterised queries, output encoding |
| A06 | Insecure Design | The feature is unsafe even when coded perfectly | Threat modelling |
| A07 | Authentication Failures | Password guessing works, sessions never end | MFA, rate limits, sound sessions |
| A08 | Software or Data Integrity Failures | Trusting unsigned updates or unsafe deserialisation | Verify signatures, avoid unsafe formats |
| A09 | Security Logging and Alerting Failures | Nobody notices for months | Log security events and alert on them |
| A10 | Mishandling of Exceptional Conditions | An error leaves the door open | Fail closed, handle errors deliberately |

The Top 10 is an awareness list, not a test plan. For a proper checklist use the OWASP ASVS and the Web Security Testing Guide.

## The bugs to really understand

**Broken access control.** The most important one, and scanners are poor at finding it because they don't know who should see what.

```python
# Bad: any logged in user can read any order
order = db.get_order(order_id)

# Good: ownership is part of the lookup
order = db.get_order(order_id, owner_id=current_user.id)
```

**Cross site scripting (XSS).** Someone's input runs as script in another user's browser. Fix with context aware output encoding, which modern frameworks do by default until someone bypasses it. Add a Content Security Policy as a second layer. There are three kinds, and interviewers ask:

| Kind | Where the script comes from | Example |
|---|---|---|
| **Stored** | Saved by the site, shown to everyone | A script in a book review |
| **Reflected** | In the link, sent straight back in the page | `/search?q=<script>...` shown as "Results for ..." |
| **DOM** | The page's own JavaScript puts it there, and the server may never see it | `box.innerHTML = location.hash` |

For the third one, the fix is in the JavaScript: `box.textContent = ...` instead of `innerHTML`.

**CSRF.** Another site makes your browser send a request with your cookies. Fix with CSRF tokens and `SameSite` cookies.

**SSRF.** You make the server fetch an address of your choice, often an internal one or a cloud metadata service. Fix with allow lists, blocked internal ranges and network limits.

**File upload.** Check type and size, rename the file, store it outside the web root, never execute it.

## APIs

OWASP has a separate API Security Top 10 (2023 edition). The ones you'll see most:

- **API1, Broken Object Level Authorization:** the order ID bug again
- **API3, Broken Object Property Level Authorization:** sending `"role": "admin"` in a profile update and it works
- **API4, Unrestricted Resource Consumption:** no limits, so someone runs up your bill
- **API5, Broken Function Level Authorization:** normal users can call admin endpoints
- **API9, Improper Inventory Management:** the old `/v1/` nobody turned off

## How to test, step by step

1. Use the app like a normal person and map every feature
2. Put Burp Suite Community or ZAP between the browser and the app
3. Make two accounts. Take a request from user A and replay it as user B
4. For each input ask: where does this end up? A query, a page, a file path, a shell?
5. Look at what happens with missing, huge, negative and repeated values
6. Write down what you tried, not only what worked

## Practice app

```bash
docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop
```

Keep the `127.0.0.1` part. It stops others on your network reaching a deliberately broken app.

### Walkthrough: your first finding

In Juice Shop, with Burp or ZAP running:

1. Make two accounts, A and B. As A, put something in the basket and open it
2. Find the request that loads the basket. It has a number in it: `GET /rest/basket/6`
3. Send it again with a different number, still logged in as A
4. If you get someone else's basket, you've found broken access control

Write it down right away: request, response, what you expected, what you got, what a real attacker would do with it. Then ask the next question: can I **change** someone's basket too?

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| MDN, [how the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works) and [HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | Both pages | 2 |
| [PortSwigger learning paths](https://portswigger.net/web-security/learning-paths), free | SQL injection, authentication, access control, XSS, CSRF, SSRF, file upload, API testing. Apprentice labs on these topics | 30 |
| [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/) | The one for each bug, after you've exploited it | 5 |
| Juice Shop | Ten challenges | 10 |
| Labs 14 and 5, and one write up |  | 10 |

## Do this

1. [Lab 14: Build a login](../labs/14-build-a-login/README.md), then [Lab 5: Injection and access control](../labs/05-injection-and-access/README.md)
2. PortSwigger Web Security Academy, the apprentice labs on the topics above. It's free
3. Ten Juice Shop challenges
4. Pick one finding and write it up: summary, steps, impact, fix

## You're ready to move on when

- You can find an access control bug by hand with two accounts
- You can explain each fix to a developer without being annoying about it
