# Example 3: Incident report

> **Quillmere Books (made up)** · Incident 2026-03 · Review held 12 March 2026 · Blameless. All times UTC, Dhaka is UTC+6

## In three sentences

On 3 March a phishing email led two staff members to a fake login page, and an attacker used their accounts for an hour and 44 minutes. They downloaded two files, one with supplier bank details and one with customer contact data. Access is closed, the affected people have been told, and no money was lost.

## Timeline

| Time | What happened | Source |
|---|---|---|
| 02:12 | Phishing email reaches Sadia and Karim | Mail |
| 02:20 | Sadia opens the link, then gets a phone call | Mail, interview |
| 02:26 | She types her password and app code into the fake page. Seconds later the **attacker logs in as Sadia** from 203.0.113.77 | Interview, SSO |
| 02:28 | Attacker adds their own MFA device | SSO |
| 02:31 | Mail rule created that hides anything with "invoice" | Mail |
| 02:41 | `supplier-bank-details.xlsx` downloaded | Files |
| 02:44 | `customer-export-2025.csv` downloaded | Files |
| 02:50 | Karim fills in the same fake page. **Attacker logs in as Karim** from the same address | Interview, SSO |
| 03:40 | Sadia notices missing emails and calls the help desk | Interview |
| 03:50 | Help desk ends Sadia's sessions. **Incident declared** | SSO |
| 04:05 | Search for the attacker's address finds Karim's account too | SSO |
| 04:10 | Karim's sessions ended, both passwords reset, attacker's MFA device and mail rule removed | SSO, Mail |
| 04:30 | Phishing mail pulled from all mailboxes, domain blocked | Mail |
| 05:15 | Suppliers called on known numbers and told to ignore bank change requests | Call log |

- **Time to detect:** 1 hour 24 minutes, from first attacker login to declaring
- **Time to contain:** 20 minutes after that
- **Attacker access:** 1 hour 44 minutes in total

**One mistake in our response.** At 03:50 we ended Sadia's sessions but didn't change the password or remove the attacker's MFA device until 04:10. For 20 minutes they could have logged straight back in. We checked, and they didn't. That was luck.

## What we know, and what we don't

| Known | Not known |
|---|---|
| Two accounts used, both now secured | Whether the files were passed on |
| Two files downloaded | What was read inside the mailbox. Our mail plan doesn't log that |
| No logins from that address after 04:10 | Whether the attacker used other addresses. We found no sign of it |

The customer file held 1,912 names and email addresses. No passwords or card data. Our lawyer assessed the notification duties on 3 March, and affected customers were emailed on 5 March.

## Why it was possible

- **App codes can be phished.** The fake page passed each password and code to the real login within seconds, before the code ran out
- **Adding an MFA device needed nothing extra** once logged in
- **No alert on a new country plus a new MFA device**
- **The customer export sat in a shared folder** for a year after it was needed

## What went well

Sadia reported it without being afraid to. Searching for the attacker's address, instead of only fixing the account that was reported, is what found Karim.

## Actions

| # | Action | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Passkeys for all staff, starting with finance and admins | Head of IT | 30 April | In progress |
| 2 | Ask for a passkey or a help desk check before adding an MFA device | Head of IT | 20 March | Done |
| 3 | Alert on a new MFA device within 30 minutes of a login from a new location | Head of IT | 31 March | Open |
| 4 | Delete old exports and set a 30 day limit on the shared folder | Operations | 20 March | Done |
| 5 | Change the playbook: block sign in, reset, remove unknown MFA, **then** end sessions | Head of IT | 6 March | Done |
| 6 | Confirm every bank detail change by calling a known number | Finance | 6 March | Done |

## Why it's written this way

- **The top works alone** for a director with one minute
- **It separates known from unknown.** Claiming too much is how a second, more embarrassing statement happens
- **Causes are about systems.** "Sadia should be more careful" would fix nothing, and next time she wouldn't call
- **Actions have one owner and a date**

Now compare it with your own from [Lab 8](../labs/08-incident-timeline/README.md). The lab logs stop at 03:50, and at that moment Karim's account is still open. Did you notice?
