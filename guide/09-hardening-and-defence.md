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

**Docker goes around ufw.** A container started with `-p 3000:3000` is open to the whole network, whatever ufw says, because Docker writes its own firewall rules. Use `-p 127.0.0.1:3000:3000` unless others really need it, and check from **another** machine with `nmap`.

Next, SSH. Set up a **key** before you turn passwords off. On your own computer, not the server:

```bash
ssh-keygen -t ed25519                  # press enter for the file, then choose a passphrase
ssh-copy-id yourname@your-server       # asks for your password one last time
ssh yourname@your-server               # should ask for the key's passphrase, not your password
```

The key has two halves. The private one (`id_ed25519`) never leaves your computer. The public one (`id_ed25519.pub`) goes on every server you use. No `ssh-copy-id` on Windows? Paste the public half into `~/.ssh/authorized_keys` on the server, as one line.

Only when that works, create `/etc/ssh/sshd_config.d/00-hardening.conf`:

```
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
```

Why a new file and not the main one? SSH uses the **first** value it finds, and Ubuntu reads the files in that folder first. Some installs already have a file there that says `PasswordAuthentication yes`, so an edit further down does nothing at all. The `00` puts yours first.

Now prove it, because a config that looks right isn't the same as one that works:

```bash
sudo sshd -t                                          # any typing mistakes?
sudo sshd -T | grep -iE 'passwordauth|permitroot'     # what SSH will really do
sudo systemctl reload ssh
ssh -o PubkeyAuthentication=no yourname@your-server   # must be refused
```

Keep your current session open until a new key login has worked. Everyone locks themselves out once.

After that: remove services you don't need, run apps as their own users, and compare against a CIS Benchmark.

## Network defence

- **Segment.** The guest wifi, the printers and the payroll database shouldn't share a network
- **Default deny,** inbound and, where you can, outbound. Outbound rules catch malware calling home
- **IDS and IPS.** Suricata and Zeek are the open source ones to learn
- **DNS filtering.** Cheap and surprisingly effective
- **VPN or zero trust access.** Admin interfaces never face the internet directly

### Practise: a tiny segmented network

You can build this on one laptop with Docker. Two networks: customers can reach the shop, only the shop can reach the database.

```bash
docker network create front
docker network create --internal back
docker run -d --name db   --network back  nginx:alpine
docker run -d --name shop --network front nginx:alpine
docker network connect back shop

docker run --rm --network front alpine wget -qO- -T 3 http://shop | head -4   # works
docker run --rm --network front alpine wget -qO- -T 3 http://db               # fails
docker exec shop wget -qO- -T 3 http://db | head -4                           # works
docker exec db wget -qO- -T 3 http://1.1.1.1                                  # fails, no way out

docker rm -f shop db && docker network rm front back
```

(Both are plain web servers here, standing in for a shop and a database.)

Now think like an attacker who owns `shop`. What can they reach? That's the real question behind every network diagram.

## Endpoints

Antivirus matches known bad files. EDR watches behaviour, such as Word starting PowerShell which then downloads something, and lets you isolate a machine remotely. Full disk encryption turns a stolen laptop into a lost asset instead of a data breach.

## Email

SPF says who may send for your domain, DKIM signs messages, DMARC tells receivers what to do when checks fail and sends you reports. Start DMARC at `p=none`, read the reports, then move to `quarantine` and `reject`.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [Ubuntu Server security guides](https://documentation.ubuntu.com/server/how-to/security/) | Firewall, users, AppArmor | 4 |
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks), free with sign up | The Ubuntu one. Read 20 items and why they exist | 5 |
| [Professor Messer](https://www.professormesser.com/) | The firewall, VPN and segmentation videos | 3 |
| The exercises on this page |  | 10 |

## Do this

1. Harden your VM, run Lynis before and after, and compare the scores
2. Take a backup, delete the data, restore it. An untested backup is a hope
3. Look up the SPF and DMARC records of three companies with `dig TXT`

## You're ready to move on when

- You can harden a fresh server from your own checklist in under an hour
- You can defend your top seven list for a 20 person company
