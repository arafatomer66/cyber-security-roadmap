# Set up your lab

Do this once, in week 1. It takes an evening. You can start module 01 with only the first two parts.

## What you need

| Your computer | What works |
|---|---|
| 16 GB memory or more, 100 GB free | Everything here |
| 8 GB memory | One small virtual machine at a time. [Lab 13](labs/13-triage-queue/README.md) replaces the home SIEM and [Lab 11](labs/11-kerberoast-hunt/README.md) most of the Active Directory lab, both without a VM |
| Less, or a locked work laptop | Browser based labs (TryHackMe, PortSwigger) plus the Python labs |
| Mac with Apple silicon (M1 and later) | Nearly everything. See the notes below for Windows Server |

## 1. Python and Git

Install Python from [python.org](https://www.python.org/downloads/), Homebrew or your Linux package manager. **On a Mac, don't use the Python Apple ships.** It's missing a function Lab 3 needs.

```bash
python3 --version        # 3.8 or newer
git --version
git clone https://github.com/arafatomer66/cyber-security-roadmap.git
cd cyber-security-roadmap
python3 labs/run_tests.py    # should end with: All labs pass
```

On Windows, type `python` instead of `python3`.

### Git in ten minutes

You'll keep notes and projects in Git from day one. This is all you need for now:

```bash
cd ~                     # out of the course folder
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git init my-security-notes && cd my-security-notes
echo "# My notes" > README.md
git status               # what changed?
git add README.md        # choose what goes in the next save
git commit -m "Start my notes"
git log --oneline        # history
```

Your name and email end up in every commit, for everyone to see. GitHub can give you a private address for this, under Settings, Emails.

To put it online, follow GitHub's [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world). Remember that history is forever: a password you commit and then delete is still in there.

## 2. A Linux virtual machine

A virtual machine (VM) is a computer inside your computer. Break it, throw it away, start again.

1. Install [VirtualBox](https://www.virtualbox.org/wiki/Downloads) on Windows, Linux or an Intel Mac. On Apple silicon use [UTM](https://mac.getutm.app/)
2. Download [Ubuntu Server](https://ubuntu.com/download/server), the long term support version. **Apple silicon needs the ARM version**
3. Create a VM with 2 processors, 2 GB of memory (4 GB if you have it) and 25 GB of disk
4. During the install, tick **Install OpenSSH server**
5. Log in, update, then take a **snapshot** and call it `clean`

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y openssh-server net-tools nmap
ip a                     # write down the address
```

Now log in to it from your own computer's terminal, the way you'd reach a real server:

- **UTM:** `ssh yourname@the-address-you-wrote-down`
- **VirtualBox:** by default your computer can't reach the VM. Open Settings, Network, Port Forwarding, and add a rule: host IP `127.0.0.1`, host port `2222`, guest port `22`. Then run `ssh -p 2222 yourname@127.0.0.1`

## 3. A safe network

```mermaid
flowchart LR
    accTitle: Your computer connects virtual machines to the internet through NAT, and to each other through a host only network
    I["Internet"] --- H["Your computer"]
    H --- N["NAT: VM can download updates"]
    H --- O["Host only: VMs and your computer, nothing else"]
    N --- V["Ubuntu VM"]
    O --- V
    O --- T["Vulnerable target VM"]
```

| Network type | Use it for |
|---|---|
| **NAT** | Downloading updates and tools |
| **Host only** | Attacking and defending. Nothing gets out |
| **Bridged** | Almost never. It puts the VM on your home network with everyone else |

**How to switch a VM to host only:**

- **VirtualBox:** in the main window open the Network tool, go to the host only tab and press Create. Then in the VM's Settings, Network, set **Attached to** to the host only option
- **UTM:** select the VM, press the settings button, choose Network and set **Network Mode** to Host Only

Do your downloads on NAT first, then switch. To have **both** in VirtualBox, leave Adapter 1 on NAT and turn on Adapter 2 as host only.

If `ip a` shows the new adapter without an address, tell Ubuntu to ask for one. Use the name you see, often `enp0s8`:

```bash
printf 'network:\n  version: 2\n  ethernets:\n    enp0s8:\n      dhcp4: true\n' | sudo tee /etc/netplan/60-hostonly.yaml
sudo chmod 600 /etc/netplan/60-hostonly.yaml && sudo netplan apply
```

Rule: **a deliberately vulnerable machine only ever gets a host only network.** To check, run `ping -c 2 1.1.1.1` inside it. It should fail.

The examples in this course use `192.168.56.10` for the target, which is in VirtualBox's usual host only range. Yours may differ.

## 4. Docker

Docker runs an app and everything it needs in a small isolated box, called a container. We use it for practice targets and for trying things quickly. Install it from [the official page](https://docs.docker.com/get-started/get-docker/), then:

```bash
docker run --rm hello-world
docker run --rm -it ubuntu:24.04 bash     # a throwaway Linux. Type exit to delete it
```

| Part | Meaning |
|---|---|
| `--rm` | Delete the container when it stops |
| `-it` | Let me type into it |
| `-p 127.0.0.1:3000:3000` | Open port 3000, but only to my own computer |

A container isn't as strong a wall as a VM. Never use one for real malware.

## 5. Windows

Get trial copies of Windows from the Microsoft Evaluation Center, only when a module asks for it.

- **Modules 01 and 10** need one Windows 10 or 11 machine. If you use Windows already, a VM of the same is best, but reading your own event log is fine
- **Module 14** needs Windows Server. The normal trial image is for Intel and AMD processors. **On Apple silicon it's painfully slow,** so rent a small cloud VM by the hour or use a hosted Active Directory room instead (TryHackMe has a beginner one called Active Directory Basics). Delete the cloud VM the same day and set a budget alert first

### On an Apple silicon Mac

| Module | What to do |
|---|---|
| 01 to 09 | Everything works with ARM Ubuntu in UTM |
| 10 | Lab 13 works. Wazuh runs on ARM Linux. For Windows logs, use Windows 11 for ARM in UTM |
| 12 | Static analysis works. Running Intel samples doesn't, so use a hosted sandbox |
| 13 | Most downloadable targets are for Intel. Use UTM's Emulate (slow) or an online platform |
| 14 | Lab 11, then a cloud VM by the hour or an online Active Directory room |

## Check yourself

- [ ] The lab tests pass on your computer
- [ ] You can `ssh` into your VM
- [ ] You have a snapshot called `clean` and you've gone back to it once
- [ ] A VM on the host only network can't reach the internet
- [ ] `docker run --rm hello-world` works
- [ ] Your notes have a first commit

## When it doesn't work

| Problem | Try |
|---|---|
| VM won't start, says virtualisation is off | Turn on VT-x or AMD-V in the BIOS |
| VM installs but shows only a black screen on a Mac | You downloaded the Intel image. Get the ARM one |
| `ssh: connection refused` | `sudo systemctl status ssh` in the VM. Not installed or not running |
| `ssh: connection timed out` | Wrong address or wrong network type. In VirtualBox, check the port forwarding rule |
| `docker: permission denied` on Linux | Use `sudo`, or read Docker's notes on the `docker` group. Being in it is as good as root |
