package com.xeno.linuxguide

data class Lesson(val title: String, val level: String, val body: String)

object Lessons {
    val lessons = listOf(
        Lesson("1. Linux Beginner Course", "Beginner", """
Welcome to Linux. Linux is the kernel (core) plus tools around it. A distro (distribution) packages everything: Ubuntu, Debian, Kali, Alpine, Arch.

First commands to practice:
pwd            -> where am I?
ls -la         -> list files, including hidden
cd folder      -> enter folder, cd .. goes back, cd ~ home
cat file.txt   -> read a file
echo hello     -> print text
man ls         -> manual page, q to quit
history        -> your past commands
clear          -> clean screen

Golden rules:
1. Linux is case-sensitive: File.txt and file.txt are different.
2. Everything is a file: folders, devices, even processes in /proc.
3. Tab key auto-completes names. Up arrow repeats history.
4. Never run commands you do not understand, especially with sudo.
5. Read error messages: they usually tell the exact problem.

Practice: make a folder 'xeno', enter it, create hello.txt with echo, read it with cat, list it with ls -la.
""".trimIndent()),
        Lesson("2. Terminal Command Lessons", "Beginner", """
Anatomy of a command:  command [options] [arguments]
Example: ls -la /home
  ls    = command
  -la   = options (long format + all files)
  /home = argument (where to look)

Useful patterns:
command --help        -> quick help for almost every tool
man command           -> full manual
cmd1 | cmd2           -> pipe: output of cmd1 becomes input of cmd2
cmd > file.txt        -> save output to file (overwrite)
cmd >> file.txt       -> append output to file
cmd < file.txt        -> read input from file
cmd1 && cmd2          -> run cmd2 only if cmd1 succeeded
cmd &                 -> run in background
Ctrl+C                -> stop running command
Ctrl+L                -> clear screen
Ctrl+R                -> search command history

Example pipeline:
cat /var/log/auth.log | grep Failed | wc -l
= read log, keep lines with Failed, count them.

Practice: ls -la | grep txt ; echo done > note.txt ; cat note.txt
""".trimIndent()),
        Lesson("3. Linux Filesystem Tutorial", "Beginner", """
Important folders:
 /            root of everything
 /home/user   your personal files
 /root        root user's home
 /etc         configuration files
 /var         logs, caches, changing data (/var/log)
 /usr         installed programs and libraries
 /bin /sbin   essential commands (often links to /usr/bin)
 /tmp         temporary files, cleared on reboot
 /dev         devices (disks, terminals)
 /proc        live kernel/process information
 /sys         hardware/kernel settings
 /mnt /media  mounted disks and USB
 /opt         optional extra software

Paths:
 Absolute: /home/user/file.txt (starts from /)
 Relative: docs/file.txt (from current folder)
 .  = current folder    .. = parent folder    ~ = home

Permissions (ls -l): -rwxr-xr--
 First char: - file, d directory, l link
 Then owner / group / others: r=read w=write x=execute
 chmod +x script.sh makes it runnable.
 chmod 600 key.pem = only owner read/write (for SSH keys).

Practice: ls -la / ; ls /etc | head ; stat ~/ ; df -h
""".trimIndent()),
        Lesson("4. Package Installation Tutorial", "Beginner", """
Every distro has a package manager. Always update lists first.

Debian / Ubuntu / Kali (apt):
 sudo apt update
 sudo apt install curl git python3
 sudo apt remove curl
 apt search editor

Alpine Linux (XENO Terminal Linux):
 apk update
 apk add python3 git curl
 apk del curl
 apk search editor

Termux on Android (no root):
 pkg update
 pkg install python git
 pkg uninstall python

Fedora: sudo dnf install curl
Arch:   sudo pacman -S curl   (update all: sudo pacman -Syu)

Python packages (use a venv):
 python3 -m venv venv && source venv/bin/activate
 pip install requests

Node packages:
 npm install express        (in project)
 npm install -g nodemon     (global tool)

Safety:
- Only install from official repos / trusted sources.
- Read what will be installed/removed before pressing Y.
- Random install scripts from internet (curl | bash) are risky: download, read, then decide.
- Keep system updated: security fixes come through updates.
""".trimIndent()),
        Lesson("5. Bash Scripting Course", "Intermediate", """
A script is a text file of commands. Start with a shebang:

#!/bin/bash
name="XENO"
echo "Hello ${'$'}name"
echo "Today is ${'$'}(date)"

Save as hello.sh, then: chmod +x hello.sh && ./hello.sh

Variables:  name=value (no spaces), use with ${'$'}name
Arguments:  ${'$'}1 first, ${'$'}2 second, ${'$'}@ all, ${'$'}# count
Input:      read -p "Your name: " user

Condition:
if [ -f file.txt ]; then
  echo "exists"
else
  echo "missing"
fi

Loop:
for f in *.txt; do
  echo "File: ${'$'}f"
done

while read line; do echo "${'$'}line"; done < file.txt

Functions:
greet() { echo "Hello ${'$'}1"; }
greet World

Exit codes: 0 = success, non-zero = error. Check with echo ${'$'}?
Use set -e at top to stop script on first error.

Practice: write backup.sh that copies ~/docs to ~/backup with date in name using tar.
""".trimIndent()),
        Lesson("6. Python on Linux", "Intermediate", """
Install: sudo apt install python3 python3-pip python3-venv
Alpine:  apk add python3 py3-pip
Termux:  pkg install python

Always use a virtual environment per project:
 python3 -m venv venv
 source venv/bin/activate
 pip install requests flask
 deactivate

First script (app.py):
 name = input("Your name: ")
 print(f"Hello {name}")

Run: python3 app.py

Useful modules:
 os, sys, pathlib  -> files and system
 requests           -> HTTP/API calls
 json               -> JSON data
 subprocess         -> run shell commands
 socket             -> networking
 sqlite3            -> built-in database

Web server in one line (share folder on LAN):
 python3 -m http.server 8000

Automation idea: script that renames photos, checks a website every minute, or sends yourself a report file.

Errors: ModuleNotFoundError = pip install it inside venv. IndentationError = spaces must be consistent (4 spaces).
""".trimIndent()),
        Lesson("7. Root vs Non-Root", "Beginner", """
Normal user: can use own files, install in home, run most tools. Cannot change system files, other users' data, firewall, or raw network capture.

Root (superuser): can do everything, including breaking the system. One wrong rm command as root can delete the whole OS.

sudo: run ONE command as root with your password. Safer than staying root.
 sudo apt update
 sudo -i        (root shell; exit when done)

Android root (Magisk / KernelSU / APatch):
- Gives apps su access after your approval.
- Enables full Linux chroot, firewall, packet capture, system backup.
- Risks: banking apps may block, warranty/OTA issues, malware with root = total control, wrong module can bootloop.
- Temporary root (like some KernelSU LKM setups) disappears after reboot.

PRoot / Termux fake root: looks like root inside Linux distro but is NOT real root. No kernel access, no raw packets, no real firewall. Safe and enough for learning, Python, Node, git, most tools.

Rule: use normal user daily, sudo only when needed, never run unknown scripts as root.
""".trimIndent()),
        Lesson("8. Linux on Android Tutorial", "Beginner", """
Ways to run Linux on Android:

1. Termux (no root): real terminal + packages (python, git, node, ssh).
   pkg update && pkg install python git curl
   termux-setup-storage  -> access /sdcard files

2. PRoot distro (no root): full Ubuntu/Debian/Alpine userland.
   pkg install proot-distro
   proot-distro install ubuntu
   proot-distro login ubuntu
   XENO Terminal Linux uses Alpine + PRoot the same way.

3. Rooted chroot (Magisk/KernelSU): real Linux with kernel access.
   Faster, real networking tools, but needs root and care.

4. Virtual machine apps: full kernel, heavy and slow on phones.

Limits on Android/PRoot:
- No systemd, no kernel modules, no raw packet capture (tcpdump/aircrack need root + monitor Wi-Fi).
- Android kills background apps: disable battery optimization for Termux.
- ARM64: most tools have arm64 builds; x86-only binaries will not run.
- Storage is slower; big builds take time and battery.

Good phone Linux uses: learn commands, Python/Node coding, SSH to servers, git, web dev server, automation scripts, CTF practice in labs.
""".trimIndent()),
        Lesson("9. Cybersecurity Fundamentals", "Intermediate", """
Core ideas:
- Confidentiality, Integrity, Availability (CIA triad).
- Least privilege: give only needed access.
- Defense in depth: many layers, not one wall.
- Patch everything: most attacks use known, fixed bugs.
- Strong unique passwords + 2FA everywhere.
- Backups: 3 copies, 2 media, 1 offsite. Test restore.

Threats to know: phishing, malware, ransomware, brute force, SQL injection, XSS, man-in-the-middle, social engineering.

Protect your Linux:
 sudo apt update && sudo apt upgrade
 sudo ufw allow ssh && sudo ufw enable
 Install fail2ban for SSH brute force.
 SSH keys instead of passwords; disable root SSH login.
 Check listening ports: ss -tulnp
 Check failed logins: journalctl -u ssh | grep Failed
 Encrypt disk (LUKS) and important files (gpg/age).

Protect your accounts: password manager (KeePassXC/Bitwarden), 2FA app, never reuse passwords, verify sender before clicking links.

Golden rule: security is a habit, not one tool.
""".trimIndent()),
        Lesson("10. Ethical Penetration Testing", "Advanced", """
Penetration testing = attacking systems WITH permission to find weaknesses before criminals do.

Legal/ethical rules (non-negotiable):
- Only test systems you own, or with written authorization stating scope.
- Labs are safe: TryHackMe, Hack The Box, VulnHub, your own VMs, CTFs.
- Never test school/company/government/neighbor networks without permission. It can be a crime even if you 'meant well'.
- Stay in scope, avoid damage, report findings responsibly.

Standard phases:
1. Recon: whois, dig, theHarvester, subfinder (public info)
2. Scanning: nmap -sV on authorized target
3. Enumeration: services, versions, shares, web paths (gobuster)
4. Exploitation: only in lab/authorized scope, prefer safe proof
5. Post-exploitation: understand impact, do not steal/destroy data
6. Reporting: what, where, risk, how to fix. The report is the product.

Build skills: Linux, networking (TCP/IP, DNS, HTTP), Python, web basics, then tools in this guide book (Cybersecurity / Web Security categories).

Career path: IT/helpdesk -> sysadmin/network -> SOC analyst -> pentester. Certifications later; skills and lab practice first.
""".trimIndent()),
        Lesson("11. Advanced Linux Troubleshooting", "Advanced", """
Systematic method: What changed? What exactly fails? Read the error. Check logs. Change one thing at a time.

First checks:
 df -h              disk full?
 free -h            RAM/swap pressure?
 uptime             load average vs CPU cores
 systemctl --failed failed services
 journalctl -xe     recent errors
 dmesg | tail       kernel/hardware errors

Network broken:
 ip a               do I have an IP?
 ip route           default gateway?
 ping gateway, ping 1.1.1.1, ping example.com
   (gateway ok + 1.1.1.1 ok + name fails = DNS problem)
 dig example.com    DNS answer?
 ss -tulnp          is service listening?

Service will not start:
 systemctl status service
 journalctl -u service -n 50
 config test: nginx -t / apache2ctl configtest / sshd -t

Process stuck:
 ps aux | grep name ; kill PID ; kill -9 PID (last resort)
 strace -p PID to see what it waits on.

Disk/boot problems:
 Boot live USB, fsck filesystem, check /etc/fstab UUIDs with blkid.
 Keep backups before repairs.

Golden tools: logs, man pages, --help, search exact error text.
""".trimIndent()),
        Lesson("12. SSH and Remote Servers", "Intermediate", """
SSH = secure remote control of Linux servers.

Connect: ssh user@192.168.1.10   (custom port: ssh -p 2222 user@host)
First connect asks to trust host key fingerprint: verify it matches server.

Key login (better than password):
 ssh-keygen -t ed25519
 ssh-copy-id user@host
 Now login uses your private key. Protect it with passphrase, chmod 600.

Copy files:
 scp file.txt user@host:/home/user/
 rsync -av folder/ user@host:/backup/

Port forwarding (access remote service locally):
 ssh -L 8080:localhost:80 user@host
 Then open http://localhost:8080

Config shortcut (~/.ssh/config):
 Host myserver
   HostName 192.168.1.10
   User alice
   Port 2222
 Then just: ssh myserver

Server hardening: key-only login, disable root login, fail2ban, ufw allow ssh, keep updated.

From Android: Termux ssh, XENO Terminal, or JuiceSSH app. Your phone becomes a server remote control.
""".trimIndent()),
    )
}
