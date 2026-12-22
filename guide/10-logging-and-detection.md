# 10. Logging and detection

> **Time:** 40 to 45 hours · **Before this:** module 09 · **You'll be able to:** write a detection, tune it and triage what it finds

Prevention fails sometimes. Detection decides whether that's a bad afternoon or a bad year.

## What to collect first

1. Identity logs: logins, MFA changes, new admins
2. Endpoint: process starts with command lines, from EDR or Sysmon
3. Cloud audit logs
4. DNS and web proxy
5. Firewalls and internet facing apps

Sync all clocks and store in UTC. Without that, building a timeline is misery.

## MITRE ATT&CK

Tactics are the attacker's goals, techniques are how they get there. The enterprise tactics, in order:

Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact.

Older material lists a single "Defense Evasion" tactic where you now see Stealth and Defense Impairment. You'll meet both versions, so know both.

Don't try to cover every technique. Pick the ones that groups attacking companies like yours really use.

## Anatomy of a good detection

| Part | Example |
|---|---|
| Goal | Catch password guessing that worked |
| Data | SSH or Windows logon events |
| Logic | 5 or more failures, then a success, same source, within 10 minutes |
| False positives | A person with a new password, a misconfigured script |
| Response | Contact the user, check what the session did, reset if needed |
| Test | How to trigger it safely |

As a Sigma rule, the vendor neutral format:

```yaml
title: Office application starts PowerShell
status: experimental
logsource:
  category: process_creation
  product: windows
detection:
  selection:
    ParentImage|endswith:
      - '\winword.exe'
      - '\excel.exe'
    Image|endswith: '\powershell.exe'
  condition: selection
falsepositives:
  - Rare legitimate macros
level: high
```

### The same rule in three languages

Adverts for SOC jobs ask for **SPL** (Splunk) or **KQL** (Microsoft Sentinel and Defender). It's one idea with different spelling. The Sigma rule above, converted with the `sigma` tool:

Splunk (SPL). Add your own index and source in front:

```text
(ParentImage IN ("*\\winword.exe", "*\\excel.exe")) Image="*\\powershell.exe"
```

Microsoft Defender (KQL):

```text
DeviceProcessEvents
| where (InitiatingProcessFolderPath endswith "\\winword.exe"
      or InitiatingProcessFolderPath endswith "\\excel.exe")
  and FolderPath endswith "\\powershell.exe"
```

And counting, which is what you'll do all day. "Which addresses failed to log in most, in the last hour?"

| Language | Query |
|---|---|
| SQL | `SELECT ip, COUNT(*) AS n FROM logins WHERE ok = 0 GROUP BY ip ORDER BY n DESC` |
| SPL | `EventCode=4625 earliest=-1h`, then pipe to `stats count by IpAddress`, then pipe to `sort - count` |
| KQL | `SecurityEvent`, then `where TimeGenerated > ago(1h) and EventID == 4625`, then `summarize n = count() by IpAddress`, then `order by n desc` |

Filter, group, count, sort. If you did the SQL exercise in module 03, you can already read all three. Field names depend on how your logs are set up. [sigconverter.io](https://sigconverter.io/) shows conversions in your browser.

## Triage, the same way every time

1. What does the alert claim happened?
2. Is it true? Look at the raw log
3. Is it normal for this user and this machine?
4. What happened just before and just after?
5. Close, escalate or contain. Write down why

Alert fatigue is a real security problem. A rule that's wrong 99 times out of 100 trains people to ignore it. Tune it or delete it.

### What a good ticket looks like

> **Summary:** Office document started PowerShell on LAPTOP-07 (Karim, finance). Confirmed malicious. Machine isolated 10:42 UTC.
> 
> **What I saw:** at 10:31 `winword.exe` started `powershell.exe` with a hidden window and an encoded command. Decoded, it downloads a file from 203.0.113.90.
> 
> **What I checked:** no other machine contacted that address in 30 days. Karim opened an "invoice" from an unknown sender at 10:30. No new accounts or scheduled tasks.
> 
> **What I did:** isolated the laptop, blocked the address, asked mail admins to pull the message. Two other people received it and neither opened it.
> 
> **Still open:** the downloaded file isn't analysed yet. **Handover to the evening shift:** check for sign ins to Karim's account from new places.

The next person can carry on without calling you. That's the test.

## Build a home SIEM

I'd use **Wazuh**: free, does alerts, and there's plenty of help online. Elastic is a good second choice. The free Splunk licence is fine for learning SPL but has no alerting.

1. Make an Ubuntu VM with 4 processors, 8 GB of memory and 50 GB of disk. Less memory? Use a hosted lab instead
2. Install Wazuh with the single command in the official [quickstart](https://documentation.wazuh.com/current/quickstart.html). Save the admin password it prints
3. Open the dashboard in your browser and use **Deploy new agent**. It writes the install command for your other VM
4. Check that the agent shows as active, then fail an SSH login five times on it. Within a minute you should see authentication failures
5. On Windows, install Sysmon first, then tell the agent to read its log
6. Take a snapshot. You'll break something

Then trigger behaviours with Atomic Red Team **inside your isolated lab** and see what you catch. For each one, write: did it log, did it alert, would I have noticed?

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html) | Install, first agent, first alert | 8 |
| [KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators) from Microsoft | Common operators, then aggregation | 5 |
| [KC7](https://kc7cyber.com/), free investigation games | Two beginner cases. They teach KQL as you go | 8 |
| [Sigma rules](https://github.com/SigmaHQ/sigma) | Read ten process creation rules | 3 |
| The exercises below |  | 18 |

## Do this

1. Extend [Lab 1](../labs/01-log-detective/README.md) into a detection for one password tried against many users. Write it up like [this example](../examples/05-detection-write-up.md)
2. Build the home SIEM and write five detections, each with a test and a false positive note
3. Do three beginner investigations on CyberDefenders or a similar platform

## You're ready to move on when

- You completed the loop: attack your lab, detect it, tune it, document it
- You can triage an alert out loud, step by step
