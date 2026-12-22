# Lab 14: Build a login

You can't break web apps well until you've built one. This is a tiny notes site: log in, write a note, log out. **Do it before [Lab 5](../05-injection-and-access/README.md),** even though the number is higher.

## See it first

Read `starter.py` from the bottom up. `app` gets a request and returns a response. The HTML, the routes and the password check are done.

When your part works, run `python3 starter.py` and open `http://127.0.0.1:8014`. Log in as `sadia` with `tea-and-rain`. Open your browser's developer tools (F12), then the **Network** tab, and watch every request.

## Your job

Fill in five small functions in `starter.py`:

1. `new_session(user)`: make a long random ID, store `{"user": ..., "csrf": ...}` in `SESSIONS` under it (with a random `csrf` value too), return the ID
2. `session_cookie(session_id)`: the `Set-Cookie` text for a cookie called `session`, with `HttpOnly`, `SameSite=Lax` and `Path=/`
3. `current_session(cookie_header)`: find the session for the cookie the browser sent, or `None`. It must never crash, whatever the browser sends
4. `show_note(text)`: make the note safe to put inside HTML
5. `csrf_ok(session, form)`: is the form's `csrf` value exactly this session's? The form can hold anything, or nothing. `compare_digest` wants bytes, so use `.encode()` on both

## Hints

<details markdown="1">
<summary>Where do random values come from?</summary>

`secrets.token_urlsafe(32)`. Never `random`, because its numbers can be predicted.

</details>

<details markdown="1">
<summary>Reading a cookie header</summary>

It looks like `theme=dark; session=abc123`. Split on `;`, strip the spaces, then split each piece once on `=`. `"a=b".partition("=")` gives three parts and never fails.

</details>

<details markdown="1">
<summary>Making text safe</summary>

`html.escape(text)` turns `<` into `&lt;`, so the browser shows it instead of running it.

</details>

## Break it on purpose

Once the tests pass, undo your work one piece at a time and watch what happens:

1. Remove the escaping, then save `<img src=x onerror=alert(document.cookie)>` as a note. That's **stored XSS**. The box opens but it's empty. Why? (Look at your cookie flags.)
2. Make `csrf_ok` always return `True`. Which other defence still helps, and when wouldn't it?
3. Use `1`, `2`, `3` as session IDs. Open a private window and become someone else

## Think about

- The cookie has no `Secure` flag, because this runs without HTTPS on your own machine. On a real site it needs one. What does it stop?
- Logging out deletes the session on the **server**. What if it only deleted the cookie?
- A login token such as a JWT can't be deleted like that. What would you do instead?
