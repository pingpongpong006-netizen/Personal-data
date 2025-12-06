# Attacker Mindset & Predictive Defense Knowledge

## 🧠 Understanding Attacker Mindset

### How Attackers Think

Attackers follow systematic approaches to compromise targets. Understanding their mindset helps defenders anticipate and prevent attacks.

**Attacker Goals:**
1. **Access** - Get into the network
2. **Persistence** - Stay in the network
3. **Escalation** - Gain higher privileges
4. **Collection** - Find valuable data
5. **Exfiltration** - Steal the data
6. **Impact** - Cause damage (optional)

**Attacker Priorities:**
- Avoid detection at all costs
- Minimize noise and footprint
- Use legitimate tools when possible (Living off the Land)
- Maintain multiple access points
- Blend with normal traffic

---

## 🎯 Attack Entry Point Analysis

### Where Will Attackers Enter?

**High-Value Entry Points (Attacker Perspective):**

| Entry Point | Why Attackers Target It | Defense Priority |
|-------------|------------------------|------------------|
| Email (Phishing) | High success rate, human error | CRITICAL |
| VPN/RDP | Direct network access | CRITICAL |
| Web Applications | Public-facing, often vulnerable | HIGH |
| Supply Chain | Trusted access, hard to detect | HIGH |
| Wireless Networks | Physical proximity bypass | MEDIUM |
| USB/Physical | Bypass network defenses | MEDIUM |

**Attacker Entry Decision Matrix:**
```
┌─────────────────────────────────────────────────────────────┐
│           ATTACKER ENTRY POINT SELECTION                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. Is RDP/VPN exposed?                                     │
│     YES → Brute force / Credential stuffing                 │
│     NO  → Continue                                          │
│                                                             │
│  2. Is there a web application?                             │
│     YES → Test for SQLi, XSS, auth bypass                   │
│     NO  → Continue                                          │
│                                                             │
│  3. Can we get email addresses?                             │
│     YES → Phishing campaign                                 │
│     NO  → Continue                                          │
│                                                             │
│  4. Is there public WiFi or physical access?                │
│     YES → Wireless attacks, USB drops                       │
│     NO  → Supply chain or insider threat                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔀 Lateral Movement Prediction

### How Attackers Move Through Networks

**Lateral Movement Decision Tree:**
```
After Initial Access:
│
├── What credentials do I have?
│   ├── Local admin → Move to other workstations
│   ├── Domain user → Enumerate, find privilege escalation
│   └── Domain admin → Go straight to DC
│
├── What systems can I see?
│   ├── File servers → Data exfiltration target
│   ├── Database servers → Credential and data target
│   ├── Domain controllers → Full domain control
│   └── Admin workstations → Credential harvesting
│
└── What tools can I use?
    ├── Built-in (LOLBins) → Prefer these (stealthy)
    ├── Remote services (RDP, WinRM, SMB) → Common
    └── Custom tools → Last resort (noisy)
```

**Predicted Movement Patterns:**

| Current Position | Next Likely Target | Why |
|-----------------|-------------------|-----|
| Workstation (user) | Other workstations | Credential reuse |
| Workstation (local admin) | Servers | Higher value targets |
| Server access | Domain Controller | Domain dominance |
| DC access | All systems | Game over |

**Lateral Movement Indicators to Monitor:**
- Type 3 (network) logons from unusual sources
- Admin tool usage (PsExec, WMI, PowerShell Remoting)
- SMB connections between workstations
- Service account logins from unusual hosts
- RDP connections outside normal patterns

---

## 🛡️ Defense Evasion Prediction

### How Attackers Evade Detection

**Evasion Techniques Attackers Use:**

1. **Living Off the Land (LOLBins)**
   - Use legitimate Windows tools
   - PowerShell, WMI, certutil, mshta
   - Harder to detect than custom malware

2. **Fileless Malware**
   - Execute in memory only
   - No files on disk to scan
   - Use scripts, macros, PowerShell

3. **Log Manipulation**
   - Clear Windows Event Logs
   - Disable logging services
   - Modify timestamps (timestomping)

4. **Process Injection**
   - Hide in legitimate processes
   - Evade process-based detection
   - Use explorer.exe, svchost.exe

5. **Traffic Blending**
   - Use HTTPS (encrypted, common)
   - Mimic normal web traffic
   - Use legitimate cloud services

**Evasion Prediction Matrix:**
```
If attacker knows you have:
├── Antivirus → Use fileless malware, encryption
├── EDR → Use LOLBins, process injection
├── SIEM → Slow down, reduce log volume
├── Network monitoring → Use encrypted channels
└── Behavioral detection → Mimic normal user patterns
```

---

## 🎯 Target Prediction

### What Will Attackers Target Next?

**High-Value Targets (Priority Order):**

1. **Domain Controllers**
   - Complete domain control
   - All credentials accessible
   - Golden Ticket capability

2. **Database Servers**
   - Customer data, PII
   - Financial information
   - Credentials

3. **File Servers**
   - Sensitive documents
   - Intellectual property
   - Configuration files

4. **Email Servers**
   - Business communications
   - Further phishing capability
   - Password reset abuse

5. **Backup Systems**
   - Delete before ransomware
   - Contains all data
   - Recovery prevention

6. **Admin Workstations**
   - Privileged credentials in memory
   - Access to management tools
   - Direct path to servers

**Target Selection Logic:**
```
Attacker's Target Prioritization:
│
├── What's my goal?
│   ├── Data theft → Database, File servers
│   ├── Ransomware → Backup deletion first, then encrypt
│   ├── Espionage → Email, Documents, Communications
│   └── Destruction → Critical infrastructure
│
├── What access do I have now?
│   ├── User level → Find privilege escalation
│   ├── Local admin → Move to servers
│   └── Domain admin → Access everything
│
└── What's the easiest path?
    └── Path of least resistance to high-value assets
```

---

## 🔮 Attack Chain Prediction

### Predicting Next Steps in Attack

**Phase-Based Prediction:**

| Current Phase | Next Predicted Action | Detection Focus |
|---------------|----------------------|-----------------|
| Phishing success | Malware execution | Child processes of Office |
| Malware running | C2 establishment | Beaconing, DNS anomalies |
| C2 established | Reconnaissance | Discovery commands, LDAP |
| Recon complete | Credential theft | LSASS access, DCSync |
| Credentials obtained | Lateral movement | Type 3 logons, PsExec |
| Multiple systems | Persistence | Registry, scheduled tasks |
| Persistence established | Data collection | File access, compression |
| Data collected | Exfiltration | Large transfers, cloud uploads |

**Attack Progression Timeline:**
```
Hour 0-1:   Initial access, establish foothold
Hour 1-4:   Reconnaissance, understand environment  
Hour 4-12:  Privilege escalation, credential theft
Hour 12-24: Lateral movement, spread access
Day 2-7:    Data identification, collection
Day 7+:     Exfiltration or ransomware deployment
```

---

## 🚨 Indicators of Compromise Prediction

### What IOCs Will Appear at Each Stage?

**IOC Prediction by Attack Phase:**

**Phase 1: Initial Access**
```
Expected IOCs:
- Phishing email indicators (suspicious sender, urgency)
- Macro-enabled document creation
- PowerShell download cradles
- Connections to unknown domains
```

**Phase 2: Execution**
```
Expected IOCs:
- Office spawning cmd.exe or PowerShell
- Encoded PowerShell commands
- WScript/CScript execution
- New processes from temp directories
```

**Phase 3: Persistence**
```
Expected IOCs:
- Registry Run key modifications
- New scheduled tasks
- New services created
- Startup folder additions
```

**Phase 4: Credential Access**
```
Expected IOCs:
- LSASS memory access
- SAM database access
- Kerberos anomalies
- DCSync replication requests
```

**Phase 5: Lateral Movement**
```
Expected IOCs:
- Type 3 logons from workstations
- SMB to admin shares
- New service installations on remote systems
- PsExec service (PSEXESVC)
```

**Phase 6: Exfiltration**
```
Expected IOCs:
- Large outbound transfers
- Connections to cloud storage
- Compressed archive creation
- After-hours data movement
```

---

## 🛑 Automated Defensive Actions

### AI-Driven Defensive Responses

**Threat Level Response Matrix:**

| Threat Level | Indicators | Automated Response |
|--------------|------------|-------------------|
| LOW | Single failed login | Log, monitor |
| MEDIUM | Multiple failed logins | Alert, increase monitoring |
| HIGH | Credential stuffing pattern | Block source IP, alert SOC |
| CRITICAL | Active exploitation | Isolate system, block traffic |

**Automated Defense Actions:**

**1. Malicious Traffic Blocking**
```
Trigger: Known malicious IP/domain
Action: 
- Block at firewall
- Update DNS blackhole
- Alert security team
- Log for investigation
```

**2. Suspicious Process Termination**
```
Trigger: Process matches threat indicators
Action:
- Terminate process
- Capture memory dump
- Isolate endpoint
- Alert for investigation
```

**3. Dynamic Firewall Rules**
```
Trigger: Anomalous traffic pattern
Action:
- Apply temporary block rule
- Rate limit connections
- Enable enhanced logging
- Notify administrator
```

**4. Honeypot Deployment**
```
Trigger: Reconnaissance detected
Action:
- Activate decoy systems
- Monitor attacker behavior
- Gather threat intelligence
- Waste attacker time
```

**5. Log Correlation & Analysis**
```
Trigger: Suspicious event combination
Action:
- Correlate across sources
- Build attack timeline
- Identify affected systems
- Determine scope
```

**6. Risk Scoring**
```
Trigger: Any security event
Action:
- Calculate risk score
- Prioritize alerts
- Escalate high-risk items
- Update threat model
```

---

## 📊 Risk Scoring Model

### Calculating Attack Risk

**Risk Score Components:**

| Factor | Weight | Description |
|--------|--------|-------------|
| Asset Value | 30% | Criticality of target system |
| Threat Likelihood | 25% | Probability of attack |
| Vulnerability Level | 25% | Existing weaknesses |
| Impact Potential | 20% | Damage if compromised |

**Risk Calculation:**
```
Risk Score = (Asset Value × 0.3) + 
             (Threat Likelihood × 0.25) + 
             (Vulnerability Level × 0.25) + 
             (Impact Potential × 0.2)

Score Range: 0-100
- 0-25:   Low Risk (monitor)
- 26-50:  Medium Risk (investigate)
- 51-75:  High Risk (respond)
- 76-100: Critical Risk (immediate action)
```

**Dynamic Risk Adjustment:**
```
Increase risk score when:
+ Failed login attempts detected (+10)
+ Unusual process execution (+15)
+ Lateral movement indicators (+25)
+ Credential access attempts (+30)
+ Data exfiltration patterns (+40)

Decrease risk score when:
- Time passes without activity (-5/hour)
- Incident resolved (-20)
- Legitimate activity confirmed (-15)
```

---

## 🎮 Attack Simulation Scenarios

### Scenario 1: Phishing Campaign

**Attacker Path:**
```
1. Send phishing email with macro document
2. User enables macros
3. PowerShell downloads payload
4. Beacon to C2 established
5. Run reconnaissance commands
6. Dump credentials from LSASS
7. Move to domain controller
8. Deploy ransomware
```

**Defense Checkpoints:**
```
✓ Email gateway - Block attachment
✓ Endpoint - Block macro execution
✓ EDR - Detect PowerShell download
✓ Network - Detect C2 beacon
✓ SIEM - Correlate recon commands
✓ Credential protection - Block LSASS access
✓ Network segmentation - Block DC access
✓ Backup protection - Prevent encryption
```

### Scenario 2: Exposed RDP

**Attacker Path:**
```
1. Scan for open RDP (port 3389)
2. Brute force credentials
3. Successful login
4. Disable antivirus
5. Download tools
6. Escalate privileges
7. Access database
8. Exfiltrate data
```

**Defense Checkpoints:**
```
✓ Perimeter - RDP not exposed
✓ Authentication - MFA required
✓ Brute force protection - Account lockout
✓ EDR - Detect AV tampering
✓ Network - Detect tool download
✓ Least privilege - Limited access
✓ Database security - Encryption, access controls
✓ DLP - Block exfiltration
```

---

## 🔄 Continuous Threat Prediction

### Predictive Security Monitoring

**Behavioral Baseline:**
- Normal login times
- Typical data access patterns
- Regular network connections
- Standard process execution

**Anomaly Detection Triggers:**
- Login outside normal hours
- Unusual data volume access
- New external connections
- Rare process execution

**Predictive Alerts:**
```
If: User logs in at 3 AM
And: Accesses sensitive files
And: Compresses large amounts of data
Then: PREDICT - Data exfiltration imminent
Action: Alert, monitor outbound, prepare block
```

**Machine Learning Indicators:**
- User behavior analytics (UBA)
- Entity behavior analytics (UEBA)
- Network traffic analysis (NTA)
- Endpoint behavior monitoring

---

## 🎯 Weak Point Analysis

### Where Are Organizations Most Vulnerable?

**Common Weak Points:**

1. **Human Element (60% of breaches)**
   - Phishing susceptibility
   - Password reuse
   - Security awareness gaps

2. **Unpatched Systems (35% of breaches)**
   - Known vulnerabilities
   - Legacy systems
   - Delayed patch deployment

3. **Misconfigurations (30% of breaches)**
   - Cloud misconfigurations
   - Default credentials
   - Overly permissive access

4. **Third-Party Access (25% of breaches)**
   - Vendor access
   - Supply chain
   - Contractor accounts

5. **Network Segmentation (20% of breaches)**
   - Flat networks
   - Unrestricted lateral movement
   - No internal firewalls

**Attacker Exploitation Priority:**
```
1. Check for exposed services (RDP, VPN, web apps)
2. Test default/weak credentials
3. Look for unpatched vulnerabilities
4. Send phishing if other methods fail
5. Try supply chain if well-defended
```

---

## 🛡️ Defense-in-Depth Strategy

### Multi-Layer Protection

```
┌─────────────────────────────────────────────────────────────┐
│                    DEFENSE IN DEPTH                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Layer 1: PERIMETER                                          │
│  ├── Firewall                                                │
│  ├── IDS/IPS                                                 │
│  ├── WAF (Web Application Firewall)                          │
│  └── DDoS Protection                                         │
│                                                              │
│  Layer 2: NETWORK                                            │
│  ├── Network Segmentation                                    │
│  ├── VLANs                                                   │
│  ├── Internal Firewalls                                      │
│  └── Zero Trust Architecture                                 │
│                                                              │
│  Layer 3: ENDPOINT                                           │
│  ├── EDR (Endpoint Detection & Response)                     │
│  ├── Antivirus/Anti-malware                                  │
│  ├── Host-based Firewall                                     │
│  └── Application Whitelisting                                │
│                                                              │
│  Layer 4: APPLICATION                                        │
│  ├── Input Validation                                        │
│  ├── Authentication/Authorization                            │
│  ├── Encryption                                              │
│  └── Secure Coding                                           │
│                                                              │
│  Layer 5: DATA                                               │
│  ├── Encryption at Rest                                      │
│  ├── DLP (Data Loss Prevention)                              │
│  ├── Access Controls                                         │
│  └── Backup Protection                                       │
│                                                              │
│  Layer 6: HUMAN                                              │
│  ├── Security Awareness Training                             │
│  ├── Phishing Simulations                                    │
│  ├── Clear Security Policies                                 │
│  └── Incident Reporting Culture                              │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

Each layer provides protection if another fails. Attackers must bypass ALL layers to succeed.
