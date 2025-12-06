# Common CVE Examples for RAG Knowledge Base

## CVE-2021-44228 - Log4Shell

**Severity:** Critical (CVSS 10.0)

**Description:**
Apache Log4j2 <=2.14.1 JNDI features used in configuration, log messages, and parameters do not protect against attacker-controlled LDAP and other JNDI related endpoints. An attacker who can control log messages or log message parameters can execute arbitrary code loaded from LDAP servers when message lookup substitution is enabled.

**Affected Systems:**
- Apache Log4j 2.x up to 2.14.1
- Thousands of applications using Log4j
- Cloud services (AWS, Azure, GCP)
- Enterprise applications

**Impact:**
- Remote Code Execution (RCE)
- Complete system compromise
- Data exfiltration
- Lateral movement

**Mitigation:**
1. Upgrade to Log4j 2.17.1 or later
2. Set `log4j2.formatMsgNoLookups=true`
3. Remove JndiLookup class from classpath
4. Block outbound LDAP/RMI traffic
5. Deploy WAF rules
6. Monitor for exploitation attempts

**Detection:**
- Look for `${jndi:ldap://` patterns in logs
- Monitor outbound LDAP connections
- Check for unusual Java processes
- Scan for vulnerable Log4j versions

---

## CVE-2017-0144 - EternalBlue

**Severity:** Critical (CVSS 9.3)

**Description:**
Microsoft Windows SMBv1 vulnerability that allows remote code execution. Exploited by WannaCry and NotPetya ransomware.

**Affected Systems:**
- Windows XP to Windows 10
- Windows Server 2003 to 2016
- Unpatched SMBv1 implementations

**Impact:**
- Remote Code Execution
- Worm-like propagation
- Ransomware delivery
- Network-wide compromise

**Mitigation:**
1. Apply MS17-010 security update
2. Disable SMBv1 protocol
3. Block SMB ports (445, 139) at firewall
4. Network segmentation
5. Keep systems patched

**Detection:**
- Monitor SMB traffic anomalies
- Check for DoublePulsar backdoor
- Scan for MS17-010 patch status
- Network IDS signatures

---

## CVE-2021-34527 - PrintNightmare

**Severity:** Critical (CVSS 8.8)

**Description:**
Windows Print Spooler Remote Code Execution Vulnerability. Allows attackers to run arbitrary code with SYSTEM privileges.

**Affected Systems:**
- Windows 7 through Windows 11
- Windows Server 2008 through 2022
- Print Spooler service enabled

**Impact:**
- Privilege escalation
- Remote code execution
- Domain controller compromise
- Complete system takeover

**Mitigation:**
1. Install security updates
2. Disable Print Spooler service if not needed
3. Restrict printer driver installation
4. Configure group policy settings
5. Monitor Print Spooler activity

**Detection:**
- Monitor Spooler service logs
- Check for unauthorized printer drivers
- Network traffic to printer ports
- Unusual SYSTEM-level processes

---

## CVE-2021-26855 - ProxyLogon

**Severity:** Critical (CVSS 9.8)

**Description:**
Microsoft Exchange Server SSRF vulnerability allowing authentication bypass and remote code execution. Part of ProxyLogon attack chain.

**Affected Systems:**
- Exchange Server 2013, 2016, 2019
- Unpatched Exchange installations

**Impact:**
- Email data theft
- Persistent backdoor installation
- Lateral movement
- Domain compromise

**Mitigation:**
1. Apply Exchange security updates
2. Deploy Microsoft's Detection Script
3. Review Exchange logs for IOCs
4. Implement MFA
5. Network segmentation

**Detection:**
- Suspicious web shell files
- Unusual Exchange traffic patterns
- Abnormal authentication attempts
- HAFNIUM threat actor IOCs

---

## CVE-2020-1472 - Zerologon

**Severity:** Critical (CVSS 10.0)

**Description:**
Netlogon protocol vulnerability allowing attackers to impersonate any computer on the network, including domain controllers.

**Affected Systems:**
- Windows Server 2008 R2 through 2019
- Domain Controllers
- Netlogon service

**Impact:**
- Domain controller compromise
- Domain admin privilege escalation
- Complete Active Directory takeover
- Golden ticket attacks

**Mitigation:**
1. Install August 2020 security updates
2. Enable enforcement mode
3. Monitor domain controller logs
4. Audit Netlogon connections
5. Implement EDR solutions

**Detection:**
- Failed Netlogon authentication attempts
- Unusual domain controller connections
- Event ID 5805 and 5827 monitoring
- Network behavior anomalies

---

## CVE-2019-0708 - BlueKeep

**Severity:** Critical (CVSS 9.8)

**Description:**
Remote Desktop Services Remote Code Execution Vulnerability. Wormable vulnerability in RDP protocol.

**Affected Systems:**
- Windows 7, Windows Server 2008
- Windows XP, Windows Server 2003
- Older RDP implementations

**Impact:**
- Remote code execution
- Wormable (self-propagating)
- Network-wide compromise
- Similar impact to EternalBlue

**Mitigation:**
1. Apply security patches
2. Enable Network Level Authentication (NLA)
3. Restrict RDP access
4. Use VPN for remote access
5. Implement multi-factor authentication

**Detection:**
- Monitor RDP connection attempts
- Unusual RDP traffic patterns
- Failed authentication logs
- Network scanning activities

---

## General CVE Response Framework

### Phase 1: Identification
1. Monitor CVE databases (NVD, MITRE)
2. Subscribe to vendor security advisories
3. Use vulnerability scanners
4. Asset inventory management

### Phase 2: Assessment
1. Determine if systems are affected
2. Evaluate severity and exploitability
3. Check for available patches
4. Assess business impact

### Phase 3: Remediation
1. Apply security patches
2. Implement workarounds if patches unavailable
3. Deploy compensating controls
4. Update configurations

### Phase 4: Verification
1. Confirm patch deployment
2. Rescan for vulnerabilities
3. Test system functionality
4. Document remediation

### Phase 5: Monitoring
1. Monitor for exploitation attempts
2. Review security logs
3. Deploy detection signatures
4. Update incident response plans

---

## Key Resources

- **NVD:** https://nvd.nist.gov
- **MITRE CVE:** https://cve.mitre.org
- **CISA KEV:** https://www.cisa.gov/known-exploited-vulnerabilities
- **Security Bulletins:** Vendor-specific (Microsoft, Cisco, etc.)

---

*This is sample CVE knowledge for RAG demonstration. Always refer to official CVE databases for complete and up-to-date information.*
