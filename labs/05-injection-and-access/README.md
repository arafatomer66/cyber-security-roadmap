# Lab 5: Injection and access control

A tiny shop with two real bugs. Break it first, then fix it. It runs on an in memory database, so there's nothing to damage.

## Your job

**Part 1, break it.** In `starter.py`, set:

- `LOGIN_BYPASS`: a username that logs you in as `admin` through `login_bad` without knowing the password
- `OTHERS_ORDER`: an order ID that lets Sadia (user 2) read an order that isn't hers through `get_order_bad`

**Part 2, fix it.** Write `login` and `get_order` so the attacks fail and normal use still works.

(The shop stores plain passwords to keep the lab short. You did Lab 3, so you know what's wrong with that.)

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>Breaking the login</summary>

What does the query look like if the name contains a `'`? In SQL, `--` turns the rest of the line into a comment.

</details>

<details markdown="1">
<summary>Fixing both</summary>

Use `?` in the query and pass the values separately, like `get_order_bad` does. That alone doesn't fix the order. What else has to be true about the row?

</details>

## Think about

- Why is removing the quote character a bad fix? Try it, and see what happens to the customer called o'brien
- `get_order` returns `None` both when an order doesn't exist and when it isn't yours. Why is that better than "forbidden"?
- Which of these two bugs would a scanner find? Which one needs you?
