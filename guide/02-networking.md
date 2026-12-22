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

## Tools

```bash
dig example.com +short          # who is this name?
curl -v https://example.com     # watch the TLS and HTTP steps
sudo tcpdump -i any port 53     # watch DNS live
nmap -sV 192.168.56.10          # services on YOUR lab machine only
```

Wireshark filters worth remembering: `dns`, `http.request`, `tls.handshake.type == 1`, `tcp.flags.syn == 1 && tcp.flags.ack == 0`.

## Do this

1. Capture yourself opening one website. Find the DNS lookup, the TCP handshake and the TLS hello.
2. Run a plain HTTP server with `python3 -m http.server`, capture a request, and read it in clear text. Now you know why TLS matters.
3. Draw your home network: devices, addresses, gateway, DNS.
4. Run nmap against your VM, open a port, run it again, compare.

## You're ready to move on when

- You can tell the website story without notes
- Given a capture, you can say who talked to whom, on what port, and whether it was encrypted
