# 09. Hardening and defence

> **Time:** 20 to 24 hours · **Before this:** module 08 · **You'll be able to:** make a machine and a network much harder to attack

## Where to spend effort first

If a small company asked me where to start, this is the list:

1. MFA everywhere, phishing resistant for admins
2. Automatic updates
3. Backups that are offline or can't be altered, **with a tested restore**
4. No daily work from admin accounts
5. Endpoint protection on every device
6. Nothing exposed to the internet that doesn't need to be
7. Logs kept somewhere an attacker can't delete them

## Harden a Linux server

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y unattended-upgrades ufw fail2ban
sudo ufw default deny incoming
sudo ufw allow OpenSSH
sudo ufw enable
```

Then in `/etc/ssh/sshd_config`, **after** checking that your key login works in a second terminal:

```
PermitRootLogin no
PasswordAuthentication no
```

Run `sudo sshd -t` to check the config, then reload the service. Keep your current session open until you've proved a new one works. Everyone locks themselves out once.

After that: remove services you don't need, run apps as their own users, and compare against a CIS Benchmark.

## Network defence

- **Segment.** The guest wifi, the printers and the payroll database shouldn't share a network
- **Default deny,** inbound and, where you can, outbound. Outbound rules catch malware calling home
- **IDS and IPS.** Suricata and Zeek are the open source ones to learn
- **DNS filtering.** Cheap and surprisingly effective
- **VPN or zero trust access.** Admin interfaces never face the internet directly

## Endpoints

Antivirus matches known bad files. EDR watches behaviour, such as Word starting PowerShell which then downloads something, and lets you isolate a machine remotely. Full disk encryption turns a stolen laptop into a lost asset instead of a data breach.

## Email

SPF says who may send for your domain, DKIM signs messages, DMARC tells receivers what to do when checks fail and sends you reports. Start DMARC at `p=none`, read the reports, then move to `quarantine` and `reject`.

## Do this

1. Harden your VM, run Lynis before and after, and compare the scores
2. Take a backup, delete the data, restore it. An untested backup is a hope
3. Look up the SPF and DMARC records of three companies with `dig TXT`

## You're ready to move on when

- You can harden a fresh server from your own checklist in under an hour
- You can defend your top seven list for a 20 person company
