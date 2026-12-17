#!/usr/bin/env python3
# Generates Tools.kt from curated real Linux tool lists.
# Entry format: name|package|description|basic usage|keywords
# package "-" = usually preinstalled (coreutils/builtin). "pip:x" / "npm:x" / "gem:x" = language package.
CATS = {}
def C(name, items): CATS[name] = [i.strip() for i in items.strip().splitlines() if i.strip()]

C("Linux Basics", """
ls|-|List directory contents|ls -la|list files directory
cd|-|Change the current directory|cd /home|change directory navigate
pwd|-|Print current working directory|pwd|where am i path
echo|-|Print text to the terminal|echo hello|print text output
cat|-|Show file contents|cat file.txt|read file view
man|man-db|Read manual pages for commands|man ls|manual help documentation
info|info|Read GNU info documentation|info coreutils|documentation help
help|-|Show shell builtin help|help cd|builtin help bash
history|-|Show command history|history|past commands bash
clear|-|Clear the terminal screen|clear|clean screen
whoami|-|Print current username|whoami|user identity
id|-|Print user and group IDs|id|uid gid groups
uname|-|Print system and kernel information|uname -a|kernel version system
hostname|-|Show or set system hostname|hostname|computer name
date|-|Show or set date and time|date|time clock
cal|ncal|Show a calendar|cal|calendar month
uptime|-|Show how long system has been running|uptime|boot time load
env|-|Print environment variables|env|environment variables
export|-|Set an environment variable|export EDITOR=nano|variable environment
alias|-|Create command shortcuts|alias ll='ls -la'|shortcut bash
which|-|Find where a command is located|which python3|path locate command
type|-|Show how shell interprets a command|type ls|builtin alias path
exit|-|Exit the shell|exit|quit logout
sudo|sudo|Run a command as root|sudo apt update|root admin permission
su|-|Switch to another user|su -|root switch user
passwd|-|Change user password|passwd|password user
exit codes|-|Check last command exit status|echo $?|status success error
tee|-|Write output to file and screen|ls | tee list.txt|save output pipe
xargs|-|Build commands from standard input|find . -name '*.log' | xargs ls -l|pipe arguments
basename|-|Strip directory from a path|basename /a/b/file.txt|filename path
dirname|-|Strip filename from a path|dirname /a/b/file.txt|directory path
""")

C("Terminal Commands", """
grep|-|Search text patterns in files|grep -r "error" /var/log|search text pattern
sed|-|Stream editor for text replacement|sed 's/old/new/g' file.txt|replace edit text
awk|gawk|Pattern scanning and text processing|awk '{print $1}' file.txt|columns text processing
cut|-|Cut out fields from lines|cut -d: -f1 /etc/passwd|fields columns
sort|-|Sort lines of text|sort names.txt|order alphabetical
uniq|-|Report or filter repeated lines|sort file.txt | uniq -c|duplicate count
wc|-|Count lines words and bytes|wc -l file.txt|count lines
head|-|Show first lines of a file|head -n 20 file.txt|first lines
tail|-|Show last lines, follow logs|tail -f /var/log/syslog|last lines follow log
less|less|View files page by page|less file.txt|pager view scroll
more|-|View files page by page|more file.txt|pager view
diff|-|Compare files line by line|diff old.txt new.txt|compare changes
cmp|-|Compare two files byte by byte|cmp a.bin b.bin|compare binary
tr|-|Translate or delete characters|echo abc | tr a-z A-Z|uppercase convert
rev|-|Reverse lines character by character|echo abc | rev|reverse text
tac|-|Print lines in reverse order|tac file.txt|reverse lines
nl|-|Number lines of files|nl file.txt|line numbers
fold|-|Wrap long lines|fold -w 60 file.txt|wrap text
expand|-|Convert tabs to spaces|expand file.txt|tabs spaces
paste|-|Merge lines of files side by side|paste a.txt b.txt|merge columns
join|-|Join lines on a common field|join a.txt b.txt|merge database
comm|-|Compare two sorted files|comm a.txt b.txt|common lines
shuf|-|Shuffle lines randomly|shuf names.txt|random shuffle
seq|-|Print a sequence of numbers|seq 1 10|numbers sequence
printf|-|Format and print data|printf hello|format print
bc|bc|Command line calculator|echo "2+3" | bc|calculator math
expr|-|Evaluate expressions|expr 2 + 3|math expression
watch|-|Run a command repeatedly|watch -n 2 df -h|repeat monitor
timeout|-|Run command with time limit|timeout 5 ping 1.1.1.1|limit time
nohup|-|Run command immune to hangups|nohup ./script.sh &|background survive
screen|screen|Terminal multiplexer sessions|screen -S work|session detach
tmux|tmux|Terminal multiplexer|tmux new -s work|session panes detach
script|-|Record terminal session|script session.log|record terminal
reset|-|Reset terminal settings|reset|fix terminal
stty|-|Change terminal line settings|stty -a|terminal settings
""")

C("Package Management", """
apt|apt|Debian/Ubuntu package manager|sudo apt update|install debian ubuntu packages
apt-get|apt|Classic Debian package tool|sudo apt-get install curl|install debian
apt-cache|apt|Search package information|apt-cache search editor|search packages
dpkg|dpkg|Debian package installer low level|dpkg -l|deb packages list
aptitude|aptitude|Text interface package manager|sudo aptitude|packages debian ui
synaptic|synaptic|Graphical package manager|synaptic|gui packages debian
dnf|dnf|Fedora/RHEL package manager|sudo dnf install curl|fedora redhat install
yum|yum|Older RHEL package manager|sudo yum install curl|centos redhat
rpm|rpm|RPM package tool|rpm -qa|rpm packages list
pacman|pacman|Arch Linux package manager|sudo pacman -Syu|arch install update
yay|yay|AUR helper for Arch|yay -S package|arch aur
zypper|zypper|openSUSE package manager|sudo zypper install curl|suse install
apk|apk-tools|Alpine Linux package manager|apk add curl|alpine install xeno terminal
pkg|-|Termux package manager|pkg install python|termux android install
snap|snapd|Snap package system|snap install hello|snap ubuntu
flatpak|flatpak|Flatpak app distribution|flatpak install flathub org.mozilla.firefox|apps sandbox
pip|python3-pip|Python package installer|pip install requests|python packages
pipx|pipx|Install Python apps isolated|pipx install black|python apps
npm|npm|Node.js package manager|npm install express|node javascript packages
yarn|yarn|JavaScript package manager|yarn add express|node packages
pnpm|pnpm|Fast Node package manager|pnpm add express|node packages
gem|ruby|Ruby package manager|gem install bundler|ruby gems
cargo|-|Rust package manager|cargo install ripgrep|rust crates
go install|golang|Install Go programs|go install github.com/x/y@latest|golang tools
conda|-|Anaconda package manager|conda install numpy|python data science
mamba|-|Fast conda replacement|mamba install numpy|python packages
brew|-|Homebrew package manager|brew install wget|mac linux packages
nix|nix|Nix package manager|nix-env -iA nixpkgs.hello|reproducible packages
guix|guix|GNU Guix package manager|guix install hello|gnu packages
emerge|-|Gentoo package manager|sudo emerge curl|gentoo source
xbps-install|xbps|Void Linux package manager|sudo xbps-install curl|void linux
eopkg|eopkg|Solus package manager|sudo eopkg install curl|solus
swupd|swupd|Clear Linux updater|sudo swupd update|clear linux
""")

C("Networking", """
ping|iputils-ping|Test reachability of a host|ping -c 4 1.1.1.1|network test latency icmp
curl|curl|Transfer data from URLs|curl https://example.com|http download api
wget|wget|Download files from web|wget https://example.com/file.zip|download http
ssh|openssh-client|Secure remote login|ssh user@192.168.1.10|remote login secure shell
scp|openssh-client|Secure copy over SSH|scp file.txt user@host:/tmp/|copy remote ssh
sftp|openssh-client|Secure file transfer|sftp user@host|ftp secure transfer
rsync|rsync|Fast incremental file sync|rsync -av src/ dst/|sync backup copy
ftp|ftp|File transfer protocol client|ftp ftp.example.com|transfer files
telnet|telnet|Telnet client for ports|telnet 192.168.1.1 80|port test connect
nc|netcat-openbsd|Netcat network Swiss army|nc -vz 192.168.1.1 80|port connect listen
netcat|netcat-traditional|Read/write network connections|nc -l 4444|listen port
socat|socat|Multipurpose network relay|socat TCP-LISTEN:8080,fork TCP:127.0.0.1:80|relay proxy
ip|iproute2|Show/manipulate network interfaces|ip a|address interface route
ifconfig|net-tools|Legacy interface configuration|ifconfig|address interface old
route|net-tools|Show routing table|route -n|gateway routing
ss|iproute2|Socket statistics|ss -tuln|ports listening sockets
netstat|net-tools|Network statistics legacy|netstat -tuln|ports connections
dig|dnsutils|DNS lookup tool|dig example.com|dns lookup records
nslookup|dnsutils|Query DNS servers|nslookup example.com|dns lookup
host|dnsutils|DNS lookup utility|host example.com|dns resolve
whois|whois|Domain registration lookup|whois example.com|domain owner
traceroute|traceroute|Trace route to host|traceroute 1.1.1.1|hops path network
mtr|mtr|Network diagnostic traceroute+ping|mtr 1.1.1.1|latency hops diagnose
arp|net-tools|Show ARP cache|arp -a|mac address cache
arping|iputils-arping|Ping via ARP|arping 192.168.1.1|arp mac
ethtool|ethtool|Ethernet device settings|ethtool eth0|nic speed duplex
iw|iw|Wireless device configuration|iw dev|wifi wireless
iwconfig|wireless-tools|Wireless interface config|iwconfig|wifi legacy
nmcli|network-manager|NetworkManager CLI|nmcli device wifi list|wifi network manager
dhclient|isc-dhcp-client|DHCP client|sudo dhclient eth0|ip address dhcp
iptables|iptables|IPv4 packet filter firewall|sudo iptables -L|firewall rules
nft|nftables|nftables firewall|sudo nft list ruleset|firewall nftables
ufw|ufw|Uncomplicated firewall|sudo ufw status|firewall ubuntu
firewall-cmd|firewalld|firewalld control|firewall-cmd --list-all|firewall centos
tcpdump|tcpdump|Capture network packets|sudo tcpdump -i eth0|packets sniff capture
wireshark|wireshark|Graphical packet analyzer|wireshark|packets capture gui
tshark|tshark|Terminal Wireshark|tshark -i eth0|packets capture cli
iftop|iftop|Bandwidth usage by connection|sudo iftop|bandwidth monitor
nload|nload|Network traffic monitor|nload|bandwidth graph
bmon|bmon|Bandwidth monitor|bmon|traffic monitor
speedtest-cli|speedtest-cli|Internet speed test|speedtest-cli|speed download upload
iperf3|iperf3|Network throughput test|iperf3 -c 192.168.1.10|bandwidth test speed
nmap|nmap|Network discovery and port scanner|nmap -sV 192.168.1.1|scan ports network discovery
masscan|masscan|Fast port scanner|masscan 192.168.1.0/24 -p80|scan fast ports
zmap|zmap|Internet-wide scanner|zmap -p 80 192.168.1.0/24|scan internet
hping3|hping3|Packet crafting tool|hping3 -S 192.168.1.1 -p 80|packets ping tcp
""")

C("Network Diagnostics", """
ping6|iputils-ping|IPv6 ping|ping6 ::1|ipv6 test
pathping|-|Route latency analysis concept|mtr 1.1.1.1|route latency
tracepath|iputils-tracepath|Trace path with MTU|tracepath 1.1.1.1|mtu route
fping|fping|Ping many hosts fast|fping 192.168.1.1 192.168.1.2|multiple ping
nping|nmap|Network packet generation|nping --tcp -p 80 192.168.1.1|probe packets
arp-scan|arp-scan|ARP scan local network|sudo arp-scan --localnet|discover lan devices
netdiscover|netdiscover|Discover LAN hosts ARP|sudo netdiscover|lan discovery
nbtscan|nbtscan|NetBIOS name scan|nbtscan 192.168.1.0/24|netbios windows
enum4linux|enum4linux|SMB enumeration|enum4linux 192.168.1.10|smb samba shares
smbclient|smbclient|SMB/CIFS client|smbclient -L 192.168.1.10|windows shares samba
showmount|nfs-common|Show NFS exports|showmount -e 192.168.1.10|nfs shares
snmpwalk|snmp|Walk SNMP tree|snmpwalk -v2c -c public 192.168.1.1|snmp network devices
snmpget|snmp|Get SNMP value|snmpget -v2c -c public 192.168.1.1 sysDescr.0|snmp query
ldns-drill|ldnsutils|DNS drill lookup|drill example.com|dnssec dns
kdig|knot-dnsutils|DNS lookup Knot|kdig example.com|dns query
delv|bind9-dnsutils|DNSSEC validation lookup|delv example.com|dnssec
getent|-|Get entries from name databases|getent hosts example.com|hosts resolve
resolvectl|systemd|DNS resolver control|resolvectl status|dns systemd
networkctl|systemd|Network link status|networkctl status|interfaces systemd
bridge|iproute2|Bridge device management|bridge link|bridge network
tc|iproute2|Traffic control QoS|tc qdisc show|bandwidth shaping qos
conntrack|conntrack|Connection tracking table|sudo conntrack -L|nat connections firewall
lsns|-|List namespaces|lsns|namespaces containers
nsenter|-|Enter another namespace|sudo nsenter -t 1 -n ip a|namespace container
sethostname|-|Set hostname via hostnamectl|hostnamectl set-hostname xeno|hostname change
hostnamectl|systemd|Control hostname|hostnamectl|hostname system
timedatectl|systemd|Control time and NTP|timedatectl|time ntp sync
chronyc|chrony|Chrony NTP client|chronyc tracking|ntp time sync
ntpq|ntp|NTP query program|ntpq -p|ntp servers
vnstat|vnstat|Network traffic logger|vnstat|bandwidth usage history
darkstat|darkstat|Network traffic analyzer web|sudo darkstat -i eth0|traffic stats web
ntopng|ntopng|Network traffic monitor web|sudo ntopng|traffic monitor web
bandwhich|bandwhich|Bandwidth by process|sudo bandwhich|process bandwidth
nethogs|nethogs|Bandwidth by process|sudo nethogs|process traffic
slurm|slurm|Network load monitor|slurm -i eth0|traffic graph
cbm|cbm|Color bandwidth meter|cbm|bandwidth meter
iptraf-ng|iptraf-ng|IP traffic monitor|sudo iptraf-ng|traffic monitor
pktstat|pktstat|Packet statistics by flow|sudo pktstat -i eth0|flows packets
""")

C("Cybersecurity", """
openssl|openssl|Crypto toolkit certificates|openssl version|ssl tls certificates encryption
gpg|gnupg|Encrypt and sign data|gpg --gen-key|encryption keys signing pgp
ssh-keygen|openssh-client|Generate SSH keys|ssh-keygen -t ed25519|ssh keys generate
fail2ban|fail2ban|Ban brute force IPs|sudo fail2ban-client status|brute force protection ssh
clamav|clamav|Antivirus scanner|clamscan -r /home|virus malware scan
rkhunter|rkhunter|Rootkit hunter|rkhunter --check|rootkit scan
chkrootkit|chkrootkit|Rootkit checker|sudo chkrootkit|rootkit scan
lynis|lynis|Security auditing tool|lynis audit system|audit hardening
aide|aide|File integrity checker|sudo aide --check|integrity files
tripwire|tripwire|File integrity monitoring|sudo tripwire --check|integrity monitor
ossec|-|Host intrusion detection|ossec-control status|hids ids monitoring
suricata|suricata|Network IDS/IPS|suricata -c /etc/suricata/suricata.yaml -i eth0|ids ips network
snort|snort|Network intrusion detection|snort -v -i eth0|ids packets
zeek|zeek|Network security monitor|zeek -i eth0|network monitoring logs
wazuh|-|Security monitoring platform|wazuh-control status|siem monitoring
auditd|auditd|Linux audit daemon|sudo ausearch -m USER_LOGIN|audit logs security
ausearch|auditd|Search audit logs|ausearch -k mykey|audit search
aureport|auditd|Audit reports|aureport --summary|audit report
apparmor|apparmor|Mandatory access control|sudo aa-status|mac security profiles
selinux|selinux-utils|SELinux status tools|sestatus|mac security policy
getenforce|selinux-utils|SELinux mode|getenforce|selinux enforcing
setenforce|selinux-utils|Set SELinux mode|sudo setenforce 1|selinux mode
firejail|firejail|Sandbox applications|firejail firefox|sandbox isolation
bubblewrap|bubblewrap|Unprivileged sandbox|bwrap --ro-bind / / bash|sandbox container
pass|pass|Password manager unix|pass init keyid|passwords gpg store
keepassxc|keepassxc|Password manager GUI|keepassxc|passwords vault
bitwarden|-|Password manager CLI|bw login|passwords vault
age|age|Modern file encryption|age -r key -o file.age file.txt|encryption files
minisign|minisign|File signing tool|minisign -G|signing verify
hashcat|hashcat|Password hash recovery audit|hashcat -m 0 hash.txt wordlist.txt|hash password audit own
john|john|Password hash auditor|john hashes.txt|hash password audit own
hydra|hydra|Login brute force tester authorized|hydra -l admin -P pass.txt ssh://192.168.1.10|login test authorized
medusa|medusa|Parallel login auditor|medusa -h 192.168.1.10 -u admin -P pass.txt -M ssh|login audit authorized
ncrack|ncrack|Network authentication cracker|ncrack -p 22 192.168.1.10|login audit authorized
aircrack-ng|aircrack-ng|WiFi security auditing own network|aircrack-ng capture.cap|wifi audit own network
reaver|reaver|WPS auditing own router|reaver -i wlan0mon -b AA:BB:CC:DD:EE:FF|wps wifi own
kismet|kismet|Wireless network detector|kismet|wifi detection monitor
bettercap|bettercap|Network attack/defense framework authorized|bettercap -iface eth0|network audit authorized
ettercap|ettercap-text-only|LAN man-in-middle tester authorized|ettercap -T -i eth0|lan audit authorized
mitmproxy|mitmproxy|Intercepting HTTP proxy own traffic|mitmproxy|proxy http debug own
burpsuite|-|Web security testing proxy|burpsuite|web proxy testing authorized
owasp-zap|zaproxy|Web app security scanner|zap.sh|web scan authorized
nikto|nikto|Web server scanner|nikto -h http://192.168.1.10|web server scan authorized
sqlmap|sqlmap|SQL injection tester authorized|sqlmap -u "http://site/page?id=1" --batch|sqli test authorized
wpscan|wpscan|WordPress security scanner|wpscan --url http://site|wordpress scan authorized
gobuster|gobuster|Directory/DNS brute forcer authorized|gobuster dir -u http://site -w wordlist.txt|directories fuzz authorized
dirb|dirb|Web content scanner|dirb http://site|directories web authorized
ffuf|ffuf|Fast web fuzzer authorized|ffuf -u http://site/FUZZ -w wordlist.txt|fuzz web authorized
wfuzz|wfuzz|Web application fuzzer|wfuzz -w wordlist.txt http://site/FUZZ|fuzz web authorized
nuclei|nuclei|Vulnerability scanner templates|nuclei -u http://site|vuln scan authorized
openvas|-|Vulnerability scanner|gvm-check-setup|vuln scan authorized
metasploit|metasploit-framework|Penetration testing framework authorized|msfconsole|pentest framework authorized lab
searchsploit|exploitdb|Search Exploit-DB|searchsploit apache|exploits database research
""")

C("Ethical Hacking", """
msfconsole|metasploit-framework|Metasploit console authorized lab|msfconsole|pentest lab authorized
msfvenom|metasploit-framework|Payload generator lab only|msfvenom -l payloads|payload lab authorized
beef|beef-xss|Browser exploitation framework lab|beef-xss|browser lab authorized
setoolkit|set|Social engineering toolkit lab|setoolkit|social lab authorized awareness
maltego|-|Link analysis OSINT|maltego|osint graph investigation
theharvester|theharvester|OSINT email/domain gather|theHarvester -d example.com -b all|osint emails authorized
recon-ng|recon-ng|Web reconnaissance framework|recon-ng|osint recon authorized
amass|amass|Subdomain enumeration|amass enum -d example.com|subdomains osint authorized
sublist3r|sublist3r|Subdomain finder|sublist3r -d example.com|subdomains authorized
assetfinder|-|Find domains/subdomains|assetfinder example.com|subdomains osint
httprobe|-|Probe HTTP servers|cat domains.txt | httprobe|http probe recon
waybackurls|-|Fetch Wayback URLs|waybackurls example.com|urls archive recon
gau|-|Get all URLs|gau example.com|urls recon
katana|katana|Web crawler recon|katana -u http://site|crawler recon authorized
hakrawler|-|Web crawler|echo http://site | hakrawler|crawler recon
dnsrecon|dnsrecon|DNS enumeration|dnsrecon -d example.com|dns recon authorized
fierce|fierce|DNS reconnaissance|fierce --domain example.com|dns recon
dnsenum|dnsenum|DNS enumeration|dnsenum example.com|dns recon
whois|whois|Domain OSINT|whois example.com|domain osint
shodan|pip:shodan|Shodan search CLI|shodan search apache|internet devices osint
censys|pip:censys|Censys search CLI|censys search "services.service_name: HTTP"|internet scan osint
sherlock|pip:sherlock-project|Username OSINT search|sherlock username|username osint
maigret|pip:maigret|Username dossier OSINT|maigret username|username osint
holehe|pip:holehe|Email account checker OSINT|holehe email@example.com|email osint
exiftool|libimage-exiftool-perl|Read/write file metadata|exiftool photo.jpg|metadata exif osint
steghide|steghide|Hide data in images lab|steghide embed -cf image.jpg -ef secret.txt|steganography lab
binwalk|binwalk|Firmware analysis|binwalk firmware.bin|firmware extract analysis
foremost|foremost|File carving recovery|foremost -i disk.img|carving recovery forensics
volatility3|pip:volatility3|Memory forensics|vol -f mem.raw windows.info|memory forensics
autopsy|autopsy|Digital forensics platform|autopsy|forensics gui disk
sleuthkit|sleuthkit|Forensic disk tools|fls disk.img|forensics filesystem
ddrescue|gddrescue|Data recovery copying|ddrescue /dev/sda image.img log.txt|recovery disk clone
testdisk|testdisk|Partition recovery|testdisk|recovery partition
photorec|testdisk|File recovery|photorec|recovery photos files
wireshark|wireshark|Packet analysis|wireshark|packets forensics
tcpdump|tcpdump|Packet capture|sudo tcpdump -w cap.pcap|packets capture
airmon-ng|aircrack-ng|WiFi monitor mode own adapter|sudo airmon-ng start wlan0|wifi monitor own
airodump-ng|aircrack-ng|WiFi capture own network|sudo airodump-ng wlan0mon|wifi capture own
wifite|wifite|Automated WiFi audit own network|sudo wifite|wifi audit own
fluxion|-|WiFi audit lab|fluxion|wifi lab authorized
evilginx|-|Phishing simulation lab only|evilginx2|phishing awareness lab
gophish|-|Phishing simulation for training|gophish|phishing training authorized
king-phisher|-|Phishing campaign toolkit training|king-phisher|phishing training
responder|responder|LLMNR/NBT-NS poisoner lab|responder -I eth0|windows auth lab authorized
impacket|pip:impacket|Network protocol toolkit lab|impacket-smbclient user@host|windows protocols lab
crackmapexec|-|Windows/AD audit tool lab|crackmapexec smb 192.168.1.0/24|active directory lab
bloodhound|bloodhound|AD attack path analysis lab|bloodhound|active directory graph lab
mimikatz|-|Windows credential tool lab only|mimikatz|windows credentials lab
linpeas|-|Linux privilege escalation audit own system|./linpeas.sh|privesc audit own
winpeas|-|Windows privilege escalation audit|winpeas.exe|privesc audit own
pspy|-|Process snooping audit own system|./pspy64|processes audit own
""")

C("Web Security", """
curl|curl|Test HTTP requests|curl -I https://example.com|http headers test
httpie|httpie|Friendly HTTP client|http GET example.com|http api client
wget|wget|Download web files|wget -r https://example.com|download site mirror
nikto|nikto|Web server scanner authorized|nikto -h http://192.168.1.10|web scan authorized
nmap|nmap|Port/service scan authorized|nmap -sV --script http-title 192.168.1.10|web ports scan
whatweb|whatweb|Identify web technologies|whatweb example.com|fingerprint website
wafw00f|wafw00f|Detect web application firewall|wafw00f example.com|waf detect
sslscan|sslscan|SSL/TLS configuration scan|sslscan example.com|tls ssl audit
testssl|testssl.sh|TLS testing tool|testssl.sh example.com|tls ssl test
sslyze|pip:sslyze|TLS scanner|sslyze example.com|tls scan
dirsearch|dirsearch|Web path scanner authorized|dirsearch -u http://site|directories scan authorized
gobuster|gobuster|Directory brute force authorized|gobuster dir -u http://site -w list.txt|directories authorized
ffuf|ffuf|Web fuzzer authorized|ffuf -u http://site/FUZZ -w list.txt|fuzz authorized
feroxbuster|feroxbuster|Recursive content discovery|feroxbuster -u http://site|directories recursive authorized
arjun|pip:arjun|HTTP parameter discovery|arjun -u http://site/page|parameters discovery authorized
paramspider|pip:paramspider|Parameter mining|paramspider -d example.com|parameters urls
dalfox|dalfox|XSS scanner authorized|dalfox url http://site/?q=test|xss test authorized
xsstrike|-|XSS detection suite authorized|python3 xsstrike.py -u http://site/?q=test|xss authorized
commix|commix|Command injection tester authorized|commix --url="http://site/?id=1"|command injection authorized
sqlmap|sqlmap|SQL injection tester authorized|sqlmap -u "http://site/?id=1" --dbs|sqli authorized
nosqlmap|-|NoSQL injection tester|python nosqlmap.py|nosql injection authorized
tplmap|-|Template injection tester|python tplmap.py -u http://site/?name=test|ssti authorized
jwt-tool|-|JWT testing tool|python3 jwt_tool.py token|jwt token audit own
hashid|hashid|Identify hash types|hashid 5d41402abc4b2a76b9719d911017c592|hash identify
name-that-hash|pip:name-that-hash|Hash identification|nth --text hash|hash identify
cewl|cewl|Custom wordlist from website|cewl http://site -w words.txt|wordlist website authorized
crunch|crunch|Wordlist generator|crunch 4 6 abc123|wordlist generate
cupp|-|Password profiler own data|python3 cupp.py -i|password profile awareness
wpscan|wpscan|WordPress scanner authorized|wpscan --url http://site --enumerate u|wordpress authorized
joomscan|joomscan|Joomla scanner authorized|joomscan -u http://site|joomla authorized
droopescan|pip:droopescan|CMS scanner|droopescan scan wordpress -u http://site|cms scan authorized
cmsmap|-|CMS scanner|cmsmap http://site|cms scan authorized
skipfish|skipfish|Web app security scanner|skipfish -o out http://site|web scan authorized
wapiti|wapiti|Web vulnerability scanner|wapiti -u http://site|web vuln authorized
arachni|-|Web security scanner|arachni http://site|web scan authorized
vega|-|Web security scanner GUI|vega|web scan gui
zaproxy|zaproxy|OWASP ZAP scanner|zap.sh -cmd -quickurl http://site|owasp zap authorized
burpsuite|-|Intercepting proxy testing|burpsuite|proxy web testing authorized
mitmproxy|mitmproxy|HTTP proxy debugging own traffic|mitmproxy|proxy debug own
bettercap|bettercap|Network framework authorized|bettercap -iface eth0|network authorized
responder|responder|Auth poisoning lab|responder -I eth0|lab authorized
eyewitness|eyewitness|Screenshot web services|eyewitness --web -f urls.txt|screenshots recon
aquatone|-|Visual web recon|cat hosts.txt | aquatone|screenshots recon
gowitness|gowitness|Web screenshot tool|gowitness scan single -u http://site|screenshot recon
httpx|httpx|HTTP probing toolkit|httpx -l hosts.txt|http probe recon
naabu|naabu|Fast port scanner|naabu -host example.com|ports scan authorized
subfinder|subfinder|Subdomain discovery|subfinder -d example.com|subdomains recon
dnsx|dnsx|DNS toolkit|dnsx -l domains.txt|dns resolve recon
tlsx|tlsx|TLS data collection|tlsx -u example.com|tls recon
katana|katana|Web crawler|katana -u http://site|crawler recon authorized
nuclei|nuclei|Template vuln scanner|nuclei -u http://site|vuln templates authorized
""")

C("Penetration Testing", """
nmap|nmap|Discovery and scanning|nmap -A 192.168.1.10|scan pentest authorized
masscan|masscan|Fast scanning|masscan 192.168.1.0/24 -p1-1000|scan fast authorized
rustscan|rustscan|Fast port scanner|rustscan -a 192.168.1.10|ports fast authorized
metasploit|metasploit-framework|Exploitation framework lab|msfconsole|pentest lab authorized
searchsploit|exploitdb|Exploit database search|searchsploit openssh|exploits research
routersploit|-|Router exploitation framework lab|rsf.py|routers lab authorized
snmp-check|snmp-check|SNMP enumeration|snmp-check 192.168.1.1|snmp enum authorized
onesixtyone|onesixtyone|SNMP scanner|onesixtyone 192.168.1.1|snmp scan
smtp-user-enum|smtp-user-enum|SMTP user enumeration|smtp-user-enum -M VRFY -u admin -t 192.168.1.10|smtp users authorized
dnsrecon|dnsrecon|DNS enumeration|dnsrecon -d example.com|dns enum authorized
enum4linux-ng|pip:enum4linux-ng|SMB enumeration|enum4linux-ng 192.168.1.10|smb enum authorized
smbmap|smbmap|SMB share enumeration|smbmap -H 192.168.1.10|smb shares authorized
ldapsearch|ldap-utils|LDAP directory search|ldapsearch -x -H ldap://192.168.1.10|ldap directory authorized
kerbrute|-|Kerberos user enumeration lab|kerbrute userenum -d domain.local users.txt|kerberos lab
impacket|pip:impacket|Protocol toolkit lab|impacket-psexec user@host|windows lab authorized
evil-winrm|gem:evil-winrm|WinRM shell lab|evil-winrm -i 192.168.1.10 -u user -p pass|windows remote lab
chisel|chisel|TCP tunneling over HTTP|chisel server -p 8080 --reverse|tunnel pivot lab
ligolo-ng|-|Tunneling pivot tool|ligolo-proxy|pivot tunnel lab
proxychains|proxychains4|Proxy chain tool|proxychains nmap -sT 192.168.1.10|proxy socks pivot
socat|socat|Relay connections|socat TCP-LISTEN:4444,fork TCP:127.0.0.1:22|relay pivot
sshuttle|sshuttle|VPN over SSH|sshuttle -r user@host 192.168.1.0/24|vpn ssh pivot own
iodine|iodine|DNS tunneling own server|iodine -f 192.168.1.10 tunnel.example.com|dns tunnel own
dnscat2|-|DNS command channel lab|dnscat2 --dns server=1.2.3.4|dns lab authorized
ptunnel|ptunnel|ICMP tunnel own|ptunnel -p host -lp 8000 -da host -dp 22|icmp tunnel own
revshells|-|Reverse shell reference|nc -lvnp 4444|listener lab authorized
pwncat|pip:pwncat-cs|Post-exploitation shell lab|pwncat-cs -l 4444|shell lab authorized
sliver|-|C2 framework lab|sliver-server|c2 lab authorized
havoc|-|C2 framework lab|havoc|c2 lab authorized
mythic|-|C2 framework lab|mythic-cli start|c2 lab authorized
cobaltstrike|-|Commercial red team platform|cobaltstrike|red team licensed
bloodhound|bloodhound|AD path analysis|bloodhound|active directory lab
sharphound|-|AD collector lab|SharpHound.exe -c All|active directory lab
rubeus|-|Kerberos tool lab|Rubeus.exe kerberoast|kerberos lab
mimikatz|-|Credential tool lab|mimikatz|credentials lab windows
secretsdump|pip:impacket|Dump secrets lab|impacket-secretsdump user@host|credentials lab authorized
hashcat|hashcat|Hash auditing own hashes|hashcat -m 1000 hashes.txt rockyou.txt|hash audit own
john|john|Hash auditing|john --wordlist=rockyou.txt hashes.txt|hash audit own
hydra|hydra|Login auditing authorized|hydra -L users.txt -P pass.txt ssh://host|login audit authorized
medusa|medusa|Login auditing|medusa -h host -U users.txt -P pass.txt -M ssh|login audit authorized
patator|patator|Multi-purpose brute forcer authorized|patator ssh_login host=192.168.1.10 user=admin password=FILE0 0=pass.txt|login audit authorized
crowbar|crowbar|Brute forcing tool authorized|crowbar -b ssh -s 192.168.1.10/32 -u admin -C pass.txt|login audit authorized
ncrack|ncrack|Auth cracker authorized|ncrack -p 22 192.168.1.10|login audit authorized
aircrack-ng|aircrack-ng|WiFi audit own network|aircrack-ng -w rockyou.txt cap.cap|wifi own audit
wifite|wifite|WiFi audit automation own|sudo wifite|wifi own
kismet|kismet|Wireless detection|kismet|wifi detect
bettercap|bettercap|Network audit framework|bettercap -iface wlan0|network audit authorized
ettercap|ettercap-text-only|LAN audit|ettercap -T -M arp /192.168.1.1// /192.168.1.10//|lan audit authorized
yersinia|yersinia|Layer2 protocol tester lab|yersinia -G|layer2 lab
scapy|python3-scapy|Packet crafting Python|scapy|packets python lab
hping3|hping3|Packet crafting|hping3 -S -p 80 host|packets lab
nemesis|nemesis|Packet injection|nemesis tcp -S 1.1.1.1 -D 2.2.2.2|packets lab
""")

C("Digital Forensics", """
autopsy|autopsy|Forensics platform|autopsy|disk forensics gui
sleuthkit|sleuthkit|Filesystem forensics|fls -r disk.img|filesystem analysis
tsk_recover|sleuthkit|Recover deleted files|tsk_recover disk.img out/|recovery deleted
icat|sleuthkit|Extract file by inode|icat disk.img 1234 > file|extract inode
mmls|sleuthkit|Partition layout|mmls disk.img|partitions layout
fsstat|sleuthkit|Filesystem statistics|fsstat disk.img|filesystem info
volatility3|pip:volatility3|Memory forensics|vol -f mem.raw windows.pslist|memory ram analysis
rekall|-|Memory forensics framework|rekall -f mem.raw|memory analysis
bulk_extractor|bulk-extractor|Extract emails/URLs from disk|bulk_extractor -o out disk.img|extract artifacts
foremost|foremost|File carving|foremost -i disk.img -o out|carving recovery
scalpel|scalpel|File carving|scalpel disk.img -o out|carving recovery
photorec|testdisk|File recovery|photorec disk.img|recovery files
testdisk|testdisk|Partition recovery|testdisk disk.img|partition recovery
dd|-|Copy/convert data imaging|dd if=/dev/sda of=disk.img bs=4M status=progress|imaging clone disk
dcfldd|dcfldd|Forensic dd with hashing|dcfldd if=/dev/sda of=disk.img hash=md5|imaging hash
dc3dd|dc3dd|Forensic imaging|dc3dd if=/dev/sda of=disk.img|imaging forensic
ewfacquire|ewf-tools|Expert Witness imaging|ewfacquire /dev/sda|imaging ewf
guymager|guymager|Forensic imager GUI|guymager|imaging gui
xmount|xmount|Mount disk images|xmount --in ewf disk.E01 /mnt|mount image
affuse|afflib-tools|Mount AFF images|affuse disk.aff /mnt|mount aff
exiftool|libimage-exiftool-perl|Metadata analysis|exiftool -a -G photo.jpg|metadata exif
strings|binutils|Extract printable strings|strings file.bin|strings binary analysis
hexdump|-|Hex dump files|hexdump -C file.bin | head|hex analysis
xxd|xxd|Hex dump / reverse|xxd file.bin|hex dump
od|-|Octal/hex dump|od -An -tx1 file.bin|hex dump
binwalk|binwalk|Firmware/bin analysis|binwalk -e firmware.bin|firmware extract
radare2|radare2|Reverse engineering framework|r2 binary|reverse engineering disassembly
ghidra|-|Reverse engineering suite|ghidra|reverse engineering decompile
cutter|cutter|Reverse engineering GUI|cutter|reverse gui rizin
rizin|rizin|Reverse engineering framework|rizin binary|reverse disassembly
objdump|binutils|Disassemble objects|objdump -d binary|disassembly elf
readelf|binutils|ELF file information|readelf -a binary|elf headers
nm|binutils|List symbols|nm binary|symbols elf
ltrace|ltrace|Library call trace|ltrace ./program|library calls debug
strace|strace|System call trace|strace ./program|syscalls debug
ldd|-|Shared library dependencies|ldd /bin/ls|libraries dependencies
file|file|Identify file type|file unknown.bin|file type magic
md5sum|-|MD5 hash|md5sum file.txt|hash integrity
sha256sum|-|SHA256 hash|sha256sum file.txt|hash integrity
hashdeep|hashdeep|Recursive hashing|hashdeep -r /evidence|hash audit files
ssdeep|ssdeep|Fuzzy hashing|ssdeep file.bin|fuzzy hash similarity
yara|yara|Malware pattern matching|yara rules.yar file.bin|malware rules scan
clamav|clamav|Malware scanner|clamscan file.bin|virus scan
capa|-|Malware capability detection|capa malware.exe|malware analysis
floss|-|Obfuscated strings extractor|floss malware.exe|strings malware
pefile|pip:pefile|PE file analysis python|python3 -c "import pefile"|pe windows analysis
oletools|pip:oletools|Office document analysis|olevba document.docm|macro office analysis
pdfid|-|PDF analysis|pdfid.py file.pdf|pdf analysis
pdf-parser|-|PDF structure parser|pdf-parser.py file.pdf|pdf analysis
regripper|regripper|Windows registry forensics|rip.pl -r NTUSER.DAT -f ntuser|registry windows
log2timeline|-|Plaso timeline creation|log2timeline.py timeline.plaso disk.img|timeline forensics
psort|-|Plaso timeline sorting|psort.py -o dynamic timeline.plaso|timeline sort
hayabusa|-|Windows event log forensics|hayabusa csv-timeline -d logs|event logs windows
chainsaw|-|Windows event log hunting|chainsaw hunt logs -s sigma|event logs hunting
""")

C("Programming", """
gcc|gcc|C compiler|gcc main.c -o main|c compile
g++|g++|C++ compiler|g++ main.cpp -o main|cpp compile
clang|clang|C/C++ compiler LLVM|clang main.c -o main|c compile llvm
make|make|Build automation|make|build compile project
cmake|cmake|Build system generator|cmake -B build|build cpp project
ninja|ninja-build|Fast build system|ninja -C build|build fast
meson|meson|Build system|meson setup build|build project
autoconf|autoconf|Generate configure scripts|autoconf|build gnu
automake|automake|Generate Makefiles|automake|build gnu
gdb|gdb|GNU debugger|gdb ./program|debug c crash
lldb|lldb|LLVM debugger|lldb ./program|debug llvm
valgrind|valgrind|Memory error detector|valgrind ./program|memory leaks debug
strace|strace|Syscall tracer|strace ./program|syscalls debug
ltrace|ltrace|Library call tracer|ltrace ./program|library debug
python3|python3|Python interpreter|python3 script.py|python programming
pip|python3-pip|Python packages|pip install requests|python install
node|nodejs|JavaScript runtime|node app.js|javascript runtime
npm|npm|Node packages|npm install|node packages
deno|-|JavaScript/TypeScript runtime|deno run app.ts|javascript typescript
bun|-|Fast JS runtime|bun run app.js|javascript runtime fast
java|default-jdk|Java runtime/compiler|java Main.java|java programming
javac|default-jdk|Java compiler|javac Main.java|java compile
kotlin|kotlin|Kotlin compiler|kotlinc Main.kt -include-runtime -d main.jar|kotlin android
scala|scala|Scala language|scala Main.scala|scala jvm
groovy|groovy|Groovy language|groovy script.groovy|groovy jvm
go|golang|Go language|go run main.go|golang programming
rustc|rustc|Rust compiler|rustc main.rs|rust compile
cargo|cargo|Rust build/packages|cargo build|rust project
ruby|ruby|Ruby interpreter|ruby script.rb|ruby programming
php|php|PHP interpreter|php script.php|php web
perl|perl|Perl interpreter|perl script.pl|perl scripting
lua|lua5.4|Lua interpreter|lua script.lua|lua scripting
r|r-base|R statistics language|Rscript script.R|r statistics data
julia|julia|Julia language|julia script.jl|julia scientific
haskell|ghc|Haskell compiler|ghc Main.hs|haskell functional
ocaml|ocaml|OCaml language|ocaml script.ml|ocaml functional
erlang|erlang|Erlang language|erl|erlang telecom
elixir|elixir|Elixir language|elixir script.exs|elixir functional
dotnet|-|.NET SDK|dotnet run|csharp dotnet
mono|mono-devel|Mono .NET runtime|mono program.exe|csharp mono
swift|-|Swift compiler|swift main.swift|swift ios
dart|-|Dart language|dart run main.dart|dart flutter
flutter|-|Flutter SDK|flutter run|mobile apps dart
git|git|Version control|git status|version control repository
svn|subversion|Subversion VCS|svn checkout url|version control
hg|mercurial|Mercurial VCS|hg clone url|version control
vim|vim|Text editor|vim file.txt|editor terminal
nvim|neovim|Neovim editor|nvim file.txt|editor terminal modern
emacs|emacs|Emacs editor|emacs file.txt|editor lisp
nano|nano|Simple text editor|nano file.txt|editor beginner
code|-|VS Code editor|code .|editor gui vscode
""")

C("Python Tools", """
python3|python3|Python interpreter|python3 --version|python version
pip|python3-pip|Install Python packages|pip install flask|python packages
venv|python3-venv|Virtual environments|python3 -m venv venv|virtualenv isolation
virtualenv|virtualenv|Virtual environments|virtualenv venv|virtualenv
poetry|poetry|Dependency management|poetry install|python project dependencies
pipenv|pipenv|Pipenv workflow|pipenv install requests|python dependencies
conda|-|Conda environments|conda create -n env python=3.12|python environment data
jupyter|jupyter|Interactive notebooks|jupyter notebook|notebook data science
ipython|ipython|Interactive Python shell|ipython|python shell interactive
black|pip:black|Code formatter|black script.py|format python code
flake8|pip:flake8|Style checker|flake8 script.py|lint python
pylint|pip:pylint|Code analysis|pylint script.py|lint python quality
mypy|pip:mypy|Type checker|mypy script.py|types python
pytest|pip:pytest|Testing framework|pytest|tests python
unittest|-|Built-in testing|python3 -m unittest|tests python builtin
requests|pip:requests|HTTP library|python3 -c "import requests"|http api python
flask|pip:flask|Web framework|flask --app app run|web python server
django|pip:django|Web framework|django-admin startproject site|web python framework
fastapi|pip:fastapi|API framework|uvicorn main:app --reload|api python fast
uvicorn|pip:uvicorn|ASGI server|uvicorn main:app|server python api
gunicorn|pip:gunicorn|WSGI server|gunicorn app:app|server python web
numpy|pip:numpy|Numerical computing|python3 -c "import numpy"|arrays math data
pandas|pip:pandas|Data analysis|python3 -c "import pandas"|dataframe csv data
matplotlib|pip:matplotlib|Plotting library|python3 -c "import matplotlib"|charts graphs plot
scipy|pip:scipy|Scientific computing|python3 -c "import scipy"|science math
scikit-learn|pip:scikit-learn|Machine learning|python3 -c "import sklearn"|machine learning ai
tensorflow|pip:tensorflow|Deep learning|python3 -c "import tensorflow"|ai neural network
pytorch|pip:torch|Deep learning|python3 -c "import torch"|ai neural network
opencv|pip:opencv-python|Computer vision|python3 -c "import cv2"|vision images camera
pillow|pip:pillow|Image processing|python3 -c "from PIL import Image"|images resize
beautifulsoup|pip:beautifulsoup4|HTML parsing|python3 -c "from bs4 import BeautifulSoup"|scraping html parse
scrapy|pip:scrapy|Web scraping framework|scrapy startproject proj|scraping crawler
selenium|pip:selenium|Browser automation|python3 -c "from selenium import webdriver"|browser automation test
playwright|pip:playwright|Browser automation|playwright install|browser automation test
paramiko|pip:paramiko|SSH library|python3 -c "import paramiko"|ssh automation python
fabric|pip:fabric|SSH deployment|fab -H host deploy|deploy ssh automation
ansible|ansible|Automation platform|ansible all -m ping|automation servers config
celery|pip:celery|Task queue|celery -A app worker|tasks queue background
redis-py|pip:redis|Redis client|python3 -c "import redis"|redis cache python
sqlalchemy|pip:sqlalchemy|SQL toolkit ORM|python3 -c "import sqlalchemy"|database orm python
psycopg|pip:psycopg2-binary|PostgreSQL adapter|python3 -c "import psycopg2"|postgres database python
pymongo|pip:pymongo|MongoDB driver|python3 -c "import pymongo"|mongodb database python
cryptography|pip:cryptography|Crypto library|python3 -c "import cryptography"|encryption python
pycryptodome|pip:pycryptodome|Crypto toolkit|python3 -c "from Crypto.Cipher import AES"|encryption aes python
scapy|python3-scapy|Packet manipulation|scapy|packets network python
socket|-|Built-in networking|python3 -c "import socket"|network sockets builtin
http.server|-|Built-in web server|python3 -m http.server 8000|web server share files
pyinstaller|pip:pyinstaller|Package Python as executable|pyinstaller script.py|executable bundle python
nuitka|pip:nuitka|Python compiler|nuitka script.py|compile python executable
cython|pip:cython|C extensions for Python|cython module.pyx|compile python c
setuptools|pip:setuptools|Package building|python3 setup.py sdist|package python build
twine|pip:twine|Upload to PyPI|twine upload dist/*|pypi publish python
ruff|pip:ruff|Fast linter/formatter|ruff check .|lint format python fast
""")

C("Node.js Tools", """
node|nodejs|JavaScript runtime|node --version|javascript runtime version
npm|npm|Package manager|npm init -y|node packages project
npx|npm|Run package binaries|npx create-react-app app|run packages node
yarn|yarn|Package manager|yarn install|node packages
pnpm|pnpm|Package manager fast|pnpm install|node packages fast
nvm|-|Node version manager|nvm install 20|node versions manage
nodemon|npm:nodemon|Auto-restart server|nodemon app.js|restart dev server
pm2|npm:pm2|Process manager|pm2 start app.js|process production node
express|npm:express|Web framework|npm install express|web server node api
fastify|npm:fastify|Web framework fast|npm install fastify|web api node fast
nestjs|npm:@nestjs/cli|Backend framework|nest new project|backend typescript framework
next|npm:next|React framework|npx create-next-app app|react fullstack
react|npm:react|UI library|npm install react|frontend ui javascript
vue|npm:vue|UI framework|npm install vue|frontend framework
angular|npm:@angular/cli|Frontend framework|ng new app|frontend typescript
svelte|npm:svelte|UI compiler|svelte|frontend ui compiler
vite|npm:vite|Build tool dev server|npm create vite@latest app|frontend build dev
webpack|npm:webpack|Module bundler|npx webpack|bundle javascript build
babel|npm:@babel/core|JavaScript compiler|npx babel src -d lib|transpile javascript
typescript|npm:typescript|TypeScript compiler|npx tsc --init|typescript types compile
ts-node|npm:ts-node|Run TypeScript directly|npx ts-node app.ts|typescript run
eslint|npm:eslint|Linter|npx eslint .|lint javascript quality
prettier|npm:prettier|Code formatter|npx prettier --write .|format code
jest|npm:jest|Testing framework|npx jest|tests javascript
mocha|npm:mocha|Testing framework|npx mocha|tests javascript
cypress|npm:cypress|End-to-end testing|npx cypress open|tests browser e2e
playwright|npm:playwright|Browser testing|npx playwright test|tests browser automation
puppeteer|npm:puppeteer|Chrome automation|npm install puppeteer|browser chrome automation
axios|npm:axios|HTTP client|npm install axios|http api requests
socket.io|npm:socket.io|Realtime communication|npm install socket.io|websocket realtime chat
ws|npm:ws|WebSocket library|npm install ws|websocket server
mongoose|npm:mongoose|MongoDB ODM|npm install mongoose|mongodb database node
sequelize|npm:sequelize|SQL ORM|npm install sequelize|database orm sql
prisma|npm:prisma|Database ORM|npx prisma init|database orm typescript
typeorm|npm:typeorm|TypeScript ORM|npm install typeorm|database orm typescript
dotenv|npm:dotenv|Environment variables|npm install dotenv|env config secrets
jsonwebtoken|npm:jsonwebtoken|JWT auth|npm install jsonwebtoken|jwt authentication token
bcrypt|npm:bcrypt|Password hashing|npm install bcrypt|password hash security
passport|npm:passport|Authentication middleware|npm install passport|auth login node
cors|npm:cors|CORS middleware|npm install cors|cors api express
helmet|npm:helmet|Security headers|npm install helmet|security headers express
morgan|npm:morgan|HTTP logger|npm install morgan|logging http express
winston|npm:winston|Logging library|npm install winston|logging node
chalk|npm:chalk|Terminal colors|npm install chalk|colors terminal cli
commander|npm:commander|CLI framework|npm install commander|cli command line node
inquirer|npm:inquirer|Interactive prompts|npm install inquirer|prompts cli questions
yargs|npm:yargs|Argument parser|npm install yargs|cli arguments parse
electron|npm:electron|Desktop apps|npm install electron|desktop app javascript
tauri|-|Desktop apps Rust+web|cargo tauri dev|desktop app rust
react-native|npm:react-native|Mobile apps|npx react-native init App|mobile android ios
expo|npm:expo|React Native platform|npx create-expo-app app|mobile react native
ionic|npm:@ionic/cli|Mobile apps web tech|ionic start app|mobile hybrid apps
cordova|npm:cordova|Mobile apps hybrid|cordova create app|mobile hybrid phonegap
""")

C("System Administration", """
systemctl|systemd|Control systemd services|systemctl status ssh|services systemd start stop
service|-|Legacy service control|sudo service ssh restart|services init
journalctl|systemd|View systemd logs|journalctl -xe|logs systemd journal
dmesg|-|Kernel ring buffer messages|dmesg | tail|kernel logs boot hardware
ps|procps|List processes|ps aux|processes running
top|procps|Live process monitor|top|cpu memory processes live
htop|htop|Interactive process viewer|htop|cpu memory processes ui
btop|btop|Resource monitor fancy|btop|cpu memory disk network monitor
atop|atop|System monitor logging|atop|monitor performance history
glances|glances|System monitor all-in-one|glances|monitor cpu memory network
nmon|nmon|Performance monitor|nmon|performance cpu disk
vmstat|procps|Virtual memory statistics|vmstat 1|memory cpu io stats
iostat|sysstat|CPU and IO statistics|iostat -x 1|disk io cpu stats
sar|sysstat|System activity reporter|sar -u 1 3|performance history stats
mpstat|sysstat|CPU statistics|mpstat -P ALL 1|cpu cores stats
pidstat|sysstat|Process statistics|pidstat 1|process cpu stats
free|procps|Memory usage|free -h|ram memory usage
df|-|Disk space usage|df -h|disk space filesystem
du|-|Directory disk usage|du -sh /home/*|disk usage folder size
ncdu|ncdu|Interactive disk usage|ncdu /home|disk usage explorer
lsblk|-|List block devices|lsblk|disks partitions drives
blkid|-|Block device UUIDs|sudo blkid|uuid filesystem disk
fdisk|fdisk|Partition table editor|sudo fdisk -l|partitions disk
parted|parted|Partition editor|sudo parted -l|partitions disk gpt
mkfs|-|Create filesystem|sudo mkfs.ext4 /dev/sdb1|format filesystem disk
mount|-|Mount filesystem|sudo mount /dev/sdb1 /mnt|mount disk usb
umount|-|Unmount filesystem|sudo umount /mnt|unmount disk
lsusb|usbutils|List USB devices|lsusb|usb devices hardware
lspci|pciutils|List PCI devices|lspci|pci hardware gpu network
lshw|lshw|Hardware lister|sudo lshw -short|hardware info system
dmidecode|dmidecode|BIOS/hardware info|sudo dmidecode -t system|bios hardware motherboard
inxi|inxi|System information|inxi -F|system info hardware summary
neofetch|neofetch|System info display|neofetch|system info distro logo
fastfetch|fastfetch|Fast system info|fastfetch|system info fast
sensors|lm-sensors|Temperature sensors|sensors|temperature cpu hardware
smartctl|smartmontools|Disk health SMART|sudo smartctl -a /dev/sda|disk health smart failure
hdparm|hdparm|Hard disk parameters|sudo hdparm -I /dev/sda|disk info speed
kill|-|Send signal to process|kill 1234|stop process signal
killall|psmisc|Kill by name|killall firefox|stop process name
pkill|procps|Kill by pattern|pkill -f script.py|stop process pattern
pgrep|procps|Find process IDs|pgrep ssh|process id find
nice|-|Run with priority|nice -n 10 ./script.sh|priority cpu scheduling
renice|-|Change process priority|renice 5 -p 1234|priority change
jobs|-|List shell jobs|jobs|background jobs bash
bg|-|Resume job in background|bg %1|background job
fg|-|Bring job to foreground|fg %1|foreground job
crontab|cron|Schedule tasks|crontab -l|cron schedule jobs
at|at|Schedule one-time task|echo "ls" | at now + 1 hour|schedule once task
systemd-analyze|systemd|Boot performance|systemd-analyze blame|boot slow services
loginctl|systemd|Login sessions|loginctl|users sessions login
useradd|-|Create user|sudo useradd -m alice|user create account
usermod|-|Modify user|sudo usermod -aG sudo alice|user groups modify
userdel|-|Delete user|sudo userdel alice|user delete account
groupadd|-|Create group|sudo groupadd devs|group create
groups|-|Show user groups|groups|groups membership
chown|-|Change file owner|sudo chown alice:alice file.txt|owner permission
chmod|-|Change file permissions|chmod +x script.sh|permission executable
umask|-|Default permission mask|umask|permissions default
""")

C("File Management", """
ls|-|List files|ls -lah|list directory files
cp|-|Copy files|cp file.txt backup.txt|copy file
mv|-|Move/rename files|mv old.txt new.txt|move rename
rm|-|Remove files|rm file.txt|delete remove file
mkdir|-|Create directory|mkdir projects|create folder directory
rmdir|-|Remove empty directory|rmdir empty|delete folder
touch|-|Create empty file / update time|touch file.txt|create file timestamp
ln|-|Create links|ln -s /path/file link|symlink shortcut link
find|findutils|Find files by criteria|find /home -name "*.pdf"|search files find
locate|plocate|Find files by database|locate file.txt|search files fast database
updatedb|plocate|Update locate database|sudo updatedb|locate database update
tree|tree|Directory tree view|tree -L 2|folders tree structure
stat|-|File status details|stat file.txt|file info size dates
file|file|Identify file type|file image.png|type magic identify
du|-|Disk usage|du -sh folder|size folder disk
df|-|Filesystem space|df -h|disk space free
tar|tar|Archive files|tar -czf backup.tar.gz folder/|archive compress backup
zip|zip|Create zip archives|zip -r archive.zip folder/|compress zip archive
unzip|unzip|Extract zip archives|unzip archive.zip|extract zip decompress
gzip|gzip|Compress files|gzip file.txt|compress gz
gunzip|gzip|Decompress gz|gunzip file.txt.gz|decompress gz extract
bzip2|bzip2|Compress bzip2|bzip2 file.txt|compress bz2
xz|xz-utils|Compress xz|xz file.txt|compress xz
7z|p7zip-full|7-Zip archiver|7z a archive.7z folder/|archive compress 7zip
rar|rar|RAR archiver|rar a archive.rar folder/|archive rar compress
unrar|unrar|Extract RAR|unrar x archive.rar|extract rar
zstd|zstd|Fast compression|zstd file.txt|compress fast zstandard
rsync|rsync|Sync files|rsync -av src/ dst/|sync copy backup
scp|openssh-client|Copy over SSH|scp file.txt user@host:/tmp/|copy remote ssh
rclone|rclone|Cloud storage sync|rclone sync local remote:bucket|cloud sync drive s3
mc|mc|Midnight Commander file manager|mc|file manager terminal dual
ranger|ranger|Terminal file manager|ranger|file manager vim keys
lf|lf|Terminal file manager|lf|file manager terminal
nnn|nnn|Terminal file manager fast|nnn|file manager fast
vifm|vifm|Vi-like file manager|vifm|file manager vim
nautilus|nautilus|GNOME file manager|nautilus .|file manager gui gnome
dolphin|dolphin|KDE file manager|dolphin .|file manager gui kde
thunar|thunar|XFCE file manager|thunar .|file manager gui xfce
xdg-open|xdg-utils|Open file with default app|xdg-open file.pdf|open default application
gio|-|GNOME IO operations|gio open file.txt|open trash mount gnome
trash-cli|trash-cli|Trash can CLI|trash file.txt|trash recycle delete safe
shred|-|Securely overwrite files|shred -u secret.txt|secure delete wipe
wipe|srm|Secure file deletion|wipe secret.txt|secure delete
rename|rename|Rename many files|rename 's/old/new/' *.txt|batch rename files
mmv|mmv|Mass move/rename|mmv "*.txt" "#1.md"|batch rename move
fd|fd-find|Fast find alternative|fd pattern|find files fast rust
ripgrep|ripgrep|Fast grep|rg "error" /var/log|search text fast grep
fzf|fzf|Fuzzy finder|fzf|fuzzy search files history
zoxide|zoxide|Smarter cd|z projects|cd jump directory frecency
autojump|autojump|Directory jumper|j projects|cd jump directory
bat|bat|Cat with syntax highlight|bat file.py|cat highlight syntax
exa|exa|Modern ls|exa -la|list files modern icons
lsd|lsd|Modern ls deluxe|lsd -la|list files icons colors
""")

C("Android Linux", """
termux|-|Android terminal emulator app|pkg update|android terminal linux app
pkg|-|Termux package manager|pkg install python|termux install packages
apt|apt|Termux/Debian packages|apt update|packages termux debian
proot|proot|User-space chroot for Linux distros|proot -0 bash|linux distro android no root
proot-distro|proot-distro|Install Linux distros in Termux|proot-distro install ubuntu|ubuntu debian android termux
tsu|tsu|Root shell in Termux|tsu|root termux sudo
termux-api|termux-api|Android API from Termux|termux-battery-status|android api battery camera
termux-storage|-|Setup storage access|termux-setup-storage|storage sdcard permission termux
adb|adb|Android Debug Bridge|adb devices|android debug usb phone
fastboot|fastboot|Android bootloader tool|fastboot devices|bootloader flash android
scrcpy|scrcpy|Mirror Android screen|scrcpy|screen mirror control phone
apktool|apktool|Decode Android APK|apktool d app.apk|apk decompile android
jadx|jadx|Dex to Java decompiler|jadx app.apk|apk decompile java
aapt|-|Android asset packaging tool|aapt dump badging app.apk|apk info android
apksigner|-|Sign Android APK|apksigner sign --ks key.keystore app.apk|apk sign android
zipalign|-|Align APK zip entries|zipalign -v 4 app.apk aligned.apk|apk align android
keytool|default-jdk|Java keystore tool|keytool -genkeypair -keystore key.keystore|keystore signing android
gradle|gradle|Build automation Android|gradle assembleDebug|android build apk
sdkmanager|-|Android SDK manager|sdkmanager "platforms;android-34"|android sdk install
avdmanager|-|Android virtual device manager|avdmanager list avd|emulator android avd
emulator|-|Android emulator|emulator -avd Pixel|android emulator virtual
flutter|-|Flutter SDK mobile|flutter doctor|mobile apps dart android
react-native|npm:react-native|Mobile framework|npx react-native run-android|mobile apps javascript
cordova|npm:cordova|Hybrid mobile apps|cordova build android|mobile hybrid apps
ionic|npm:@ionic/cli|Hybrid mobile framework|ionic build|mobile hybrid angular
buildozer|pip:buildozer|Python to Android APK|buildozer android debug|python android apk kivy
kivy|pip:kivy|Python mobile framework|python3 main.py|python mobile gui android
chaquopy|-|Python in Android apps|gradle assembleDebug|python android embed
pydroid|-|Python IDE Android app|python3 script.py|python android ide app
aide|-|Android IDE app|aide|android ide java app
spck|-|Code editor Android app|spck|editor android coding app
magisk|-|Root solution Android|magisk -v|root android magisk modules
kernelsu|-|Kernel root Android|ksud --help|root kernel android
apatch|-|Root solution Android|apatch|root android patch
busybox|busybox|Unix tools single binary|busybox ls|unix tools android root
toybox|-|Android core utilities|toybox ls|android shell utilities
sh|-|Android shell|sh|shell android terminal
mksh|-|MirBSD Korn shell Android|mksh|shell android
getprop|-|Android system properties|getprop ro.build.version.release|android properties version
setprop|-|Set Android property|setprop persist.xeno 1|android property set root
dumpsys|-|Android system dump|dumpsys battery|android info battery services
pm|-|Android package manager shell|pm list packages|android apps packages list
am|-|Android activity manager|am start -a android.intent.action.VIEW|android activity intent
logcat|-|Android logs|logcat|android logs debug
screencap|-|Android screenshot shell|screencap -p /sdcard/shot.png|screenshot android shell
screenrecord|-|Android screen recording|screenrecord /sdcard/video.mp4|record screen android
input|-|Android input injection|input tap 500 500|tap swipe android shell
wm|-|Android window manager shell|wm size|screen size density android
settings|-|Android settings shell|settings get global adb_enabled|android settings shell
cmd|-|Android cmd service tool|cmd package list packages|android services shell
service|-|Android service call|service list|android services list
""")

C("Root Tools", """
su|-|Switch user / root shell|su -|root shell superuser
sudo|sudo|Run as root|sudo -i|root admin sudo
doas|opendoas|OpenBSD sudo alternative|doas ls /root|root admin doas
tsu|tsu|Termux root shell|tsu|root termux android
magisk|-|Magisk root manager|magisk --help|root android modules
kernelsu|-|KernelSU root|ksud module list|root kernel android modules
busybox|busybox|Root unix tools|busybox mount|root tools android
mount|-|Mount filesystems root|sudo mount -o remount,rw /|mount root filesystem
chroot|-|Change root directory|sudo chroot /mnt /bin/bash|chroot linux environment
proot|proot|Fake root user-space|proot -0 bash|fake root linux android
fakeroot|fakeroot|Fake root for packaging|fakeroot make package|fake root build deb
unshare|-|Run in new namespaces|unshare -r bash|namespace root user
nsenter|-|Enter namespaces|sudo nsenter -t 1 -m bash|namespace enter root
capsh|libcap2-bin|Capability shell|capsh --print|capabilities linux security
getcap|libcap2-bin|File capabilities|getcap /usr/bin/ping|capabilities files
setcap|libcap2-bin|Set file capabilities|sudo setcap cap_net_raw+ep ./program|capabilities set
lsmod|kmod|List kernel modules|lsmod|kernel modules drivers
modprobe|kmod|Load kernel modules|sudo modprobe vfat|kernel module load driver
insmod|kmod|Insert kernel module|sudo insmod module.ko|kernel module insert
rmmod|kmod|Remove kernel module|sudo rmmod module|kernel module remove
dmesg|-|Kernel messages|sudo dmesg -w|kernel logs messages
sysctl|-|Kernel parameters|sysctl net.ipv4.ip_forward|kernel tuning parameters
modinfo|kmod|Kernel module info|modinfo vfat|module info driver
depmod|kmod|Module dependencies|sudo depmod -a|module dependencies
update-initramfs|initramfs-tools|Update initramfs|sudo update-initramfs -u|boot initramfs kernel
update-grub|-|Update GRUB bootloader|sudo update-grub|bootloader grub menu
grub-install|grub2-common|Install GRUB|sudo grub-install /dev/sda|bootloader install
efibootmgr|efibootmgr|UEFI boot entries|sudo efibootmgr -v|uefi boot entries
lsblk|-|Block devices|lsblk -f|disks partitions root
blkid|-|UUIDs filesystems|sudo blkid|uuid disk filesystem
fdisk|fdisk|Partition editor|sudo fdisk /dev/sda|partition disk root
cfdisk|fdisk|Curses partition editor|sudo cfdisk /dev/sda|partition ui disk
gparted|gparted|Graphical partition editor|gparted|partition gui disk
mkfs.ext4|e2fsprogs|Format ext4|sudo mkfs.ext4 /dev/sdb1|format ext4 disk
fsck|-|Filesystem check|sudo fsck /dev/sda1|filesystem repair check
tune2fs|e2fsprogs|Tune ext filesystem|sudo tune2fs -l /dev/sda1|ext4 filesystem tune
resize2fs|e2fsprogs|Resize ext filesystem|sudo resize2fs /dev/sda1|resize filesystem
lvm|-|Logical volume manager|sudo lvs|volumes lvm storage
pvcreate|lvm2|Create physical volume|sudo pvcreate /dev/sdb|lvm physical volume
vgcreate|lvm2|Create volume group|sudo vgcreate vg0 /dev/sdb|lvm volume group
lvcreate|lvm2|Create logical volume|sudo lvcreate -L 10G vg0|lvm logical volume
mdadm|mdadm|Software RAID|sudo mdadm --detail /dev/md0|raid disks array
cryptsetup|cryptsetup|LUKS disk encryption|sudo cryptsetup luksOpen /dev/sda2 secret|encryption luks disk
veracrypt|veracrypt|Disk encryption GUI|veracrypt|encryption volume gui
iptables|iptables|Firewall root|sudo iptables -L -n|firewall root rules
nft|nftables|Firewall nftables|sudo nft list ruleset|firewall nftables root
tcpdump|tcpdump|Packet capture root|sudo tcpdump -i eth0|packets capture root
wireshark|wireshark|Packet analyzer|wireshark|packets capture gui
airmon-ng|aircrack-ng|WiFi monitor own adapter|sudo airmon-ng start wlan0|wifi monitor root own
ettercap|ettercap-text-only|LAN audit authorized|sudo ettercap -T -i eth0|lan audit root authorized
bettercap|bettercap|Network framework authorized|sudo bettercap -iface eth0|network root authorized
""")

C("Privacy and Security", """
tor|tor|Anonymous network client|tor|privacy anonymity onion
torsocks|torsocks|Route apps through Tor|torsocks curl https://example.com|tor proxy privacy
proxychains|proxychains4|Proxy chains|proxychains curl https://example.com|proxy privacy socks
openvpn|openvpn|VPN client/server|sudo openvpn client.ovpn|vpn privacy tunnel
wireguard|wireguard|Modern VPN|sudo wg-quick up wg0|vpn fast tunnel
wg|wireguard|WireGuard control|wg show|vpn wireguard status
openconnect|openconnect|VPN client Cisco/AnyConnect|openconnect vpn.example.com|vpn corporate client
strongswan|strongswan|IPsec VPN|ipsec status|vpn ipsec
shadowsocks|shadowsocks-libev|Proxy protocol|ss-local -c config.json|proxy socks privacy
v2ray|-|Proxy platform|v2ray run -c config.json|proxy vmess privacy
xray|-|Proxy platform Xray|xray run -c config.json|proxy vless privacy
trojan|-|Proxy protocol|trojan config.json|proxy tls privacy
i2p|i2p|Anonymous network|i2prouter start|privacy anonymity network
freenet|-|Anonymous publishing|freenet|privacy anonymous publishing
gnunet|gnunet|GNUnet framework|gnunet-arm -s|privacy p2p gnu
signal|-|Signal messenger desktop|signal-desktop|messaging encryption privacy
element|-|Matrix client|element-desktop|matrix messaging encryption
thunderbird|thunderbird|Email client|thunderbird|email pgp client
mutt|mutt|Terminal email client|mutt|email terminal client
neomutt|neomutt|Terminal email modern|neomutt|email terminal modern
aerc|aerc|Terminal email client|aerc|email terminal client
gpg|gnupg|Encryption/signing|gpg -c file.txt|encryption pgp sign
age|age|File encryption|age -p -o file.age file.txt|encryption password file
veracrypt|veracrypt|Encrypted volumes|veracrypt|encryption disk volume
cryptsetup|cryptsetup|LUKS encryption|sudo cryptsetup luksFormat /dev/sdb|encryption luks disk
ecryptfs|ecryptfs-utils|Encrypted home|ecryptfs-setup-private|encryption home folder
gocryptfs|gocryptfs|Encrypted overlay filesystem|gocryptfs cipher plain|encryption folder fuse
encfs|encfs|Encrypted filesystem|encfs ~/.cipher ~/plain|encryption folder fuse
pass|pass|Password store|pass show email|passwords gpg store
keepassxc|keepassxc|Password manager|keepassxc|passwords vault gui
bitwarden|-|Password manager CLI|bw list items|passwords vault cli
authy|-|2FA authenticator|authy|two factor authentication
oathtool|oathtool|TOTP/HOTP generator|oathtool --totp -b SECRET|2fa totp codes
bleachbit|bleachbit|System cleaner privacy|bleachbit|clean traces privacy cache
mat2|mat2|Metadata removal|mat2 photo.jpg|metadata remove privacy exif
exiftool|libimage-exiftool-perl|Metadata viewer/remover|exiftool -all= photo.jpg|metadata remove exif
shred|-|Secure delete|shred -vz -n 3 secret.txt|secure delete wipe
srm|secure-delete|Secure remove|srm secret.txt|secure delete wipe
wipe|wipe|Secure wiping|wipe secret.txt|secure delete wipe
firejail|firejail|App sandbox|firejail --private firefox|sandbox privacy isolation
bubblewrap|bubblewrap|Sandbox tool|bwrap --ro-bind / / bash|sandbox isolation container
apparmor|apparmor|Access control|sudo aa-status|security profiles mac
selinux|selinux-utils|Access control|sestatus|security policy mac
fail2ban|fail2ban|Intrusion prevention|sudo fail2ban-client status sshd|brute force ban ssh
ufw|ufw|Firewall|sudo ufw enable|firewall protection
clamav|clamav|Antivirus|freshclam|virus malware update
rkhunter|rkhunter|Rootkit scanner|rkhunter --check|rootkit malware scan
lynis|lynis|Security audit|lynis audit system|audit hardening security
openssl|openssl|Crypto toolkit|openssl rand -hex 32|random password crypto
pwgen|pwgen|Password generator|pwgen 16 5|password generate random
diceware|pip:diceware|Passphrase generator|diceware|passphrase generate words
""")

C("Automation", """
bash|bash|Bourne Again Shell scripting|bash script.sh|shell script automation
sh|-|POSIX shell|sh script.sh|shell script posix
zsh|zsh|Z shell|zsh|shell interactive scripting
fish|fish|Friendly shell|fish|shell friendly interactive
cron|cron|Task scheduler|crontab -e|schedule tasks jobs
systemd-timer|systemd|Systemd timers|systemctl list-timers|schedule systemd timer
at|at|One-time scheduler|at now + 5 minutes|schedule once task
watch|-|Repeat command|watch -n 5 ls|repeat monitor command
entr|entr|Run on file change|ls *.py | entr python3 main.py|file change trigger watch
inotifywait|inotify-tools|Filesystem events|inotifywait -m /home|file events watch trigger
fswatch|fswatch|File change monitor|fswatch /home|file change watch
ansible|ansible|Configuration automation|ansible-playbook site.yml|servers config automation deploy
puppet|puppet|Configuration management|puppet apply manifest.pp|config management servers
chef|-|Configuration management|chef-client|config management servers
salt|salt-master|Configuration management|salt '*' test.ping|config management minions
terraform|terraform|Infrastructure as code|terraform apply|cloud infrastructure iac
pulumi|-|Infrastructure as code|pulumi up|cloud infrastructure code
vagrant|vagrant|Virtual dev environments|vagrant up|virtual machine dev environment
docker|docker.io|Containers|docker run hello-world|containers images deploy
podman|podman|Daemonless containers|podman run hello-world|containers rootless
kubectl|kubernetes-client|Kubernetes CLI|kubectl get pods|kubernetes containers orchestration
helm|helm|Kubernetes packages|helm install app chart|kubernetes charts deploy
minikube|minikube|Local Kubernetes|minikube start|kubernetes local cluster
kind|-|Kubernetes in Docker|kind create cluster|kubernetes local docker
jenkins|jenkins|CI/CD automation|jenkins|ci cd pipeline build
gitlab-runner|-|GitLab CI runner|gitlab-runner run|ci cd gitlab pipeline
act|-|Run GitHub Actions locally|act|github actions ci local
make|make|Build automation|make deploy|build tasks automation
just|just|Command runner|just build|tasks runner makefile
task|-|Task runner go-task|task build|tasks runner automation
npm-scripts|npm|NPM scripts|npm run build|scripts node automation
expect|expect|Automate interactive programs|expect script.exp|interactive automation prompts
xdotool|xdotool|X11 automation|xdotool type "hello"|gui automation keyboard mouse
ydotool|ydotool|Wayland automation|ydotool type hello|gui automation wayland
autokey|autokey-gtk|Desktop automation|autokey|hotkeys automation gui
selenium|pip:selenium|Browser automation|python3 selenium_script.py|browser automation testing
playwright|pip:playwright|Browser automation|playwright codegen example.com|browser automation testing
puppeteer|npm:puppeteer|Chrome automation|node puppeteer.js|chrome browser automation
rsync|rsync|Sync automation|rsync -av --delete src/ dst/|sync backup automation
rclone|rclone|Cloud sync automation|rclone sync local remote:|cloud sync backup
restic|restic|Backup program|restic backup /home|backup encrypted snapshots
borg|borgbackup|Deduplicating backup|borg create repo::archive /home|backup deduplication
duplicity|duplicity|Encrypted backup|duplicity /home file:///backup|backup encrypted incremental
timeshift|timeshift|System snapshots|sudo timeshift --create|snapshot restore system
snapper|snapper|Btrfs snapshots|snapper create -d backup|snapshot btrfs restore
logrotate|logrotate|Log rotation|sudo logrotate /etc/logrotate.conf|logs rotate compress
fluentbit|-|Log processor|fluent-bit -c config.conf|logs collect forward
filebeat|-|Log shipper|filebeat -e|logs elastic shipper
prometheus|prometheus|Monitoring metrics|prometheus --config.file=prom.yml|monitoring metrics alerts
grafana|grafana|Dashboards visualization|grafana-server|dashboards monitoring graphs
zabbix|zabbix-agent|Monitoring system|zabbix_agentd|monitoring servers alerts
nagios|nagios4|Monitoring system|nagios /etc/nagios4/nagios.cfg|monitoring alerts servers
""")

C("Server Management", """
nginx|nginx|Web server / reverse proxy|sudo nginx -t|web server proxy http
apache2|apache2|Apache web server|sudo apache2ctl configtest|web server http apache
caddy|caddy|Modern web server auto HTTPS|caddy run|web server https automatic
lighttpd|lighttpd|Lightweight web server|lighttpd -t -f config|web server light
tomcat|tomcat9|Java servlet container|systemctl status tomcat9|java web server servlet
jetty|-|Java web server|java -jar start.jar|java web server
haproxy|haproxy|Load balancer|haproxy -c -f haproxy.cfg|load balancer proxy
traefik|traefik|Cloud native proxy|traefik --configfile=traefik.yml|reverse proxy docker
envoy|-|Proxy service mesh|envoy -c envoy.yaml|proxy service mesh
varnish|varnish|HTTP cache accelerator|varnishd -a :6081|cache http accelerator
squid|squid|Proxy cache server|squid -k check|proxy cache http
openssh-server|openssh-server|SSH server|sudo systemctl status ssh|ssh server remote access
vsftpd|vsftpd|FTP server|sudo systemctl status vsftpd|ftp server files
proftpd|proftpd-basic|FTP server|proftpd -t|ftp server files
samba|samba|SMB file sharing|smbstatus|windows shares file server
nfs-kernel-server|nfs-kernel-server|NFS server|exportfs -v|nfs shares file server
bind9|bind9|DNS server|named-checkconf|dns server bind
dnsmasq|dnsmasq|DNS/DHCP server|dnsmasq --test|dns dhcp server light
unbound|unbound|DNS resolver|unbound-checkconf|dns resolver recursive
pihole|-|Network ad blocker DNS|pihole status|dns adblock network
adguardhome|-|DNS ad blocker|AdGuardHome|dns adblock network
postfix|postfix|Mail server SMTP|postconf mail_version|email smtp server
dovecot|dovecot-imapd|IMAP/POP3 server|doveconf -n|email imap server
exim4|exim4|Mail transfer agent|exim4 -bV|email smtp server
sendmail|sendmail|Mail transfer agent|sendmail -bv user@example.com|email smtp server
openldap|slapd|LDAP directory server|slapcat|ldap directory server
freeipa|freeipa-server|Identity management|ipa-server-install|identity ldap kerberos
keycloak|-|Identity/access management|kc.sh start-dev|auth sso oauth server
docker|docker.io|Container platform|docker ps|containers server deploy
podman|podman|Container engine|podman ps|containers rootless server
lxc|lxc|Linux containers|lxc list|containers system virtualization
lxd|lxd|Container manager|lxc launch ubuntu:22.04|containers virtual machines
kvm|qemu-kvm|Virtualization hypervisor|virsh list --all|virtual machines hypervisor
qemu|qemu-system-x86|Machine emulator|qemu-system-x86_64 -m 2048 disk.img|virtual machine emulator
virtualbox|virtualbox|Virtualization GUI|VBoxManage list vms|virtual machines gui
vmware|-|Virtualization platform|vmrun list|virtual machines commercial
proxmox|-|Virtualization platform|pvesh get /nodes|virtualization containers cluster
openstack|-|Cloud platform|openstack server list|cloud infrastructure private
kubernetes|kubernetes-client|Container orchestration|kubectl get nodes|containers orchestration cluster
nomad|nomad|Workload orchestrator|nomad status|orchestration containers jobs
consul|consul|Service discovery|consul members|service discovery mesh
vault|vault|Secrets management|vault status|secrets encryption tokens
etcd|etcd|Distributed key-value store|etcdctl endpoint health|key value distributed kubernetes
zookeeper|zookeeper|Coordination service|zkServer.sh status|coordination distributed kafka
kafka|-|Event streaming platform|kafka-topics.sh --list --bootstrap-server localhost:9092|streaming events messaging
rabbitmq|rabbitmq-server|Message broker|rabbitmqctl status|messaging queue broker
redis|redis-server|In-memory data store|redis-cli ping|cache database memory
memcached|memcached|Memory caching|memcached -p 11211|cache memory speed
elasticsearch|-|Search/analytics engine|curl localhost:9200|search logs analytics
opensearch|-|Search/analytics engine|curl localhost:9200|search logs analytics
solr|-|Search platform|solr status|search indexing lucene
minio|-|S3 object storage|minio server /data|s3 storage objects selfhosted
nextcloud|-|Self-hosted cloud files|occ status|cloud files selfhosted drive
owncloud|-|Self-hosted cloud|occ status|cloud files selfhosted
seafile|-|File sync server|seafile start|files sync server
syncthing|syncthing|Peer file sync|syncthing|sync files peer devices
""")

C("Database Tools", """
mysql|mysql-server|MySQL database server|mysql -u root -p|sql database mysql server
mariadb|mariadb-server|MariaDB database|mariadb -u root -p|sql database mariadb
postgresql|postgresql|PostgreSQL database|psql -U postgres|sql database postgres
sqlite3|sqlite3|SQLite database CLI|sqlite3 database.db|sql database file light
mongodb|mongodb|MongoDB NoSQL|mongosh|nosql document database
redis|redis-server|Redis key-value|redis-cli|cache key value database
cassandra|cassandra|Wide-column database|cqlsh|nosql distributed database
couchdb|couchdb|Document database|curl localhost:5984|nosql document json
neo4j|neo4j|Graph database|cypher-shell|graph database relationships
influxdb|influxdb|Time series database|influx|time series metrics database
clickhouse|clickhouse-server|Analytics database|clickhouse-client|analytics olap database
duckdb|duckdb|Analytical SQL database|duckdb data.db|analytics sql embedded
duckdb-cli|duckdb|DuckDB CLI|duckdb -c "select 1"|sql analytics cli
psql|postgresql-client|PostgreSQL client|psql -h localhost -U user db|postgres client sql
mysql-client|mysql-client|MySQL client|mysql -h localhost -u user -p|mysql client sql
mysqldump|mysql-client|MySQL backup|mysqldump -u root -p db > backup.sql|mysql backup dump
pg_dump|postgresql-client|PostgreSQL backup|pg_dump db > backup.sql|postgres backup dump
mongodump|mongodb-tools|MongoDB backup|mongodump --db mydb|mongodb backup dump
mongorestore|mongodb-tools|MongoDB restore|mongorestore dump/|mongodb restore backup
sqlitebrowser|sqlitebrowser|SQLite GUI browser|sqlitebrowser database.db|sqlite gui database
dbeaver|-|Universal database GUI|dbeaver|database gui sql client
adminer|adminer|Web database manager|adminer|database web php manager
phpmyadmin|phpmyadmin|MySQL web manager|phpmyadmin|mysql web gui manager
pgadmin|pgadmin4|PostgreSQL GUI|pgadmin4|postgres gui manager
mycli|mycli|MySQL CLI autocomplete|mycli -u root|mysql cli autocomplete
pgcli|pgcli|PostgreSQL CLI autocomplete|pgcli -U postgres|postgres cli autocomplete
litecli|litecli|SQLite CLI autocomplete|litecli database.db|sqlite cli autocomplete
usql|-|Universal SQL CLI|usql postgres://user@localhost/db|sql cli universal
sqlline|-|JDBC SQL shell|sqlline -u jdbc:postgresql://localhost/db|sql jdbc shell
beeline|-|Hive JDBC CLI|beeline -u jdbc:hive2://localhost:10000|hive sql big data
hive|-|Data warehouse Hadoop|hive|big data warehouse sql
spark-sql|-|Spark SQL CLI|spark-sql|big data spark sql
presto|-|Distributed SQL engine|presto --server localhost:8080|sql big data query
trino|-|Distributed SQL engine|trino --server localhost:8080|sql big data query
airflow|pip:apache-airflow|Workflow orchestration|airflow standalone|etl workflows pipelines data
dbt|pip:dbt-core|Data transformation|dbt run|analytics engineering sql transform
liquibase|liquibase|Database migrations|liquibase update|migrations schema database
flyway|-|Database migrations|flyway migrate|migrations schema database
alembic|pip:alembic|SQLAlchemy migrations|alembic upgrade head|python migrations database
knex|npm:knex|SQL query builder Node|npx knex migrate:latest|node sql migrations
prisma|npm:prisma|ORM Node/TypeScript|npx prisma migrate dev|orm database node
sequelize|npm:sequelize|ORM Node|npx sequelize-cli db:migrate|orm node sql
typeorm|npm:typeorm|ORM TypeScript|npx typeorm migration:run|orm typescript sql
sqlalchemy|pip:sqlalchemy|Python ORM|python3 -c "import sqlalchemy"|orm python sql
django-orm|pip:django|Django ORM|python3 manage.py migrate|orm python django
hibernate|-|Java ORM|mvn hibernate:help|orm java sql
mybatis|-|Java persistence|mvn mybatis:help|orm java sql mapper
redis-cli|redis-tools|Redis client|redis-cli ping|redis client cache
memcached-tool|libmemcached-tools|Memcached tools|memcstat --servers=localhost|memcached stats cache
etcdctl|etcd-client|etcd client|etcdctl get key|etcd key value client
consul-kv|consul|Consul KV store|consul kv get key|key value consul config
vault-kv|vault|Vault secrets KV|vault kv get secret/app|secrets vault kv
""")

C("Developer Utilities", """
git|git|Version control|git clone https://github.com/user/repo.git|version control github repository
gh|gh|GitHub CLI|gh repo list|github cli pull request
glab|glab|GitLab CLI|glab repo list|gitlab cli merge request
hub|hub|GitHub wrapper legacy|hub clone user/repo|github git wrapper
tig|tig|Git text interface|tig|git history browser terminal
lazygit|lazygit|Git terminal UI|lazygit|git ui terminal
gitui|gitui|Git terminal UI fast|gitui|git ui rust terminal
delta|git-delta|Git diff pager|git diff | delta|diff syntax highlight git
diff-so-fancy|-|Git diff beautifier|git diff | diff-so-fancy|diff pretty git
jq|jq|JSON processor|jq . file.json|json parse query filter
yq|yq|YAML processor|yq . file.yaml|yaml parse query
xq|pip:yq|XML processor|xq . file.xml|xml parse query
csvkit|csvkit|CSV tools|csvstat data.csv|csv data analysis
miller|miller|Data processing CSV/JSON|mlr --csv cat data.csv|csv json data processing
visidata|visidata|Terminal data explorer|vd data.csv|csv data explorer terminal
httpie|httpie|HTTP client|http GET example.com|http api client friendly
curl|curl|HTTP transfer|curl -X POST https://api.example.com|http api requests
postman|-|API testing GUI|postman|api testing gui requests
insomnia|-|API client GUI|insomnia|api testing rest graphql
bruno|-|API client open source|bruno|api testing rest client
swagger|-|API documentation|swagger-ui|api docs openapi
openapi-generator|-|Generate API clients|openapi-generator-cli generate -i api.yaml -g python|api codegen openapi
protoc|protobuf-compiler|Protocol Buffers compiler|protoc --python_out=. file.proto|protobuf grpc codegen
grpcurl|grpcurl|gRPC CLI client|grpcurl localhost:50051 list|grpc api client
websocat|websocat|WebSocket client|websocat ws://localhost:8080|websocket client test
wscat|npm:wscat|WebSocket client|wscat -c ws://localhost:8080|websocket client node
mkcert|mkcert|Local HTTPS certificates|mkcert localhost|https certificates local dev
ngrok|ngrok|Expose local server|ngrok http 8000|tunnel localhost public url
cloudflared|cloudflared|Cloudflare tunnel|cloudflared tunnel --url http://localhost:8000|tunnel cloudflare public
localtunnel|npm:localtunnel|Expose localhost|lt --port 8000|tunnel localhost public
serve|npm:serve|Static file server|npx serve .|static server files web
live-server|npm:live-server|Dev server live reload|live-server|dev server reload html
python-http|-|Python static server|python3 -m http.server 8000|static server python share
busybox-httpd|busybox|Tiny web server|busybox httpd -p 8080|web server tiny busybox
entr|entr|Run on file change|ls *.go | entr go run main.go|watch files rebuild dev
nodemon|npm:nodemon|Restart Node on change|nodemon app.js|node restart dev watch
watchexec|watchexec|Watch files run command|watchexec -e py python3 main.py|watch files run dev
direnv|direnv|Directory environment|direnv allow|env directory variables dev
asdf|-|Version manager many languages|asdf install nodejs 20.0.0|versions languages manager
mise|mise|Dev tools version manager|mise use node@20|versions tools manager dev
sdkman|-|SDK manager JVM|sdk install java|java versions sdk manager
pyenv|pyenv|Python version manager|pyenv install 3.12.0|python versions manager
rbenv|rbenv|Ruby version manager|rbenv install 3.2.0|ruby versions manager
nvm|-|Node version manager|nvm use 20|node versions manager
volta|-|JavaScript tool manager|volta install node|node versions manager
pre-commit|pip:pre-commit|Git hooks framework|pre-commit run --all-files|hooks lint git quality
husky|npm:husky|Git hooks Node|npx husky init|hooks git node quality
commitlint|npm:@commitlint/cli|Commit message lint|npx commitlint --last|commit message lint git
semantic-release|npm:semantic-release|Automated releases|npx semantic-release|release versioning automation
docker|docker.io|Containers dev|docker compose up|containers dev environment
docker-compose|docker-compose|Multi-container apps|docker compose up -d|containers compose services
devcontainer|npm:@devcontainers/cli|Dev containers CLI|devcontainer up|dev environment containers vscode
code-server|-|VS Code in browser|code-server|vscode browser remote editor
openvscode|-|VS Code server|openvscode-server|vscode browser editor
neovim|neovim|Modern Vim editor|nvim file.txt|editor terminal vim modern
helix|helix|Modal editor|hx file.txt|editor terminal modal rust
kakoune|kakoune|Code editor|kak file.txt|editor terminal modal
micro|micro|Terminal editor easy|micro file.txt|editor terminal easy mouse
""")

# Hand-written detailed guides: name -> (why, advanced, params, output, errors)
DETAILS = {
"nmap": ("Find live hosts, open ports and service versions on networks you own or are authorized to test.",
 "nmap -sV -sC -O 192.168.1.10\nnmap -p 22,80,443 192.168.1.0/24",
 "-sV = detect service versions\n-sC = default scripts\n-O = OS detection (needs root)\n-p = ports to scan\n192.168.1.1 = target IP (your own network)",
 "PORT   STATE SERVICE VERSION\n22/tcp open  ssh     OpenSSH 9.6\n80/tcp open  http    nginx 1.24",
 "Permission denied for raw scans: use sudo or -sT connect scan. Host seems down: add -Pn only on your own network."),
"ping": ("Check if a host is reachable and measure latency; first step in network troubleshooting.",
 "ping -c 10 -i 0.5 1.1.1.1\nping -M do -s 1472 1.1.1.1",
 "-c = number of packets\n-i = interval seconds\n-s = packet size\n-M do = do not fragment (MTU test)",
 "64 bytes from 1.1.1.1: icmp_seq=1 ttl=57 time=12.3 ms",
 "100% packet loss: check Wi-Fi/data, gateway, DNS. Some servers block ICMP, so no reply does not always mean offline."),
"curl": ("Send HTTP requests, test APIs, download files, debug web servers from terminal.",
 "curl -I https://example.com\ncurl -X POST -H 'Content-Type: application/json' -d '{\"a\":1}' https://api.example.com\ncurl -O https://example.com/file.zip",
 "-I = headers only\n-X = HTTP method\n-H = header\n-d = request body data\n-O = save with remote filename\n-L = follow redirects",
 "HTTP/2 200\ncontent-type: text/html",
 "Could not resolve host: DNS problem. SSL certificate error: check date/time and domain; never use -k on real accounts."),
"wget": ("Download files and mirror websites, resumes interrupted downloads.",
 "wget -c https://example.com/big.zip\nwget -r -np https://example.com/docs/",
 "-c = continue/resume\n-r = recursive\n-np = no parent directories\n-O = output filename",
 "Saving to: 'big.zip'\n100%[====>] 10.2M  2.1MB/s in 5s",
 "403 Forbidden: server blocks bots or needs login. Use only content you may download."),
"git": ("Track code changes, collaborate, undo mistakes, publish projects to GitHub.",
 "git clone https://github.com/user/repo.git\ngit add .\ngit commit -m 'first commit'\ngit push",
 "clone = copy repository\nadd = stage changes\ncommit -m = save snapshot with message\npush = upload to remote\nstatus = see changed files",
 "On branch main\nnothing to commit, working tree clean",
 "Permission denied (publickey): set up SSH key or use HTTPS. Merge conflict: edit marked files, then add and commit."),
"python3": ("Run Python scripts for automation, web, data, AI and tool building.",
 "python3 -m venv venv\nsource venv/bin/activate\npip install requests\npython3 script.py",
 "-m = run module\n-m venv = create virtual environment\n-c = run code string\n--version = show version",
 "Python 3.12.4",
 "ModuleNotFoundError: install with pip inside venv. externally-managed-environment: use a venv, do not force system pip."),
"node": ("Run JavaScript outside browser: servers, APIs, CLI tools, bots.",
 "node app.js\nnpm init -y\nnpm install express",
 "app.js = script to run\n-e = evaluate code\n--version = show version",
 "v20.15.0",
 "Cannot find module: run npm install in project folder. EADDRINUSE: port busy, change port or stop old process."),
"ssh": ("Securely log in to remote Linux servers and run commands.",
 "ssh -p 2222 user@192.168.1.10\nssh -i ~/.ssh/id_ed25519 user@host",
 "-p = port\n-i = identity/key file\nuser@host = account and server\n-L = local port forward",
 "Welcome to Ubuntu 24.04 LTS",
 "Connection refused: SSH server off or wrong port. Permission denied: wrong key/password or user."),
"ls": ("See what files exist before opening, copying or deleting anything.",
 "ls -lah\nls -lt | head",
 "-l = long details\n-a = show hidden files\n-h = human sizes\n-t = sort by time",
 "-rw-r--r-- 1 user user 1.2K file.txt",
 "Permission denied: folder needs sudo or owner change. No such file: check spelling and pwd."),
"cd": ("Move between folders in terminal; basis of all file work.",
 "cd ~/projects\ncd ..\ncd -",
 "~ = home folder\n.. = parent folder\n- = previous folder\n/ = root folder",
 "(prompt changes to new folder)",
 "No such file or directory: folder name wrong or missing. Use ls and Tab completion."),
"grep": ("Search logs, code and configs for exact words or patterns fast.",
 "grep -rn 'error' /var/log\ngrep -i 'failed' auth.log | tail",
 "-r = recursive folders\n-n = line numbers\n-i = ignore case\n-v = invert match\n-E = extended regex",
 "auth.log:42: Failed password for user",
 "Binary file matches: add -a. Permission denied on logs: use sudo."),
"chmod": ("Control who can read, write and execute files; make scripts runnable.",
 "chmod +x script.sh\nchmod 600 ~/.ssh/id_ed25519\nchmod -R 755 folder/",
 "+x = add execute\n600 = owner read/write only\n755 = owner full, others read/execute\n-R = recursive",
 "(no output means success)",
 "Operation not permitted: only owner/root can chmod. Never chmod 777 on system files."),
"sudo": ("Run one command with root power for installs and system changes.",
 "sudo apt update\nsudo -i\nsudo -u www-data ls /var/www",
 "-i = root login shell\n-u = run as another user\n-l = list allowed commands",
 "[sudo] password for user:",
 "user is not in sudoers: admin must add user to sudo group. Wrong password locks briefly."),
"apt": ("Install, update and remove software on Debian, Ubuntu and Kali.",
 "sudo apt update\nsudo apt install curl git\nsudo apt upgrade",
 "update = refresh package lists\ninstall = install packages\nupgrade = upgrade installed\nremove = uninstall\nsearch = find packages",
 "Reading package lists... Done\ncurl is already the newest version",
 "Unable to locate package: run apt update first, check spelling. dpkg lock: another apt is running, wait."),
"apk": ("Install software in Alpine Linux, including XENO Terminal Linux environment.",
 "apk update\napk add python3 git curl\napk del curl",
 "update = refresh indexes\nadd = install\ndel = remove\nsearch = find package\nupgrade = upgrade all",
 "OK: 25 MiB in 40 packages",
 "Package not found: enable community repo in /etc/apk/repositories, then apk update."),
"pkg": ("Install software in Termux on Android without root.",
 "pkg update\npkg install python git",
 "update = refresh + upgrade prompt\ninstall = install package\nsearch = find package\nuninstall = remove",
 "Reading package lists... Done",
 "Mirror error: run termux-change-repo. Storage permission: termux-setup-storage."),
"tar": ("Bundle and compress folders for backup and transfer.",
 "tar -czf backup.tar.gz folder/\ntar -xzf backup.tar.gz",
 "-c = create\n-x = extract\n-z = gzip\n-f = archive filename\n-v = verbose list",
 "folder/\nfolder/file.txt",
 "Child returned status 1: file changed while archiving or disk full. Check path exists."),
"find": ("Locate files by name, size, date or type anywhere in filesystem.",
 "find /home -name '*.pdf'\nfind . -type f -size +100M\nfind . -mtime -7",
 "-name = filename pattern\n-type f/d = file/directory\n-size +100M = bigger than 100MB\n-mtime -7 = modified last 7 days",
 "/home/user/docs/report.pdf",
 "Permission denied on system folders is normal; add 2>/dev/null to hide."),
"ps": ("See running processes, their IDs, CPU and memory use.",
 "ps aux | grep nginx\nps -ef --forest",
 "a = all users\nu = user format\nx = no terminal too\n-ef = full format",
 "user 1234 0.5 1.2 nginx: master process",
 "grep matching itself is normal; use grep '[n]ginx' trick."),
"top": ("Live view of CPU, RAM and busiest processes.",
 "top\ntop -u user",
 "-u = only one user\nPress q to quit, M sort memory, P sort CPU",
 "%Cpu(s): 5.2 us, 2.1 sy\nMiB Mem: 7800 total",
 "Terminal too small: enlarge window. Values update every few seconds."),
"df": ("Check free disk space on every filesystem.",
 "df -h\ndf -h /home",
 "-h = human readable sizes\n-T = filesystem type\n-i = inode usage",
 "/dev/sda1  100G  60G  40G  60% /",
 "100% full: find big folders with du -sh or ncdu, clear logs/cache carefully."),
"du": ("Find which folders eat disk space.",
 "du -sh /home/*\ndu -h --max-depth=1 /var",
 "-s = summary only\n-h = human sizes\n--max-depth = folder depth",
 "2.4G /home/user/Downloads",
 "Permission denied for other users folders; use sudo for system paths."),
"systemctl": ("Start, stop, enable and check services on systemd Linux.",
 "sudo systemctl restart nginx\nsystemctl status ssh\nsudo systemctl enable ssh",
 "start/stop/restart = control now\nenable/disable = at boot\nstatus = state and recent logs",
 "Active: active (running)",
 "Unit not found: package not installed or wrong name. Failed: read journalctl -u service."),
"journalctl": ("Read system and service logs on systemd Linux.",
 "journalctl -xe\njournalctl -u ssh -f\njournalctl --since today",
 "-u = one service\n-f = follow live\n-xe = explain + end\n--since = time filter",
 "sshd[1234]: Accepted password for user",
 "No entries: user may need adm/systemd-journal group or sudo."),
"ip": ("Show IP addresses, routes and network interfaces (modern ifconfig).",
 "ip a\nip route\nip link set eth0 up",
 "a = addresses\nroute = routing table\nlink = interfaces\n-s = statistics",
 "inet 192.168.1.10/24 brd 192.168.1.255 scope global eth0",
 "Operation not permitted changing settings: use sudo. In PRoot, interface changes are blocked."),
"dig": ("Query DNS records to debug domains, mail and websites.",
 "dig example.com\ndig MX example.com\ndig @1.1.1.1 example.com",
 "MX/TXT/A/AAAA = record type\n@1.1.1.1 = use this DNS server\n+short = short answer",
 "example.com. 300 IN A 93.184.216.34",
 "NXDOMAIN: domain does not exist. SERVFAIL: DNS server problem."),
"tcpdump": ("Capture packets to debug network problems on your own systems.",
 "sudo tcpdump -i eth0 port 80\nsudo tcpdump -w capture.pcap",
 "-i = interface\n-w = write pcap file\nport 80 = filter\n-n = no name resolution",
 "IP 192.168.1.10.443 > 192.168.1.5.51000: Flags [P.]",
 "Permission denied: needs root/sudo. PRoot/Android usually cannot capture raw packets."),
"openssl": ("Create certificates, test TLS, hash and encrypt data.",
 "openssl s_client -connect example.com:443\nopenssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365",
 "s_client = test TLS connection\nreq -x509 = self-signed certificate\nrand -hex 32 = random secret\ndgst -sha256 = hash file",
 "Verify return code: 0 (ok)",
 "Self-signed warning in browsers is expected for local dev certs."),
"gpg": ("Encrypt files and sign messages with public-key cryptography.",
 "gpg --gen-key\ngpg -e -r friend@example.com file.txt\ngpg -d file.txt.gpg",
 "--gen-key = create key pair\n-e = encrypt\n-r = recipient\n-d = decrypt\n-c = password encryption",
 "gpg: encrypted with 4096-bit RSA key",
 "No public key: import recipient key first. Keep private key backup safe and secret."),
"docker": ("Run apps in containers with all dependencies packaged.",
 "docker run -d -p 8080:80 nginx\ndocker ps\ndocker logs container_id",
 "run = start container\n-d = background\n-p host:container = port map\nps = list running\nimages = list images",
 "CONTAINER ID IMAGE COMMAND STATUS PORTS",
 "Permission denied docker.sock: add user to docker group and re-login. Port allocated: change host port."),
"kubectl": ("Control Kubernetes clusters: pods, services, deployments.",
 "kubectl get pods -A\nkubectl describe pod mypod\nkubectl logs mypod",
 "get = list resources\ndescribe = details + events\nlogs = container logs\napply -f = deploy YAML",
 "NAME READY STATUS RESTARTS AGE\nmypod 1/1 Running 0 5m",
 "Connection refused localhost:8080: kubeconfig/cluster not set up."),
"ansible": ("Automate server setup and deployment over SSH, no agent needed.",
 "ansible all -m ping\nansible-playbook site.yml",
 "all = target hosts group\n-m ping = test module\n-i = inventory file\n--check = dry run",
 "server1 | SUCCESS => {\"ping\": \"pong\"}",
 "UNREACHABLE: SSH key/host wrong. Permission denied: check ansible_user and sudo password flag."),
"rsync": ("Sync and backup files fast, only copying changes.",
 "rsync -av src/ dst/\nrsync -avz -e ssh folder/ user@host:/backup/",
 "-a = archive mode\n-v = verbose\n-z = compress transfer\n--delete = mirror deletions (careful)",
 "sent 1.2M bytes received 200 bytes",
 "Trailing slash matters: src/ copies contents, src copies folder itself."),
"vim": ("Powerful terminal editor available almost everywhere.",
 "vim file.txt\n:q! quit without save, :wq save+quit, i insert mode",
 "i = insert mode\nEsc = normal mode\n:wq = save quit\n:q! = quit discard\n/search = find text",
 "(full screen editor)",
 "Stuck? Press Esc then :q! Enter. Swap file warning: another vim open or crash recovery."),
"nano": ("Beginner friendly terminal editor with shortcuts shown.",
 "nano file.txt\nCtrl+O save, Ctrl+X exit",
 "Ctrl+O = write out (save)\nCtrl+X = exit\nCtrl+W = search\nCtrl+K = cut line",
 "(editor with shortcut bar)",
 "Permission denied saving system file: reopen with sudo nano."),
"tmux": ("Keep terminal sessions alive, split panes, survive disconnects.",
 "tmux new -s work\ntmux attach -t work\nCtrl+B then D detach",
 "new -s = named session\nattach -t = rejoin\nCtrl+B % = split vertical\nCtrl+B \" = split horizontal",
 "[work] 0:bash*",
 "Sessions server not found: no tmux running yet, start one."),
"screen": ("Older terminal multiplexer for detachable sessions.",
 "screen -S work\nscreen -r work\nCtrl+A then D detach",
 "-S = session name\n-r = resume\n-ls = list sessions",
 "[detached from 1234.work]",
 "No screen session: check screen -ls and exact name."),
"jq": ("Parse, filter and pretty-print JSON in terminal and scripts.",
 "jq . file.json\ncurl -s api.example.com | jq '.name'",
 ". = whole JSON\n.name = field\n[] = array items\n-r = raw string output",
 "\"example\"",
 "Parse error: input is not JSON, check curl output first."),
"ffmpeg": ("Convert, cut, compress audio and video; power behind many apps.",
 "ffmpeg -i input.mp4 output.mp3\nffmpeg -i in.mp4 -vf scale=1280:720 out.mp4",
 "-i = input file\n-vf = video filter\n-ss = start time\n-t = duration\n-c copy = no re-encode",
 "frame= 300 fps=60 time=00:00:10.00",
 "Unknown encoder: build lacks codec. File exists prompt: add -y to overwrite."),
"imagemagick": ("Convert and edit images from command line (convert/magick).",
 "magick input.png -resize 800x output.jpg\nmagick identify photo.jpg",
 "-resize 800x = width 800 keep ratio\nidentify = image info\nconvert = old command name",
 "photo.jpg JPEG 1920x1080",
 "Policy error PDF: ImageMagick security policy blocks PDF by default."),
"sqlite3": ("Lightweight SQL database in one file, used by Android apps.",
 "sqlite3 app.db \"SELECT * FROM users;\"\nsqlite3 app.db .tables",
 ".tables = list tables\n.schema = table structure\n.mode column = pretty output\n.quit = exit",
 "1|alice|alice@example.com",
 "Database locked: another process writing. No such table: check .tables spelling."),
"mysql": ("Connect to MySQL/MariaDB database servers.",
 "mysql -u root -p\nmysql -h host -u user -p dbname",
 "-u = user\n-p = ask password\n-h = host\n-e = run SQL and exit",
 "mysql> SHOW TABLES;",
 "Access denied: wrong user/password/host grant. Can't connect: server down or firewall."),
"psql": ("Connect to PostgreSQL databases.",
 "psql -U postgres\npsql -h host -U user dbname",
 "-U = user\n-h = host\n-l = list databases\n\\dt inside = list tables",
 "postgres=# SELECT version();",
 "Peer authentication failed: use correct OS user or set password auth."),
"redis-cli": ("Talk to Redis cache/database server.",
 "redis-cli ping\nredis-cli SET name xeno\nredis-cli GET name",
 "ping = health check\nSET/GET = store/read\nKEYS * = list keys (avoid on big prod)",
 "PONG",
 "Connection refused: redis-server not running."),
"nginx": ("Fast web server and reverse proxy for sites and APIs.",
 "sudo nginx -t\nsudo systemctl reload nginx",
 "-t = test config\n-s reload = reload config\n-v = version",
 "nginx: configuration file test is successful",
 "Bind 80 failed: another server using port or needs sudo. 502 Bad Gateway: backend app down."),
"apache2": ("Classic web server with .htaccess and modules.",
 "sudo apache2ctl configtest\nsudo systemctl restart apache2\na2ensite mysite.conf",
 "configtest = check config\na2ensite = enable site\na2enmod = enable module",
 "Syntax OK",
 "AH00558 hostname warning is harmless. Port 80 conflict: stop nginx or change port."),
"ufw": ("Simple firewall for Ubuntu/Debian servers.",
 "sudo ufw allow ssh\nsudo ufw allow 80/tcp\nsudo ufw enable\nsudo ufw status",
 "allow/deny = rule\nstatus = show rules\nenable = turn on (allow SSH first!)",
 "Status: active\n22/tcp ALLOW Anywhere",
 "Locked out: always allow ssh before enable on remote servers."),
"fail2ban": ("Ban IPs that brute-force SSH and other logins.",
 "sudo fail2ban-client status sshd\nsudo fail2ban-client set sshd unbanip 1.2.3.4",
 "status = jails and banned IPs\nunbanip = remove ban",
 "Currently banned: 2",
 "Jail not found: enable jail in /etc/fail2ban/jail.local and restart."),
"htop": ("Visual process monitor, easier than top.",
 "htop\nF6 sort, F9 kill, q quit",
 "F6 = sort column\nF9 = kill process\n/ = search process\nq = quit",
 "(colorful process list with bars)",
 "Mouse may not work in some terminals; use keyboard."),
"ncdu": ("Find big folders with interactive disk usage explorer.",
 "ncdu /home\nncdu -x /",
 "-x = one filesystem only\nd = delete selected (careful)\nq = quit",
 "Total disk usage: 20 GiB",
 "Slow on huge folders; let scan finish."),
"fzf": ("Fuzzy find files, history and anything from lists.",
 "fzf\nvim $(fzf)\nhistory | fzf",
 "Type to filter, Enter select, Esc cancel\nCtrl+R integration for history",
 "src/main.py",
 "Empty list: no files in folder or input empty."),
"ripgrep": ("Search code and text much faster than grep, respects .gitignore.",
 "rg 'TODO' .\nrg -i 'error' /var/log",
 "-i = ignore case\n-n = line numbers (default)\n--hidden = include hidden\n-t py = only Python files",
 "src/app.py:42: # TODO fix",
 "No matches exit code 1 is normal in scripts."),
"fd": ("Fast, friendly find replacement for files.",
 "fd pattern\nfd -e pdf /home",
 "-e = extension\n-H = hidden files\n-t f = files only",
 "docs/report.pdf",
 "Command may be fdfind on Debian/Ubuntu."),
"bat": ("cat with syntax highlighting and line numbers.",
 "bat file.py\nbat -A file.txt",
 "-A = show invisible characters\n--style=plain = plain output",
 "(highlighted code with numbers)",
 "Command may be batcat on Debian/Ubuntu."),
"exiftool": ("Read and remove photo/file metadata (privacy important).",
 "exiftool photo.jpg\nexiftool -all= photo.jpg",
 "-all= = remove all metadata\n-GPSPosition = show GPS\nCreate backup copy by default",
 "GPS Position: 23.46, 91.18",
 "Original file kept as photo.jpg_original; delete after checking."),
"hashcat": ("Audit password hash strength on hashes you own, GPU accelerated.",
 "hashcat -m 0 hashes.txt rockyou.txt\nhashcat --benchmark",
 "-m 0 = MD5 mode\n-m 1000 = NTLM\n-a 0 = dictionary attack\n--show = show cracked",
 "Status: Cracked",
 "No OpenCL device: install GPU drivers or use CPU runtime. Only audit your own hashes."),
"john": ("Audit password hashes you own with dictionary/rules.",
 "john hashes.txt\njohn --show hashes.txt",
 "--wordlist = dictionary\n--rules = mangling rules\n--show = cracked results",
 "password123 (user1)",
 "No password hashes loaded: format not recognized, specify --format."),
"hydra": ("Test login strength on your own servers (authorized only).",
 "hydra -l admin -P passwords.txt ssh://192.168.1.10",
 "-l = one login, -L = login list\n-P = password list\nssh:// = service target",
 "[22][ssh] host: 192.168.1.10 login: admin password: ...",
 "Account lockout risk: use slow rate and only systems you own/are hired to test."),
"sqlmap": ("Test your own web apps for SQL injection (authorized only).",
 "sqlmap -u 'http://localhost/page?id=1' --batch --dbs",
 "-u = target URL with parameter\n--batch = no questions\n--dbs = list databases\n--level/--risk = test depth",
 "available databases [2]: information_schema, appdb",
 "No injectable parameter: app may be safe or need login cookie via --cookie."),
"aircrack-ng": ("Audit Wi-Fi password strength on your own network.",
 "aircrack-ng -w rockyou.txt capture.cap",
 "-w = wordlist\ncapture.cap = handshake capture from your own router",
 "KEY FOUND! [ password ]",
 "No handshake in capture: recapture on your own network. Only test networks you own."),
"wireshark": ("Graphical packet analysis for network debugging and forensics.",
 "wireshark\ntshark -r capture.pcap",
 "Display filter: http, dns, ip.addr==1.1.1.1\nFollow TCP Stream for conversations",
 "(packet list with protocol colors)",
 "No interfaces: add user to wireshark group or run dumpcap with permissions."),
"strace": ("Trace system calls to debug why programs fail.",
 "strace ./program\nstrace -f -e openat ls",
 "-f = follow child processes\n-e = filter syscalls\n-o file = save trace",
 "openat(AT_FDCWD, 'config.txt', O_RDONLY) = -1 ENOENT",
 "Huge output: filter with -e. PRoot may block ptrace."),
"lsof": ("List open files and which process uses a port.",
 "lsof -i :8080\nlsof -u user",
 "-i :port = network port users\n-u = by user\n-p = by process id",
 "node 1234 user TCP *:8080 (LISTEN)",
 "Permission denied for other users processes; use sudo."),
"netstat": ("Legacy view of ports and connections (ss is modern).",
 "netstat -tuln\nnetstat -an | grep ESTABLISHED",
 "-t tcp, -u udp, -l listening, -n numeric\n-p = process (sudo)",
 "tcp 0 0 0.0.0.0:22 LISTEN",
 "Command not found: install net-tools or use ss."),
"ss": ("Modern socket statistics: listening ports and connections.",
 "ss -tulnp\nss -tn state established",
 "-t tcp, -u udp, -l listening, -n numeric, -p process",
 "LISTEN 0 4096 0.0.0.0:22 users:((sshd))",
 "Process names need sudo for other users."),
"crontab": ("Schedule recurring tasks: backups, updates, scripts.",
 "crontab -e\ncrontab -l\n0 2 * * * /home/user/backup.sh",
 "Fields: minute hour day month weekday\n0 2 * * * = daily 02:00\n*/15 * * * * = every 15 minutes",
 "crontab: installing new crontab",
 "Script works manually but not cron: use full paths, cron PATH is small."),
"ffmpeg": ("Convert, cut, compress audio and video; power behind many apps.",
 "ffmpeg -i input.mp4 output.mp3\nffmpeg -i in.mp4 -vf scale=1280:720 out.mp4",
 "-i = input file\n-vf = video filter\n-ss = start time\n-t = duration\n-c copy = no re-encode",
 "frame= 300 fps=60 time=00:00:10.00",
 "Unknown encoder: build lacks codec. File exists prompt: add -y to overwrite."),
"adb": ("Control Android phones from computer: install, debug, shell.",
 "adb devices\nadb install app.apk\nadb shell getprop ro.build.version.release",
 "devices = connected phones\ninstall = install APK\nshell = phone shell\nlogcat = phone logs",
 "List of devices attached\nR5CX123 device",
 "unauthorized: accept RSA prompt on phone. No devices: enable USB debugging, check cable/driver."),
"proot-distro": ("Install real Linux distros inside Termux without root.",
 "proot-distro install ubuntu\nproot-distro login ubuntu",
 "install = download distro\nlogin = enter distro\nlist = available distros\nremove = delete distro",
 "root@localhost:~#",
 "Slow IO is normal in PRoot. Kernel features and systemd do not work."),
"termux": ("Android terminal with Linux packages, no root needed.",
 "pkg update && pkg upgrade\npkg install python git curl\ntermux-setup-storage",
 "pkg = package manager\ntermux-setup-storage = access /sdcard\nLong-press for extra keys settings",
 "$ whoami\nu0_a123",
 "Play Store version is outdated; use F-Droid/GitHub builds. Android may kill background sessions: disable battery optimization."),
}
# fix duplicate ffmpeg key note: dict keeps last, fine

ROOT_CATS = {"Root Tools","Penetration Testing"}
ROOT_TOOLS = {"tcpdump","wireshark","tshark","aircrack-ng","airmon-ng","airodump-ng","wifite","ettercap","bettercap","iptables","nft","ufw","masscan","zmap","arp-scan","netdiscover","kismet","reaver","hping3","iftop","nethogs","bandwhich","iptraf-ng","pktstat","darkstat","ntopng","responder","yersinia","scapy","nemesis","fail2ban","rkhunter","chkrootkit","lynis","aide","auditd","suricata","snort","zeek","dmidecode","smartctl","hdparm","ethtool","iw","conntrack","lsns"}
AUTH_CATS = {"Cybersecurity","Ethical Hacking","Web Security","Penetration Testing"}
OFFICIAL = {
"nmap":"https://nmap.org","curl":"https://curl.se","wget":"https://www.gnu.org/software/wget/",
"git":"https://git-scm.com","python3":"https://www.python.org","node":"https://nodejs.org",
"docker":"https://www.docker.com","kubectl":"https://kubernetes.io","ansible":"https://www.ansible.com",
"nginx":"https://nginx.org","openssl":"https://www.openssl.org","wireshark":"https://www.wireshark.org",
"metasploit":"https://www.metasploit.com","sqlmap":"https://sqlmap.org","hashcat":"https://hashcat.net",
"john":"https://www.openwall.com/john/","hydra":"https://github.com/vanhauser-thc/thc-hydra",
"ffmpeg":"https://ffmpeg.org","vim":"https://www.vim.org","neovim":"https://neovim.io",
"tmux":"https://github.com/tmux/tmux","postgresql":"https://www.postgresql.org",
"mysql":"https://www.mysql.com","mongodb":"https://www.mongodb.com","redis":"https://redis.io",
"termux":"https://termux.dev","adb":"https://developer.android.com/tools/adb",
}

def esc(s):
    return s.replace("\\","\\\\").replace('"','\\"').replace("$","\\$").replace("\n","\\n")

def install_cmds(pkg):
    if pkg == "-":
        return "Usually preinstalled (coreutils / shell builtin). If missing, it comes with your base system."
    if pkg.startswith("pip:"):
        p = pkg[4:]; return f"pip install {p}   (inside a Python venv)"
    if pkg.startswith("npm:"):
        p = pkg[4:]; return f"npm install -g {p}   (or npm install {p} in a project)"
    if pkg.startswith("gem:"):
        p = pkg[4:]; return f"gem install {p}"
    return (f"Debian/Ubuntu/Kali: sudo apt update && sudo apt install {pkg}\n"
            f"Alpine (XENO Terminal Linux): apk add {pkg}\n"
            f"Termux (Android): pkg install {pkg}\n"
            f"Note: package name can differ per distro; search first if not found.")

def uninstall_cmd(pkg):
    if pkg == "-": return "Built-in/core tool: do not remove; it is part of the base system."
    if pkg.startswith("pip:"): return f"pip uninstall {pkg[4:]}"
    if pkg.startswith("npm:"): return f"npm uninstall -g {pkg[4:]}"
    if pkg.startswith("gem:"): return f"gem uninstall {pkg[4:]}"
    return f"Debian/Ubuntu/Kali: sudo apt remove {pkg}\nAlpine: apk del {pkg}\nTermux: pkg uninstall {pkg}"

def main():
    tools = []
    for cat, items in CATS.items():
        names = [i.split("|")[0] for i in items]
        for idx, line in enumerate(items):
            parts = line.split("|")
            name, pkg, desc = [p.strip() for p in parts[:3]]
            kw = parts[-1].strip()
            usage = "|".join(parts[3:-1]).strip() if len(parts) > 4 else ""
            related = ", ".join(n for j, n in enumerate(names) if j != idx)[:]
            rel = ", ".join(names[max(0,idx-2):idx] + names[idx+1:idx+3])
            root = name in ROOT_TOOLS or cat in ROOT_CATS
            det = DETAILS.get(name)
            if det:
                why, adv, params, output, errors = det
            else:
                why = f"Useful in {cat.lower()} work: {desc[0].lower()+desc[1:] if desc else ''}."
                adv = usage + " --help   (see all options)\nman " + name.split()[0] + "   (full manual, if installed)"
                params = "Run '" + usage.split()[0] + " --help' to see every parameter with explanation.\nCommon pattern: command [options] [target/file]. Options starting with - change behavior."
                output = "Output depends on target/files. Run the basic command on a safe test file/host first and compare."
                errors = ("command not found: install it first (see Installation), check spelling/PATH. "
                          "Permission denied: file/service needs owner or sudo; in PRoot/Android some kernel features are unavailable. "
                          "Check '" + usage.split()[0] + " --help' and man page for correct syntax.")
            if cat in AUTH_CATS:
                why += " AUTHORIZED USE ONLY: use on your own systems or with written permission (lab/CTF/your network)."
            android = ("Works in Termux/PRoot Linux on Android for most features" if not root else
                       "Needs root or raw network/kernel access: limited or blocked in PRoot/Termux without root; rooted Android may work")
            tools.append(dict(name=name, cat=cat, pkg=pkg, desc=desc, usage=usage, kw=kw,
                              why=why, adv=adv, params=params, output=output, errors=errors,
                              root=root, android=android, related=rel,
                              official=OFFICIAL.get(name, "Search the official project site / your distro package page for " + name),
                              install=install_cmds(pkg), uninstall=uninstall_cmd(pkg)))
    out = []
    out.append("package com.xeno.linuxguide\n")
    out.append("data class Tool(val name:String,val cat:String,val pkg:String,val desc:String,val usage:String,val kw:String,"
               "val why:String,val adv:String,val params:String,val output:String,val errors:String,val root:Boolean,"
               "val android:String,val related:String,val official:String,val install:String,val uninstall:String)\n")
    out.append("object ToolDb {\nval categories = listOf(" + ",".join('"%s"' % esc(c) for c in CATS) + ")\n")
    out.append("val tools: List<Tool> = listOf(\n")
    for t in tools:
        fields = [t["name"],t["cat"],t["pkg"],t["desc"],t["usage"],t["kw"],t["why"],t["adv"],t["params"],
                  t["output"],t["errors"]]
        s = ",".join('"%s"' % esc(f) for f in fields)
        s += "," + ("true" if t["root"] else "false")
        s += "," + ",".join('"%s"' % esc(t[k]) for k in ["android","related","official","install","uninstall"])
        out.append("Tool(" + s + "),\n")
    out.append(")\n}\n")
    path = "app/src/main/java/com/xeno/linuxguide/Tools.kt"
    open(path, "w").write("".join(out))
    uniq = len(set(t["name"] for t in tools))
    print(f"tools entries={len(tools)} unique={uniq} categories={len(CATS)} detailed={len(DETAILS)} -> {path}")

if __name__ == "__main__":
    main()
