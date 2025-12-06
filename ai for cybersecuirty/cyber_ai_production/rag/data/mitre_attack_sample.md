# MITRE ATT&CK Sample Knowledge

This is sample cybersecurity knowledge for the RAG system.

## Initial Access

### T1566 - Phishing

**Description:**
Adversaries may send phishing messages to gain access to victim systems. All forms of phishing are electronically delivered social engineering targeted at a specific individual, company, or industry. In this technique, adversaries send emails containing malicious attachments or links, leveraging social engineering to trick users into clicking malicious content.

**Detection:**
- Monitor email gateways for suspicious attachments
- Analyze email headers for spoofing indicators
- Use sandboxing for attachment analysis
- Implement DMARC, SPF, and DKIM
- Train users to recognize phishing attempts

**Mitigation:**
- User awareness training
- Email filtering and anti-phishing solutions
- Restrict web-based content
- Multi-factor authentication

---

## Execution

### T1059 - Command and Scripting Interpreter

**Description:**
Adversaries may abuse command and script interpreters to execute commands, scripts, or binaries. These interfaces and languages provide ways of interacting with computer systems and are a common feature across many platforms. Examples include PowerShell, Python, JavaScript, VBScript, and Bash.

**Detection:**
- Monitor process execution (especially unusual parent-child relationships)
- Analyze command-line parameters
- Look for obfuscated commands
- Track script execution in logs

**Mitigation:**
- Application allowlisting
- Execution prevention (constrained language mode)
- Disable or restrict PowerShell v2.0
- Log all script executions

---

## Persistence

### T1053 - Scheduled Task/Job

**Description:**
Adversaries may abuse task scheduling functionality to execute malicious code after a scheduled time or event. Task scheduling utilities may be used to execute programs at system startup or on a scheduled basis for persistence. Examples include Windows Task Scheduler, cron (Linux), at (Linux), and launchd (macOS).

**Detection:**
- Monitor scheduled task creation events
- Analyze tasks for unusual executables or scripts
- Check for tasks running with SYSTEM privileges
- Review recently modified scheduled tasks

**Mitigation:**
- Privileged Account Management
- User Account Management
- Audit scheduled tasks regularly

---

## Defense Evasion

### T1027 - Obfuscated Files or Information

**Description:**
Adversaries may attempt to make an executable or file difficult to discover or analyze by encrypting, encoding, or otherwise obfuscating its contents. This is common in malware to evade security tools.

**Detection:**
- Analyze file headers and entropy
- Sandbox suspicious files
- Look for packing/obfuscation indicators
- Monitor for script/code obfuscation

**Mitigation:**
- Antivirus/Antimalware
- Behavior Prevention on Endpoint
- Network Intrusion Prevention

---

## Credential Access

### T1110 - Brute Force

**Description:**
Adversaries may use brute force techniques to gain access to accounts when passwords are unknown or when password hashes are obtained. Credential stuffing, password spraying, and brute force attacks are common techniques.

**Detection:**
- Monitor for failed authentication attempts
- Analyze authentication logs for patterns
- Implement account lockout policies
- Alert on rapid-fire login attempts

**Mitigation:**
- Multi-factor Authentication
- Account Use Policies (lockout after failed attempts)
- Password Policies (complexity, rotation)
- User Account Management

---

## Discovery

### T1083 - File and Directory Discovery

**Description:**
Adversaries may enumerate files and directories or search for specific information within a file system. This technique is used to find files containing sensitive data or to orient themselves within the target system.

**Detection:**
- Monitor file system access patterns
- Unusual directory listing commands
- Access to sensitive file locations
- Automated file enumeration

**Mitigation:**
- User Account Management
- File System Permissions
- Monitor and log file access

---

## Lateral Movement

### T1021.001 - Remote Desktop Protocol

**Description:**
Adversaries may use RDP to move laterally within a network. RDP allows users to connect to a remote system's desktop and is commonly enabled on Windows systems.

**Detection:**
- Monitor RDP logon events
- Unusual RDP connections (time, user, source)
- Multiple RDP sessions from single source
- RDP from unusual locations

**Mitigation:**
- Disable or restrict RDP
- Multi-factor Authentication
- Network Segmentation
- Limit Account Usage

---

## Collection

### T1119 - Automated Collection

**Description:**
Adversaries may use automated techniques to collect internal data from files, databases, or other sources. This is often done through scripts or malware that systematically gathers data.

**Detection:**
- Monitor for automated data access patterns
- Unusual file copy operations
- High-volume data access
- Scripted collection behaviors

**Mitigation:**
- Data Loss Prevention
- User Account Management
- Audit and monitor data access

---

## Exfiltration

### T1048 - Exfiltration Over Alternative Protocol

**Description:**
Adversaries may exfiltrate data using a protocol other than the main command and control channel. Examples include using DNS, FTP, SMTP, or other protocols to transfer data.

**Detection:**
- Monitor network traffic for unusual protocols
- Analyze DNS queries for data exfiltration
- Unusual data volumes over non-standard protocols
- Outbound connections to unexpected destinations

**Mitigation:**
- Network Intrusion Prevention
- Network Segmentation
- Data Loss Prevention
- Restrict outbound network traffic

---

## Impact

### T1486 - Data Encrypted for Impact

**Description:**
Adversaries may encrypt data on target systems to interrupt availability. This is commonly associated with ransomware attacks where data is encrypted and a ransom is demanded.

**Detection:**
- Monitor for mass file encryption activities
- Unusual file extension changes
- High CPU usage from encryption processes
- Ransom notes appearing on systems

**Mitigation:**
- Data Backup
- Behavior Prevention on Endpoint
- User Account Management
- Application Allowlisting

---

## General Best Practices

### Prevention:
1. Implement least privilege access
2. Keep systems patched and updated
3. Use multi-factor authentication
4. Segment networks
5. Maintain offline backups
6. Deploy EDR/XDR solutions
7. Conduct security awareness training

### Detection:
1. Centralized logging (SIEM)
2. Network traffic analysis
3. Endpoint monitoring
4. Threat hunting
5. Behavioral analysis
6. Anomaly detection

### Response:
1. Incident response plan
2. Forensic readiness
3. Communication protocols
4. Containment procedures
5. Recovery procedures
6. Post-incident analysis

---

*This is sample knowledge for RAG demonstration. For complete MITRE ATT&CK coverage, download the official framework from https://attack.mitre.org*
