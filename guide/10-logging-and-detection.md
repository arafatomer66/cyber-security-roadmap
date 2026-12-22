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

## Triage, the same way every time

1. What does the alert claim happened?
2. Is it true? Look at the raw log
3. Is it normal for this user and this machine?
4. What happened just before and just after?
5. Close, escalate or contain. Write down why

Alert fatigue is a real security problem. A rule that's wrong 99 times out of 100 trains people to ignore it. Tune it or delete it.

## Build a home SIEM

Use Wazuh, the Elastic stack or Splunk Free. Give the VM 8 GB of memory if you can. Send logs from one Linux and one Windows VM, with Sysmon on Windows. Then trigger behaviours with Atomic Red Team **inside your isolated lab** and see what you catch.

## Do this

1. Extend [Lab 1](../labs/01-log-detective/README.md) into a detection for one password tried against many users. Write it up like [this example](../examples/05-detection-write-up.md)
2. Build the home SIEM and write five detections, each with a test and a false positive note
3. Do three beginner investigations on CyberDefenders or a similar platform

## You're ready to move on when

- You completed the loop: attack your lab, detect it, tune it, document it
- You can triage an alert out loud, step by step
