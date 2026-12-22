# 02. Networking

> **Time:** 40 to 45 hours · **Before this:** module 01 · **You'll be able to:** read a packet capture and explain what happened

This is the module people skip and regret. Firewalls, scans, phishing, malware traffic and cloud networks all sit on it.

## The layers that matter in practice

| Layer | What it does | Examples | What goes wrong |
|---|---|---|---|
| Link | Same local network | Ethernet, ARP, MAC addresses | ARP spoofing |
| Internet | Between networks | IP, ICMP, routing | IP spoofing, exposed services |
| Transport | Between programs | TCP, UDP, ports | Port scanning, SYN floods |
| Application | What the user wants | HTTP, DNS, SMTP, SSH, TLS | Nearly everything else |

Learn the seven layer OSI names for interviews. Think in these four for work.

## What happens when you open a website

1. Your computer asks **DNS** for the address of the name
2. It sees the address isn't local, so it sends to the **gateway**
3. **TCP** handshake: SYN, SYN ACK, ACK (HTTP/3 uses QUIC over UDP instead)
4. **TLS** handshake: the server proves its name with a certificate and both sides agree keys
5. Your browser sends an **HTTP** request and gets a response

Be able to tell this story in five minutes. Then tell it again as an attacker: where could you listen, lie or block?

## Things to know cold

- **Subnets.** `/24` is 256 addresses, `/16` is 65,536. Practise until you can split a `/24` into four `/26` networks
- **Private ranges.** `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`
- **NAT.** Many private addresses behind one public one. It isn't a firewall, though it hides things
- **TCP versus UDP.** Connection and ordering versus fire and forget

| Port | Service | Port | Service |
|---|---|---|---|
| 22 | SSH | 389 / 636 | LDAP / LDAPS |
| 25 | SMTP | 443 | HTTPS |
| 53 | DNS | 445 | SMB |
| 80 | HTTP | 3306 / 5432 | MySQL / PostgreSQL |
| 88 | Kerberos | 3389 | RDP |

If 445, 3389 or a database port is open to the whole internet, that's usually a finding.

### Walkthrough: splitting a network

Split `192.168.10.0/24` into four equal parts.

1. A `/24` has 256 addresses. Four parts means 256 / 4 = **64 each**
2. 64 addresses is `/26`, because each step from `/24` halves the size: `/25` is 128, `/26` is 64
3. Count up in 64s:

| Network | Usable addresses | Broadcast |
|---|---|---|
| `192.168.10.0/26` | .1 to .62 | .63 |
| `192.168.10.64/26` | .65 to .126 | .127 |
| `192.168.10.128/26` | .129 to .190 | .191 |
| `192.168.10.192/26` | .193 to .254 | .255 |

Check yourself with Python: `python3 -c "import ipaddress; print(list(ipaddress.ip_network('192.168.10.0/24').subnets(new_prefix=26)))"`

Is `192.168.10.130` on the same network as `192.168.10.100`? No. One is in the third part and one in the second, so they need a router to talk, and a firewall can sit in between. That's why security people care.

## Tools

```bash
dig example.com +short          # who is this name?
curl -v https://example.com     # watch the TLS and HTTP steps
sudo tcpdump -i any port 53     # watch DNS live
nmap -sV 192.168.56.10          # services on YOUR lab machine only
```

Wireshark filters worth remembering: `dns`, `http.request`, `tls.handshake.type == 1`, `tcp.flags.syn == 1 && tcp.flags.ack == 0`.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [Professor Messer's Network+ course](https://www.professormesser.com/network-plus/n10-009/n10-009-video/n10-009-training-course/), free videos | Sections 1 and 2, then the security section | 20 |
| [Subnetting Mastery](https://www.practicalnetworking.net/stand-alone/subnetting-mastery/) | All of it, then 20 practice problems | 6 |
| [Wireshark docs](https://www.wireshark.org/docs/) | Capturing, and display filters | 4 |
| Your own captures | The exercises below | 10 |

## Do this

1. Capture yourself opening one website. Find the DNS lookup, the TCP handshake and the TLS hello.
2. Run a plain HTTP server with `python3 -m http.server`, capture a request, and read it in clear text. Now you know why TLS matters.
3. Draw your home network: devices, addresses, gateway, DNS.
4. Run nmap against your VM, open a port, run it again, compare.

## You're ready to move on when

- You can tell the website story without notes
- Given a capture, you can say who talked to whom, on what port, and whether it was encrypted
