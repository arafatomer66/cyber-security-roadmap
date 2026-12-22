# 01. Operating systems

> **Time:** 40 to 45 hours · **Before this:** module 00 · **You'll be able to:** work in Linux and Windows from the command line and know where evidence lives

Every attack ends up as a process, a file, a user or a network connection on some machine. If you know what normal looks like, strange things stand out.

## Linux

Learn these until they're boring:

| Area | Commands and places |
|---|---|
| Moving and reading | `ls -la`, `cd`, `cat`, `less`, `tail -f`, `find`, `file` |
| Text | `grep`, `cut`, `sort`, `uniq -c`, `awk`, `sed`, pipes and redirects |
| Permissions | `chmod`, `chown`, `id`, `sudo -l`, the setuid bit |
| Processes | `ps aux`, `top`, `kill`, `systemctl`, `/proc` |
| Network | `ip a`, `ss -tulpn`, `curl`, `dig` |
| Logs | `journalctl`, `/var/log/auth.log` on Debian and Ubuntu, `/var/log/secure` on Red Hat family |
| Scheduled jobs | `crontab -l`, `/etc/cron.*`, systemd timers |

One pipeline you'll use forever, counting the addresses with the most failed SSH logins:

```bash
grep "Failed password" /var/log/auth.log \
  | grep -oE 'from [^ ]+ port [0-9]+( ssh2)?$' | cut -d' ' -f2 | sort | uniq -c | sort -rn | head
```

The `$` matters. It reads the address at the **end** of the line, which SSH wrote, and not one the attacker typed as a username.

**Permissions are the heart of it.** `-rwxr-x---` means the owner can do anything, the group can read and run, everyone else gets nothing. The setuid bit makes a program run as its owner, so a badly written setuid root program is a way to become root.

### Walkthrough: what is this thing on port 8000?

Start something, then investigate it as if you'd never seen it:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 &
sudo ss -tulpn | grep 8000       # which process owns the port?
ps -o pid,ppid,user,lstart,cmd -p <pid>     # who started it, and when?
sudo ls -l /proc/<pid>/cwd /proc/<pid>/exe  # from which folder, which program?
kill <pid>
```

Put the number you got in place of `<pid>`. Port, process, parent, person, place. Those five questions work on any strange thing you'll ever find.

## Windows

Most companies run on Windows, so don't skip it even if you love Linux.

| Area | What to know |
|---|---|
| Accounts | Local versus domain users, Administrators group, SYSTEM, UAC |
| Processes | Task Manager, then Process Explorer. Learn which parent starts which child |
| Services and tasks | `Get-Service`, `Get-ScheduledTask`. Both are common hiding places |
| Registry | What it is, and the `Run` keys that start programs at login |
| Logs | Event Viewer. Security log IDs 4624 (logon), 4625 (failed logon), 4688 (new process), 4720 (account created) |
| PowerShell | `Get-Process`, `Get-WinEvent`, objects in the pipeline |

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 20 |
  Select-Object TimeCreated, Message
```

Event 4688 only appears if process creation auditing is turned on. Missing logs are a finding too.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| [The Linux Command Line](https://linuxcommand.org/tlcl.php), free book | Parts 1 and 2, then the chapters on processes and permissions again | 14 |
| [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) | Levels 0 to 20 | 14 |
| [PowerShell 101](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/00-introduction) from Microsoft | Chapters 1 to 6 | 8 |
| Your own VM | The exercises below | 6 |

## Do this

1. OverTheWire **Bandit**, levels 0 to 20. Write down the idea behind each level, not the password.
2. On your Ubuntu VM: create two users, share a folder with one and not the other, and prove it works.
3. Fail an SSH login on purpose five times, then find it in the logs. You need `openssh-server` installed, see [Setup](../SETUP.md).
4. On a Windows evaluation VM: create a user, then find event 4720.

## Common mistakes

- Living as root. Use a normal user and `sudo`.
- Installing Kali on day one. Learn plain Ubuntu first. Kali is just Linux with tools preinstalled.
- Copying commands you can't explain. Use `man`.

## You're ready to move on when

- You can find which process is listening on a port, who owns it, and what started it
- You can read `ls -la` output and say exactly who can do what
