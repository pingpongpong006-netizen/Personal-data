# Defensive Cybersecurity - Complete Guide

## Cyber AI Philosophy - Defensive Only

**IMPORTANT: This AI is DEFENSIVE, NOT offensive**

### What Cyber AI Does:
- ✔ Threat Intelligence Collection
- ✔ Log Analysis and Pattern Detection
- ✔ Evidence Collection for Forensics
- ✔ Attack Blocking and Prevention
- ✔ System Protection and Hardening

### What Cyber AI Does NOT Do:
- ❌ Hack back attackers
- ❌ Launch offensive attacks
- ❌ Exploit vulnerabilities offensively
- ❌ Perform unauthorized access

---

## 1. Threat Intelligence Collection

### What is Threat Intelligence?
Threat intelligence is information about threats and threat actors that helps organizations protect themselves.

### Types of Threat Intelligence

**Strategic Intelligence:**
- High-level trends and patterns
- For executive decision-making
- Long-term threat landscape

**Tactical Intelligence:**
- TTPs (Tactics, Techniques, Procedures)
- How attackers operate
- Defense improvement

**Operational Intelligence:**
- Specific attack details
- Immediate threat response
- Attack attribution

**Technical Intelligence:**
- IOCs (Indicators of Compromise)
- Malware signatures
- IP addresses, domains, hashes

### Indicators of Compromise (IOCs)

**Network IOCs:**
- Malicious IP addresses
- Command & Control domains
- Suspicious URLs
- Unusual DNS queries
- Abnormal traffic patterns

**Host IOCs:**
- File hashes (MD5, SHA1, SHA256)
- Malicious file names
- Registry modifications
- Scheduled tasks
- Unusual processes

**Email IOCs:**
- Phishing sender addresses
- Malicious attachments
- Suspicious links
- Header anomalies

### Threat Intelligence Sources

**Open Source (OSINT):**
- VirusTotal - File/URL analysis
- AbuseIPDB - IP reputation
- Shodan - Internet device search
- AlienVault OTX - Threat sharing
- MISP - Threat intel platform

**Commercial Feeds:**
- Recorded Future
- Mandiant Threat Intelligence
- CrowdStrike Intelligence
- Proofpoint Threat Intel

**Government Sources:**
- CISA Alerts
- FBI IC3
- National CERTs
- ISACs (Industry Sharing)

### Threat Intelligence Platforms

**MISP (Malware Information Sharing Platform):**
- Open source
- IOC sharing
- Community driven
- STIX/TAXII support

**OpenCTI:**
- Open source platform
- Knowledge graph
- STIX2 native
- Connector ecosystem

**TheHive + Cortex:**
- Incident response platform
- Automated analysis
- Playbook execution

---

## 2. Log Analysis and Pattern Detection

### What is Log Analysis?
Examining logs from various sources to detect security events, anomalies, and threats.

### Types of Logs

**Network Logs:**
- Firewall logs - Connection attempts
- IDS/IPS logs - Intrusion alerts
- DNS logs - Domain queries
- Proxy logs - Web traffic
- VPN logs - Remote access
- NetFlow - Traffic metadata

**System Logs:**
- Windows Security Event Log
- Windows System Event Log
- Linux auth.log/secure
- Linux syslog/messages
- Process execution logs
- File access logs

**Application Logs:**
- Web server (Apache, Nginx, IIS)
- Database (SQL Server, MySQL, PostgreSQL)
- Email server logs
- Custom application logs
- API access logs

### SIEM (Security Information and Event Management)

**Popular SIEM Solutions:**
- Splunk - Enterprise SIEM
- Elastic Security (ELK Stack)
- Microsoft Sentinel
- IBM QRadar
- Wazuh (Open Source)
- Graylog (Open Source)

**SIEM Use Cases:**
- Log aggregation and correlation
- Real-time alerting
- Threat detection rules
- Compliance reporting
- Incident investigation
- User behavior analytics

### Pattern Detection Examples

**Brute Force Detection:**
- Multiple failed logins (>5 in 5 minutes)
- Same source IP, different usernames
- After-hours login attempts
- Geographic impossibility

**Malware Indicators:**
- Connections to known C2 domains
- Unusual process execution
- Registry persistence mechanisms
- Large outbound data transfers
- Encoded PowerShell commands

**Data Exfiltration:**
- Large file uploads
- Unusual cloud storage access
- DNS tunneling patterns
- After-hours bulk downloads
- Encrypted traffic to unknown IPs

### Detection Rules Examples

**Failed Login Alert:**
```
Condition: EventID=4625 count > 5 in 5 minutes
Fields: Source IP, Username, Time
Action: Alert SOC, Add to watchlist
```

**Suspicious PowerShell:**
```
Condition: Process=powershell.exe AND 
           (CommandLine contains "encoded" OR 
            CommandLine contains "hidden" OR
            CommandLine contains "bypass")
Action: Alert HIGH, Capture command
```

**Outbound C2 Detection:**
```
Condition: DNS query matches threat intel list
Action: Block, Alert, Investigate
```

---

## 3. Evidence Collection (Digital Forensics)

### Forensic Principles

**Order of Volatility:**
1. CPU registers, cache
2. Memory (RAM)
3. Network state
4. Running processes
5. Disk (HDD/SSD)
6. Backup media
7. Printouts

**Chain of Custody:**
- Document who handled evidence
- When it was collected
- How it was stored
- All access logged
- Hash verification

### Memory Forensics

**Why Memory is Important:**
- Running malware visible
- Encryption keys in memory
- Network connections
- Injected code
- User activity

**Memory Acquisition Tools:**
- WinPmem (Windows)
- LiME (Linux)
- FTK Imager
- Belkasoft RAM Capturer

**Memory Analysis Tools:**
- Volatility Framework
- Rekall
- MemProcFS

**Common Memory Artifacts:**
- Process list and history
- Network connections
- Loaded DLLs
- Registry hives
- Clipboard data
- Command history

### Disk Forensics

**Disk Imaging:**
- Create bit-for-bit copy
- Use write-blockers
- Verify with hash
- Preserve original

**Disk Forensic Tools:**
- FTK Imager (Imaging)
- Autopsy (Analysis)
- EnCase (Enterprise)
- X-Ways Forensics
- KAPE (Artifact Collection)

**Windows Artifacts:**
- Event logs
- Registry hives
- Prefetch files
- NTFS MFT
- Browser history
- $I30 index
- USB history
- Recent files

**Linux Artifacts:**
- /var/log/ files
- .bash_history
- /etc/passwd, shadow
- Cron jobs
- SSH keys
- /tmp directory

### Network Forensics

**Network Evidence:**
- Packet captures (PCAP)
- NetFlow data
- Firewall logs
- IDS/IPS alerts
- DNS query logs
- Proxy logs

**Network Forensic Tools:**
- Wireshark
- tcpdump
- NetworkMiner
- Zeek (Bro)
- Arkime (Moloch)

---

## 4. Attack Blocking

### Firewall Blocking

**Linux iptables:**
```bash
# Block single IP
iptables -A INPUT -s 192.168.1.100 -j DROP

# Block subnet
iptables -A INPUT -s 10.0.0.0/8 -j DROP

# Block port
iptables -A INPUT -p tcp --dport 4444 -j DROP

# Save rules
iptables-save > /etc/iptables.rules
```

**Windows Firewall:**
```powershell
# Block IP
New-NetFirewallRule -DisplayName "Block Attacker" -Direction Inbound -RemoteAddress 1.2.3.4 -Action Block

# Block port
New-NetFirewallRule -DisplayName "Block Port" -Direction Inbound -LocalPort 4444 -Protocol TCP -Action Block
```

### Automated Blocking with Fail2Ban

**Configuration:**
```
[sshd]
enabled = true
port = ssh
filter = sshd
logpath = /var/log/auth.log
maxretry = 5
bantime = 3600
```

**Commands:**
```bash
# Check status
fail2ban-client status sshd

# Unban IP
fail2ban-client set sshd unbanip 1.2.3.4

# Ban IP manually
fail2ban-client set sshd banip 1.2.3.4
```

### WAF (Web Application Firewall)

**ModSecurity Rules:**
```
# Block SQL Injection
SecRule ARGS "@rx select.+from" "id:1001,deny,status:403,msg:'SQL Injection'"

# Block XSS
SecRule ARGS "@rx <script" "id:1002,deny,status:403,msg:'XSS Attack'"
```

**Common WAFs:**
- ModSecurity (Open Source)
- AWS WAF
- Cloudflare WAF
- Imperva WAF
- F5 Advanced WAF

### DNS Blocking

**Pi-hole:**
```bash
# Add domain to blocklist
pihole -b malicious-domain.com

# Whitelist domain
pihole -w safe-domain.com
```

**Corporate DNS:**
- Cisco Umbrella
- Infoblox
- Quad9 (9.9.9.9)
- Cloudflare Gateway

### IDS/IPS Blocking

**Snort Rules:**
```
# Alert on SQL injection
alert tcp any any -> any 80 (msg:"SQL Injection"; content:"UNION SELECT"; nocase; sid:1001;)

# Drop malware traffic
drop tcp any any -> any any (msg:"Malware C2"; content:"malware-c2.com"; sid:1002;)
```

**Suricata Rules:**
```
drop http any any -> any any (msg:"Malicious Domain"; http.host; content:"evil.com"; sid:1003;)
```

---

## 5. System Protection

### Operating System Hardening

**Windows Hardening:**
- Enable Windows Defender
- Configure Windows Firewall
- Disable SMBv1
- Enable audit logging
- Use AppLocker
- Implement LAPS
- Enable Credential Guard

**Linux Hardening:**
- Update regularly
- Disable root SSH
- Configure iptables/nftables
- Enable SELinux/AppArmor
- Remove unnecessary services
- Set file permissions
- Use sudo properly

### Endpoint Protection

**EDR (Endpoint Detection and Response):**
- CrowdStrike Falcon
- Microsoft Defender ATP
- Carbon Black
- SentinelOne
- Cybereason

**Antivirus:**
- Windows Defender
- Malwarebytes
- ClamAV (Linux)
- Sophos
- ESET

### Network Security

**Segmentation:**
- VLANs for different zones
- Micro-segmentation
- Zero trust architecture
- East-west traffic control

**Monitoring:**
- IDS/IPS deployment
- NetFlow analysis
- Full packet capture
- DNS monitoring
- SSL/TLS inspection

### Backup and Recovery

**3-2-1 Rule:**
- 3 copies of data
- 2 different media
- 1 offsite location

**Backup Solutions:**
- Veeam
- Acronis
- Commvault
- restic (Open Source)
- Duplicati (Open Source)

### Vulnerability Management

**Vulnerability Scanners:**
- Nessus
- OpenVAS
- Qualys
- Rapid7 Nexpose
- Microsoft Defender VM

**Patch Management:**
- Windows Update / WSUS
- Linux package managers
- Patch Tuesday
- Emergency patching
- Vulnerability prioritization

---

## Summary - Defensive Security Mindset

### The Defender's Creed:
1. **Detect** - Find threats early
2. **Protect** - Block and prevent
3. **Respond** - Act quickly
4. **Recover** - Restore operations
5. **Learn** - Improve continuously

### Key Principles:
- Defense in Depth - Multiple layers
- Least Privilege - Minimal access
- Zero Trust - Verify everything
- Assume Breach - Plan for compromise
- Continuous Monitoring - Always watching

**Remember: We defend, we don't attack back!**
