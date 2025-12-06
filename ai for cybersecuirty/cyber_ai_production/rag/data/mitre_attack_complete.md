# MITRE ATT&CK Framework - Complete Knowledge Base

## Overview

MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) is a globally-accessible knowledge base of adversary tactics and techniques based on real-world observations. It is used for threat modeling, detection development, and security assessments.

---

## 🎯 ATT&CK Tactics (The "Why")

### TA0001 - Initial Access
Getting into the target network.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1566 | Phishing | Emails with malicious attachments or links |
| T1566.001 | Spearphishing Attachment | Targeted emails with malicious files |
| T1566.002 | Spearphishing Link | Targeted emails with malicious URLs |
| T1190 | Exploit Public-Facing Application | Exploiting vulnerabilities in web apps |
| T1133 | External Remote Services | Using VPN, RDP, Citrix for access |
| T1078 | Valid Accounts | Using stolen/compromised credentials |
| T1195 | Supply Chain Compromise | Compromising software/hardware supply chain |
| T1189 | Drive-by Compromise | Visiting compromised websites |
| T1199 | Trusted Relationship | Abusing partner/vendor access |

**Detection:**
- Monitor email attachments and links
- Log external remote connections
- Track authentication anomalies
- Web application firewall alerts

---

### TA0002 - Execution
Running malicious code on target systems.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1059 | Command and Scripting Interpreter | PowerShell, cmd, bash, Python |
| T1059.001 | PowerShell | Windows PowerShell execution |
| T1059.003 | Windows Command Shell | cmd.exe usage |
| T1059.005 | Visual Basic | VBScript, VBA macros |
| T1059.007 | JavaScript | JS execution in browsers/engines |
| T1204 | User Execution | Tricking users to run malware |
| T1053 | Scheduled Task/Job | Cron jobs, Windows Task Scheduler |
| T1569 | System Services | Service execution |
| T1047 | Windows Management Instrumentation | WMI for remote execution |

**Detection:**
- Script block logging (PowerShell)
- Command-line auditing
- Process creation monitoring
- WMI activity logging

---

### TA0003 - Persistence
Maintaining access across restarts and credential changes.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1547 | Boot or Logon Autostart | Registry run keys, startup folders |
| T1547.001 | Registry Run Keys | HKLM/HKCU Run keys |
| T1053 | Scheduled Task/Job | Persistent scheduled tasks |
| T1136 | Create Account | Creating new user accounts |
| T1543 | Create/Modify System Process | Malicious services |
| T1546 | Event Triggered Execution | WMI subscriptions, accessibility features |
| T1098 | Account Manipulation | Adding credentials to accounts |
| T1505 | Server Software Component | Web shells, IIS modules |
| T1574 | Hijack Execution Flow | DLL hijacking, path interception |

**Detection:**
- Monitor registry changes (Run keys)
- Track scheduled task creation
- Alert on new user accounts
- Service creation logging
- Startup folder monitoring

**Registry Persistence Locations:**
```
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce
HKLM\SYSTEM\CurrentControlSet\Services
```

---

### TA0004 - Privilege Escalation
Gaining higher-level permissions.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1548 | Abuse Elevation Control | UAC bypass, sudo exploitation |
| T1134 | Access Token Manipulation | Token impersonation, theft |
| T1068 | Exploitation for Privilege Escalation | Kernel exploits |
| T1055 | Process Injection | Injecting code into privileged processes |
| T1078 | Valid Accounts | Using admin credentials |
| T1547 | Boot or Logon Autostart | Elevated persistence |
| T1574 | Hijack Execution Flow | DLL hijacking with elevated process |
| T1037 | Boot or Logon Initialization Scripts | Logon scripts |

**Windows Privilege Escalation Vectors:**
- Unquoted service paths
- Weak service permissions
- AlwaysInstallElevated
- Stored credentials
- Kernel vulnerabilities
- Token impersonation

**Linux Privilege Escalation Vectors:**
- SUID/SGID binaries
- Sudo misconfigurations
- Cron job abuse
- Kernel exploits
- Writable /etc/passwd
- Capabilities abuse

**Detection:**
- Process creation with elevated privileges
- UAC bypass patterns
- Token manipulation events
- Suspicious service modifications

---

### TA0005 - Defense Evasion
Avoiding detection by security tools.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1070 | Indicator Removal | Clearing logs, timestomping |
| T1070.001 | Clear Windows Event Logs | Deleting security logs |
| T1027 | Obfuscated Files or Information | Encoding, encryption |
| T1055 | Process Injection | Hiding in legitimate processes |
| T1036 | Masquerading | Renaming to look legitimate |
| T1562 | Impair Defenses | Disabling security tools |
| T1112 | Modify Registry | Hiding in registry |
| T1140 | Deobfuscate/Decode | Runtime decoding |
| T1218 | Signed Binary Proxy Execution | LOLBins (living off the land) |
| T1497 | Virtualization/Sandbox Evasion | Detecting analysis environments |

**Common LOLBins (Living Off the Land Binaries):**
- certutil.exe - Download files
- mshta.exe - Execute HTA files
- regsvr32.exe - Execute scripts
- rundll32.exe - Execute DLLs
- wmic.exe - Remote execution
- msiexec.exe - Install packages

**Detection:**
- Log clearing events (Event ID 1102)
- Unusual parent-child process relationships
- LOLBin execution with suspicious parameters
- AV/EDR tampering attempts

---

### TA0006 - Credential Access
Stealing credentials and authentication material.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1003 | OS Credential Dumping | Dumping password hashes |
| T1003.001 | LSASS Memory | Extracting from LSASS process |
| T1003.002 | Security Account Manager | SAM database extraction |
| T1003.003 | NTDS | Active Directory database |
| T1110 | Brute Force | Password guessing attacks |
| T1555 | Credentials from Password Stores | Browser passwords, keychains |
| T1552 | Unsecured Credentials | Files, registry, environment variables |
| T1558 | Steal or Forge Kerberos Tickets | Kerberoasting, Golden Ticket |
| T1539 | Steal Web Session Cookie | Session hijacking |
| T1557 | Adversary-in-the-Middle | LLMNR/NBT-NS poisoning |

**Credential Storage Locations (Windows):**
- LSASS process memory
- SAM database (C:\Windows\System32\config\SAM)
- NTDS.dit (Domain Controllers)
- LSA Secrets
- Cached domain credentials
- Browser password stores

**Detection:**
- LSASS access by unusual processes
- SAM/NTDS access attempts
- Multiple failed login attempts
- Kerberos anomalies (TGS requests)
- Credential file access

---

### TA0007 - Discovery
Learning about the environment.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1087 | Account Discovery | Finding user accounts |
| T1082 | System Information Discovery | OS, hardware info |
| T1083 | File and Directory Discovery | Browsing file systems |
| T1046 | Network Service Scanning | Port scanning |
| T1135 | Network Share Discovery | Finding shared folders |
| T1069 | Permission Groups Discovery | Finding admin groups |
| T1018 | Remote System Discovery | Finding other hosts |
| T1057 | Process Discovery | Running processes |
| T1012 | Query Registry | Reading registry |

**Common Discovery Commands (Windows):**
```
whoami /all
net user
net group "Domain Admins" /domain
net share
ipconfig /all
systeminfo
tasklist
nltest /dclist:
```

**Detection:**
- Unusual reconnaissance commands
- Enumeration tool signatures
- Port scanning activity
- LDAP query spikes

---

### TA0008 - Lateral Movement
Moving through the network to other systems.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1021 | Remote Services | RDP, SSH, SMB, WinRM |
| T1021.001 | Remote Desktop Protocol | RDP lateral movement |
| T1021.002 | SMB/Windows Admin Shares | PsExec-style movement |
| T1021.006 | Windows Remote Management | WinRM/PowerShell Remoting |
| T1570 | Lateral Tool Transfer | Moving tools to other systems |
| T1550 | Use Alternate Authentication | Pass-the-Hash, Pass-the-Ticket |
| T1563 | Remote Service Session Hijacking | RDP hijacking |

**Pass-the-Hash/Pass-the-Ticket:**
Attackers use stolen NTLM hashes or Kerberos tickets to authenticate without knowing passwords.

**Detection:**
- Unusual RDP/SMB connections
- Admin share access from workstations
- NTLM authentication anomalies
- Type 3 logins from unexpected sources
- Lateral tool transfer (executables copied to remote systems)

---

### TA0009 - Collection
Gathering data of interest.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1560 | Archive Collected Data | Compressing before exfil |
| T1119 | Automated Collection | Scripts to gather data |
| T1115 | Clipboard Data | Capturing clipboard contents |
| T1005 | Data from Local System | Searching local files |
| T1039 | Data from Network Shared Drive | Accessing file shares |
| T1025 | Data from Removable Media | USB drives |
| T1114 | Email Collection | Accessing mailboxes |
| T1113 | Screen Capture | Screenshots |
| T1056 | Input Capture | Keylogging |

**Detection:**
- Large file archiving (rar, zip, 7z)
- Unusual file access patterns
- Bulk email access
- Keylogger indicators

---

### TA0010 - Exfiltration
Stealing data out of the network.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1041 | Exfiltration Over C2 Channel | Using existing C2 |
| T1048 | Exfiltration Over Alternative Protocol | DNS, ICMP, HTTPS |
| T1567 | Exfiltration Over Web Service | Cloud storage, Pastebin |
| T1052 | Exfiltration Over Physical Medium | USB drives |
| T1537 | Transfer Data to Cloud Account | Cloud sync services |

**Detection:**
- Large outbound data transfers
- Unusual upload destinations
- DNS exfiltration patterns
- After-hours data movement

---

### TA0011 - Command and Control (C2)
Communicating with compromised systems.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1071 | Application Layer Protocol | HTTP, HTTPS, DNS, SMTP |
| T1071.001 | Web Protocols | HTTP/HTTPS C2 |
| T1071.004 | DNS | DNS-based C2 |
| T1573 | Encrypted Channel | HTTPS, custom encryption |
| T1572 | Protocol Tunneling | Tunneling through allowed protocols |
| T1090 | Proxy | Using proxies to hide C2 |
| T1095 | Non-Application Layer Protocol | ICMP, raw sockets |
| T1102 | Web Service | Using legitimate services (Twitter, GitHub) |
| T1568 | Dynamic Resolution | Domain generation algorithms (DGA) |

**C2 Indicators:**
- Beaconing patterns (regular intervals)
- Long-duration connections
- High DNS query volume
- Unusual user-agents
- Connections to newly registered domains

**Detection:**
- Network traffic analysis
- DNS query monitoring
- Beacon detection
- JA3/JA3S fingerprinting
- Unusual certificate usage

---

### TA0040 - Impact
Disrupting, destroying, or manipulating systems and data.

**Key Techniques:**

| Technique ID | Name | Description |
|-------------|------|-------------|
| T1486 | Data Encrypted for Impact | Ransomware |
| T1485 | Data Destruction | Wiping data |
| T1489 | Service Stop | Stopping critical services |
| T1490 | Inhibit System Recovery | Deleting backups, shadow copies |
| T1491 | Defacement | Website defacement |
| T1498 | Network Denial of Service | DDoS attacks |
| T1496 | Resource Hijacking | Cryptomining |

**Detection:**
- Mass file encryption (ransomware)
- Shadow copy deletion (vssadmin delete shadows)
- Backup destruction
- Service termination

---

## 🚨 Attack Indicators (IOCs)

### Suspicious Windows Event Logs

| Event ID | Log | Significance |
|----------|-----|--------------|
| 4624 | Security | Successful logon |
| 4625 | Security | Failed logon (brute force indicator) |
| 4672 | Security | Special privileges assigned (admin logon) |
| 4688 | Security | Process creation (with command line) |
| 4698 | Security | Scheduled task created |
| 4720 | Security | User account created |
| 4728 | Security | Member added to security-enabled global group |
| 4732 | Security | Member added to local group |
| 1102 | Security | Audit log cleared (cover tracks) |
| 4104 | PowerShell | Script block logging |
| 4103 | PowerShell | Module logging |
| 7045 | System | New service installed |
| 1 | Sysmon | Process creation |
| 3 | Sysmon | Network connection |
| 7 | Sysmon | Image loaded (DLL) |
| 8 | Sysmon | CreateRemoteThread (injection) |
| 10 | Sysmon | Process access (credential dumping) |
| 11 | Sysmon | File creation |
| 13 | Sysmon | Registry value set |
| 22 | Sysmon | DNS query |

### Network Anomaly Indicators

**DNS Tunneling Patterns:**
- High volume of DNS queries to single domain
- Unusually long subdomain names (encoded data)
- TXT record queries with large responses
- Consistent query patterns (beaconing)
- Queries to newly registered domains
- High entropy in subdomain names

**DNS Tunneling Detection:**
```
Indicators:
- Subdomain length > 50 characters
- High query frequency to same domain
- TXT record response > 512 bytes
- Non-standard characters in queries
- Low TTL values
```

**Brute Force Patterns:**
- Multiple failed logins from same source
- Sequential username attempts
- Password spraying (one password, many users)
- Credential stuffing (known credential pairs)
- Geographic impossible travel

**Brute Force Thresholds:**
```
Alert on:
- > 5 failed logins in 5 minutes (single account)
- > 20 failed logins in 10 minutes (single source)
- > 100 failed logins in 1 hour (organization-wide)
```

**Beaconing Indicators:**
- Regular time intervals between connections
- Consistent packet sizes
- Low data volume per connection
- Connections to IP addresses (not domains)
- Unusual destination ports

**Data Exfiltration Indicators:**
- Large outbound transfers
- Transfers to cloud storage
- After-hours data movement
- Compressed/encrypted file transfers
- Unusual protocols for file transfer

---

## 🛠️ Security Tools - Defensive Context

### Mimikatz
**What it is:** Post-exploitation tool for extracting credentials from Windows memory.

**What attackers use it for:**
- Dumping passwords from LSASS memory
- Extracting NTLM hashes
- Stealing Kerberos tickets
- Pass-the-Hash attacks
- Golden Ticket attacks
- DCSync attacks

**Detection:**
- LSASS access by non-system processes
- Sysmon Event ID 10 (process access to LSASS)
- Known Mimikatz signatures in memory
- Suspicious LSASS dump files
- DCSync replication requests from non-DCs

**Defense:**
- Enable Credential Guard
- Protect LSASS with RunAsPPL
- Disable WDigest authentication
- Use Protected Users security group
- Monitor LSASS access with EDR

---

### BloodHound
**What it is:** Active Directory attack path mapping tool.

**What attackers use it for:**
- Finding paths to Domain Admin
- Identifying AD misconfigurations
- Mapping trust relationships
- Finding Kerberoastable accounts
- Identifying ACL vulnerabilities

**Detection:**
- High volume LDAP queries
- SharpHound collector signatures
- Enumeration of all AD objects
- Unusual SAMR/DRSR queries

**Defense:**
- Reduce AD attack surface
- Implement tiered administration
- Regular AD security audits
- Monitor for reconnaissance

---

### Cobalt Strike
**What it is:** Commercial adversary simulation tool (often pirated by attackers).

**What attackers use it for:**
- Command and control
- Payload generation
- Lateral movement
- Post-exploitation
- Phishing campaigns

**Detection:**
- Default Cobalt Strike profiles
- Beacon traffic patterns
- Named pipe indicators
- Malleable C2 signatures
- Memory-only payloads

**Defense:**
- Network traffic analysis
- EDR solutions
- Memory scanning
- Threat intelligence feeds

---

### PsExec
**What it is:** Legitimate Microsoft Sysinternals tool for remote execution.

**What attackers use it for:**
- Remote command execution
- Lateral movement
- Service installation
- Deploying malware

**Detection:**
- Service creation (PSEXESVC)
- SMB connections to ADMIN$
- Remote service installation events
- Unusual remote execution patterns

**Defense:**
- Restrict admin shares
- Monitor service creation
- Network segmentation
- Limit admin privileges

---

### Responder
**What it is:** LLMNR/NBT-NS/MDNS poisoning tool.

**What attackers use it for:**
- Capturing NTLM hashes
- Man-in-the-middle attacks
- Credential theft on local network
- SMB relay attacks

**Detection:**
- LLMNR/NBT-NS traffic spikes
- Multiple NTLM authentication failures
- Unusual WPAD queries
- Network traffic from unexpected hosts

**Defense:**
- Disable LLMNR and NBT-NS
- Enable SMB signing
- Implement network segmentation
- Use 802.1X authentication

---

### Nmap
**What it is:** Network scanning and enumeration tool.

**What attackers use it for:**
- Port scanning and discovery
- Service version detection
- OS fingerprinting
- Vulnerability scanning
- Network mapping

**Detection:**
- SYN scan patterns (many SYN, no completion)
- Sequential port access
- Connection attempts to many ports
- Unusual ICMP traffic
- Banner grabbing attempts

**Defense:**
- IDS/IPS signatures
- Rate limiting
- Network monitoring
- Firewall logging

---

## ⛓️ Common Attack Chains

### Attack Chain 1: Phishing → Malware → C2 → Lateral Movement

```
┌──────────────────────────────────────────────────────────────────┐
│                    PHISHING ATTACK CHAIN                         │
└──────────────────────────────────────────────────────────────────┘

Step 1: INITIAL ACCESS (Phishing)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker sends spearphishing email
├─ Email contains malicious attachment (macro-enabled doc)
├─ User opens attachment, enables macros
└─ Malicious code executes

    Detection Points:
    • Email gateway alerts
    • Macro execution logging
    • Endpoint protection alerts

Step 2: EXECUTION & PERSISTENCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Macro downloads second-stage payload
├─ Payload executes in memory (fileless)
├─ Establishes persistence (registry, scheduled task)
└─ Creates backdoor

    Detection Points:
    • PowerShell script block logging
    • Child process of Office applications
    • Registry run key modifications
    • Scheduled task creation

Step 3: COMMAND & CONTROL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Malware beacons to C2 server
├─ Uses HTTPS to blend with normal traffic
├─ Receives commands from attacker
└─ Reports system information

    Detection Points:
    • Beaconing patterns (regular intervals)
    • Connections to newly registered domains
    • Unusual TLS certificates
    • DNS query anomalies

Step 4: CREDENTIAL ACCESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker dumps credentials from memory
├─ Extracts NTLM hashes
├─ Steals Kerberos tickets
└─ Obtains domain admin credentials

    Detection Points:
    • LSASS access attempts
    • Credential dumping tool signatures
    • Unusual authentication patterns

Step 5: LATERAL MOVEMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Uses stolen credentials
├─ Moves to other systems via RDP/SMB
├─ Targets domain controllers
├─ Spreads to critical servers
└─ Gains access to sensitive data

    Detection Points:
    • Unusual RDP/SMB connections
    • Type 3 logons from workstations
    • Admin tool usage (PsExec)
    • Lateral tool transfer

Step 6: OBJECTIVE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Data exfiltration
├─ Ransomware deployment
├─ Persistent access
└─ Further compromise

    Detection Points:
    • Large data transfers
    • Encryption activity
    • Backup deletion
```

---

### Attack Chain 2: RDP Brute Force → Admin Takeover

```
┌──────────────────────────────────────────────────────────────────┐
│                    RDP BRUTE FORCE CHAIN                         │
└──────────────────────────────────────────────────────────────────┘

Step 1: RECONNAISSANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker scans for open RDP (port 3389)
├─ Identifies exposed servers
├─ Gathers username information
└─ Prepares credential lists

    Detection Points:
    • Port 3389 scanning
    • Shodan/Censys queries
    • External reconnaissance

Step 2: BRUTE FORCE ATTACK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Automated login attempts
├─ Password spraying (common passwords)
├─ Credential stuffing (leaked passwords)
├─ Multiple failed logins generate alerts
└─ Eventually successful login

    Detection Points:
    • Event ID 4625 (failed logins) spikes
    • Multiple sources attempting same account
    • Geographic anomalies
    • After-hours login attempts

Step 3: INITIAL ACCESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker logs in via RDP
├─ Establishes interactive session
├─ Begins reconnaissance
└─ Assesses current privileges

    Detection Points:
    • Event ID 4624 (successful login) from unusual source
    • RDP from unexpected countries
    • New source IP for known user

Step 4: PRIVILEGE ESCALATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Exploits local vulnerabilities
├─ Finds stored credentials
├─ Elevates to local admin
└─ Targets domain credentials

    Detection Points:
    • Privilege escalation exploits
    • Credential access attempts
    • Local admin group changes

Step 5: DOMAIN TAKEOVER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Moves to domain controller
├─ Creates domain admin account
├─ Establishes persistent access
├─ Controls entire domain
└─ Can deploy ransomware, steal data

    Detection Points:
    • New admin account creation
    • DC access from workstation
    • GPO modifications
    • Unusual replication traffic
```

---

### Attack Chain 3: Web App Exploit → Database Exfiltration

```
┌──────────────────────────────────────────────────────────────────┐
│                   WEB APP ATTACK CHAIN                           │
└──────────────────────────────────────────────────────────────────┘

Step 1: RECONNAISSANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker discovers web application
├─ Identifies technologies (Wappalyzer)
├─ Maps application endpoints
├─ Searches for known vulnerabilities
└─ Tests for common weaknesses

    Detection Points:
    • Web scanning signatures
    • Directory brute forcing
    • Error-based enumeration
    • Unusual user-agents

Step 2: EXPLOITATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Exploits SQL Injection vulnerability
├─ Bypasses authentication
├─ Gains access to application
└─ Or achieves Remote Code Execution

    Attack Examples:
    • SQL Injection: ' OR '1'='1' --
    • Authentication bypass
    • File upload vulnerability
    • Deserialization attack

    Detection Points:
    • WAF alerts
    • SQL error messages in logs
    • Unusual query patterns
    • Application errors

Step 3: DATABASE ACCESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Attacker queries database
├─ Enumerates tables and columns
├─ Identifies sensitive data
├─ Extracts user credentials
└─ Dumps entire database

    Detection Points:
    • Unusual database queries
    • Large result sets
    • UNION-based queries
    • Time-based query delays

Step 4: PRIVILEGE ESCALATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Uses database credentials on other systems
├─ Exploits database server OS
├─ Gains shell access
└─ Escalates to admin

    Detection Points:
    • Database server spawning shells
    • xp_cmdshell execution (SQL Server)
    • Unusual database admin activity

Step 5: DATA EXFILTRATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Compresses stolen data
├─ Encrypts for transfer
├─ Exfiltrates via HTTP/DNS
├─ Uploads to cloud storage
└─ Covers tracks

    Detection Points:
    • Large data transfers
    • Unusual outbound connections
    • Data compression activity
    • Cloud storage uploads

Step 6: POST-EXPLOITATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Establishes persistence
├─ Installs web shell
├─ Pivots to internal network
└─ Continues attack

    Detection Points:
    • New files in web directories
    • Web shell signatures
    • Internal scanning from DMZ
```

---

## 🛡️ Defense Recommendations by Attack Phase

### Initial Access Defense
- Email filtering and sandboxing
- Multi-factor authentication
- Patch public-facing applications
- Disable unnecessary services
- Security awareness training

### Execution Defense
- Application whitelisting
- PowerShell Constrained Language Mode
- Script block logging
- Disable Office macros by default
- Endpoint Detection and Response (EDR)

### Persistence Defense
- Monitor registry run keys
- Track scheduled task creation
- Alert on new services
- Audit startup locations
- Regular authorized software inventory

### Privilege Escalation Defense
- Patch management
- Least privilege principle
- Disable local admin accounts
- Credential Guard
- Protected Users group

### Credential Access Defense
- Credential Guard
- LSASS protection
- Disable WDigest
- Strong password policies
- MFA everywhere

### Lateral Movement Defense
- Network segmentation
- Disable admin shares
- SMB signing
- Jump servers for admin access
- Monitor RDP/WinRM usage

### Exfiltration Defense
- DLP solutions
- Cloud access security broker (CASB)
- Outbound traffic monitoring
- Data classification
- Encrypt sensitive data
