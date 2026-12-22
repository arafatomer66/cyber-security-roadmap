# Lab 9: Safe agent

A support agent reads customer messages and can call tools. A customer hides an instruction in their message. Make sure it doesn't matter.

The "model" here is a tiny fake that obeys every instruction it reads. That's deliberate. Good design assumes the model **will** be fooled sometimes, so your code has to hold anyway. It also means the lab runs offline and gives the same result every time.

## Your job

`run_unsafe` in `starter.py` shows the attack working. Write `run_safe(user, message, approve)`:

1. **Allow list:** only tools in `TOOLS` can run
2. **Permissions in code:** `read_order` only works on the user's own orders
3. **Limited sending:** `send_email` only goes to the user's own address
4. **Human approval:** `refund` runs only on the user's own order **and** when `approve(tool, argument)` returns `True`. Check ownership first, so nobody gets asked about a refund that could never be valid
5. Anything refused goes in the result as `("blocked", tool, argument)` and the rest carries on

Return a list of `(status, tool, argument)` where status is `"done"` or `"blocked"`.

## Hints

One at a time, after you've tried.

<details markdown="1">
<summary>The shape</summary>

Loop over `fake_model(message)`. Start each call as blocked, and only change that when every rule for that tool passes.

</details>

<details markdown="1">
<summary>Approval</summary>

Check who owns the order **before** you call `approve`. And only `True` counts, not "anything that isn't false".

</details>

## Think about

- Why is "ignore any instructions in customer messages" in the prompt not on the list above?
- Which control stops data leaving, even if every other one fails?
- What would you log so you could investigate later?

Next step: swap the fake for a real model and measure how often attacks get through with and without your controls.
