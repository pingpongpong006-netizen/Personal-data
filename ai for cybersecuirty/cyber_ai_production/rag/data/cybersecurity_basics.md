# Comprehensive Cybersecurity Knowledge Base

## What is Phishing?

Phishing is a type of social engineering attack where criminals impersonate legitimate organizations or individuals to trick victims into revealing sensitive information such as passwords, credit card numbers, or personal data.

### Types of Phishing Attacks:

1. **Email Phishing** - Mass emails pretending to be from banks, services, or companies
2. **Spear Phishing** - Targeted attacks on specific individuals using personal information
3. **Whaling** - Phishing attacks targeting executives and high-profile individuals
4. **Smishing** - SMS/text message phishing
5. **Vishing** - Voice call phishing
6. **Clone Phishing** - Copying legitimate emails and replacing links with malicious ones

### How to Detect Phishing:
- Check sender email address carefully
- Hover over links before clicking
- Look for spelling and grammar errors
- Be suspicious of urgent language
- Verify requests through official channels

---

## What is SQL Injection?

SQL Injection (SQLi) is a code injection technique that exploits security vulnerabilities in database-driven applications. Attackers insert malicious SQL statements into input fields to manipulate the database.

### How SQL Injection Works:
1. Attacker finds vulnerable input field
2. Injects malicious SQL code
3. Database executes the malicious query
4. Attacker gains unauthorized access

### Example Attack:
```sql
' OR '1'='1' --
```

### Prevention:
- Use parameterized queries
- Input validation and sanitization
- Stored procedures
- Web Application Firewalls (WAF)
- Principle of least privilege for database accounts

---

## What is Ransomware?

Ransomware is malicious software that encrypts a victim's files and demands a ransom payment for the decryption key.

### Famous Ransomware:
- WannaCry (2017)
- NotPetya (2017)
- REvil/Sodinokibi
- LockBit
- Conti

### Prevention:
- Regular backups (3-2-1 rule)
- Keep systems patched
- Email filtering
- Endpoint protection
- Network segmentation
- User training

---

## What is a DDoS Attack?

A Distributed Denial of Service (DDoS) attack floods a target with massive traffic from multiple sources, making services unavailable to legitimate users.

### Types of DDoS:
1. **Volumetric attacks** - Flood the network bandwidth
2. **Protocol attacks** - Exploit protocol weaknesses
3. **Application layer attacks** - Target web applications

### Defense:
- CDN and DDoS protection services
- Rate limiting
- Traffic filtering
- Anycast network distribution
- Incident response planning

---

## What is XSS (Cross-Site Scripting)?

XSS is a vulnerability where attackers inject malicious scripts into web pages viewed by other users.

### Types:
1. **Stored XSS** - Script stored on the server
2. **Reflected XSS** - Script reflected in URL
3. **DOM-based XSS** - Client-side execution

### Prevention:
- Input validation
- Output encoding
- Content Security Policy (CSP)
- HTTPOnly cookies

---

## What is a Firewall?

A firewall is a network security device that monitors and controls incoming and outgoing traffic based on predetermined security rules.

### Types:
1. **Packet filtering** - Basic rule-based filtering
2. **Stateful inspection** - Tracks connection states
3. **Application-level** - Deep packet inspection
4. **Next-generation (NGFW)** - Advanced threat protection

---

## What is Malware?

Malware (malicious software) is any software designed to harm, exploit, or damage computer systems.

### Types of Malware:
- **Viruses** - Attach to files and spread
- **Worms** - Self-replicating across networks
- **Trojans** - Disguised as legitimate software
- **Spyware** - Secretly monitors activity
- **Adware** - Displays unwanted advertisements
- **Rootkits** - Hide malicious activity
- **Keyloggers** - Record keystrokes

---

## What is Zero-Day Vulnerability?

A zero-day vulnerability is a software security flaw that is unknown to the vendor and has no patch available. The term "zero-day" refers to the fact that developers have had zero days to fix the issue.

### Protection:
- Behavior-based detection
- Application whitelisting
- Network segmentation
- Regular updates
- Threat intelligence

---

## What is Penetration Testing?

Penetration testing (pen testing) is an authorized simulated cyber attack on a computer system to evaluate its security.

### Phases:
1. **Reconnaissance** - Gathering information
2. **Scanning** - Identifying vulnerabilities
3. **Exploitation** - Attempting to exploit weaknesses
4. **Post-exploitation** - Maintaining access
5. **Reporting** - Documenting findings

### Types:
- Black box (no prior knowledge)
- White box (full knowledge)
- Gray box (partial knowledge)

---

## What is Multi-Factor Authentication (MFA)?

MFA requires users to provide two or more verification factors to gain access to a resource.

### Factors:
1. **Something you know** - Password, PIN
2. **Something you have** - Phone, security token
3. **Something you are** - Biometrics (fingerprint, face)

### Benefits:
- Prevents unauthorized access even if password is compromised
- Reduces phishing effectiveness
- Compliance with security regulations
