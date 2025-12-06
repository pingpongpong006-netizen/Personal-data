"""
Core AI Engine
Main orchestrator for cybersecurity intelligence
"""

import time
import re
import logging
from datetime import datetime
from typing import Dict, Any, Optional
from dataclasses import dataclass

from .knowledge_base import KnowledgeBase

# RAG imports (optional - gracefully degrade if not available)
try:
    from rag.rag_engine import RAGEngine
    from rag.vector_store import load_vector_store
    from rag.embedder import get_embedder
    RAG_AVAILABLE = True
except ImportError:
    RAG_AVAILABLE = False
    RAGEngine = None
    load_vector_store = None
    get_embedder = None

# Threat Intelligence imports (optional)
try:
    from .threat_intel import ThreatIntelligenceClient
    THREAT_INTEL_AVAILABLE = True
except ImportError:
    THREAT_INTEL_AVAILABLE = False
    ThreatIntelligenceClient = None


logger = logging.getLogger("CyberAI")


@dataclass
class QueryResult:
    """Structured query result"""
    success: bool
    query: str
    mode: str
    response: str
    processing_time: float
    timestamp: str
    metadata: Dict[str, Any]


class CyberAI:
    """
    Production Cybersecurity AI Engine
    
    Clean, focused implementation with:
    - Expert knowledge base
    - Multiple operational modes
    - Professional logging
    - Structured responses
    """
    
    VERSION = "5.0-Production"
    MODES = ["focused", "comprehensive", "creative", "predictive", "autonomous"]
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize Cyber AI
        
        Args:
            config: Optional configuration dictionary
        """
        self.config = config or {}
        self.knowledge = KnowledgeBase()
        self.query_count = 0
        self.start_time = datetime.now()
        
        # Initialize RAG if available
        self.rag = None
        if RAG_AVAILABLE:
            self._initialize_rag()
        else:
            logger.info("RAG not available - using rule-based knowledge only")
        
        # Initialize Threat Intelligence client
        self.threat_intel = None
        if THREAT_INTEL_AVAILABLE and ThreatIntelligenceClient is not None:
            try:
                self.threat_intel = ThreatIntelligenceClient()
                logger.info("✅ Threat Intelligence API client initialized")
            except Exception as e:
                logger.warning(f"Threat Intel initialization failed: {e}")
        
        logger.info(f"CyberAI v{self.VERSION} initialized")
    
    def _initialize_rag(self):
        """Initialize RAG system if vector store exists"""
        try:
            if not RAG_AVAILABLE or get_embedder is None or load_vector_store is None or RAGEngine is None:
                logger.info("RAG modules not available - skipping RAG initialization")
                return
                
            logger.info("Attempting to load RAG vector store...")
            embedder = get_embedder()
            vectorstore = load_vector_store(embedder, index_path="rag/faiss_index")
            
            if vectorstore is not None:
                self.rag = RAGEngine(vectorstore, k=3)
                logger.info("✅ RAG system enabled - Enhanced intelligence available")
            else:
                logger.info("No RAG index found - Run 'python build_rag.py' to enable RAG")
        except Exception as e:
            logger.warning(f"Could not initialize RAG: {e}")
    
    def process_query(
        self, 
        query: str, 
        mode: str = "focused", 
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Process user query and generate intelligent response
        
        Args:
            query: User's question or request
            mode: Processing mode (focused, comprehensive, creative, etc.)
            user_context: Optional user context for personalization
            
        Returns:
            Structured response dictionary
        """
        start = time.time()
        self.query_count += 1
        
        logger.info(f"Processing query in {mode} mode: {query[:50]}...")
        
        # Validate mode
        if mode not in self.MODES:
            mode = "focused"
        
        # Check if this is a real-time threat intel query (IP/hash/URL analysis)
        threat_intel_response = self._check_threat_intel_query(query)
        if threat_intel_response:
            processing_time = time.time() - start
            return {
                "success": True,
                "query": query,
                "mode": "threat-intel",
                "response": threat_intel_response,
                "processing_time": processing_time,
                "timestamp": datetime.now().isoformat(),
                "metadata": {
                    "mode": "threat-intel",
                    "version": self.VERSION,
                    "query_count": self.query_count,
                    "rag_enabled": self.rag is not None,
                    "processing_time": processing_time
                }
            }
        
        # Try RAG first (if available)
        rag_response = None
        rag_sources = []
        if self.rag and self.rag.is_enabled():
            try:
                rag_result = self.rag.answer(query, category="cybersecurity")
                if rag_result and rag_result.get("answer"):
                    # Check if RAG found relevant content (not just "no information found")
                    answer = rag_result["answer"]
                    if "no relevant information" not in answer.lower() and "rag system is not enabled" not in answer.lower():
                        rag_response = answer
                        rag_sources = rag_result.get("sources", [])
            except Exception as e:
                logger.warning(f"RAG query failed: {e}")
        
        # Get rule-based knowledge
        knowledge_response = self.knowledge.get_response(query)
        
        # Intelligent response selection
        # Priority: Knowledge Base for specific topics (better formatted), RAG for broader context
        
        # Check if knowledge base has a good formatted response
        knowledge_has_content = knowledge_response and len(knowledge_response) > 200
        knowledge_is_formatted = knowledge_response and any(m in knowledge_response for m in ['**', '##', '```', '├──', '└──'])
        
        if knowledge_is_formatted and knowledge_has_content:
            # Knowledge base has well-formatted response - use it as primary
            base_response = knowledge_response
        elif rag_response and rag_sources:
            # RAG found relevant content - use it
            base_response = rag_response
            # Add knowledge base context if it has useful info
            if knowledge_has_content and knowledge_response[:100] not in rag_response:
                # Only add brief context, don't overwhelm
                knowledge_brief = knowledge_response[:800] if len(knowledge_response) > 800 else knowledge_response
                base_response = f"{rag_response}\n\n---\n**Additional Information:**\n\n{knowledge_brief}"
        else:
            # Fall back to knowledge base
            base_response = knowledge_response if knowledge_response else None
        
        # Generate final response based on mode
        if mode == "focused":
            response = self._process_focused(query, base_response)
        elif mode == "comprehensive":
            response = self._process_comprehensive(query, base_response)
        elif mode == "creative":
            response = self._process_creative(query, base_response)
        elif mode == "predictive":
            response = self._process_predictive(query, base_response)
        else:  # autonomous
            response = self._process_autonomous(query, base_response)
        
        processing_time = time.time() - start
        
        logger.info(f"Query processed successfully in {processing_time:.2f}s")
        
        return {
            "success": True,
            "query": query,
            "mode": mode,
            "response": response,
            "friendly_response": response,  # For web UI compatibility
            "brain_response": response,     # For backward compatibility
            "message": f"Processed in {mode} mode",
            "data": {
                "brain_response": response,
                "analysis": "Cybersecurity expert analysis complete",
                "processing_time": processing_time
            },
            "metadata": {
                "processing_time": processing_time,
                "timestamp": datetime.now().isoformat(),
                "version": self.VERSION,
                "mode": mode,
                "query_count": self.query_count,
                "rag_enabled": self.rag is not None and self.rag.is_enabled() if self.rag else False
            }
        }
    
    def _process_focused(self, query: str, knowledge_response: Optional[str]) -> str:
        """Focused mode - direct, concise answers"""
        if knowledge_response:
            return knowledge_response
        
        # Generic cybersecurity response
        return f"""I'm your cybersecurity AI assistant analyzing: "{query}"

I specialize in:
🛡️ **Threat Analysis** - Malware, Ransomware, Phishing, DDoS
🔒 **Application Security** - SQL Injection, XSS, API Security
🌐 **Network Security** - Firewalls, VPN, Network Segmentation
🔐 **Identity & Access** - Authentication, Encryption, MFA

For detailed guidance, please ask about specific security topics like:
- "What is phishing?"
- "How to prevent SQL injection?"
- "Ransomware protection strategies"
- "Firewall hardening best practices"
"""
    
    def _process_comprehensive(self, query: str, knowledge_response: Optional[str]) -> str:
        """Comprehensive mode - detailed analysis"""
        if knowledge_response:
            return f"""{knowledge_response}

**Additional Context:**
- This guidance follows industry best practices (NIST, OWASP, CIS)
- Implementation should be tailored to your specific environment
- Regular security audits and updates are recommended
- Consider compliance requirements (GDPR, PCI-DSS, HIPAA, etc.)

**Next Steps:**
1. Review and adapt recommendations for your organization
2. Test changes in non-production environment first
3. Document all security configurations
4. Train team members on new procedures
5. Monitor effectiveness and adjust as needed"""
        
        return self._process_focused(query, None)
    
    def _process_creative(self, query: str, knowledge_response: Optional[str]) -> str:
        """Creative mode - innovative approaches"""
        if knowledge_response:
            return f"""{knowledge_response}

**Innovative Approaches:**
- Consider zero-trust architecture principles
- Explore AI/ML-powered threat detection
- Implement security automation (SOAR)
- Use deception technology (honeypots, honeytokens)
- Adopt shift-left security in DevSecOps

**Emerging Technologies:**
- Extended Detection & Response (XDR)
- Security Service Edge (SSE)
- Cloud-Native Application Protection (CNAPP)"""
        
        return self._process_focused(query, None)
    
    def _process_predictive(self, query: str, knowledge_response: Optional[str]) -> str:
        """Predictive mode - threat forecasting"""
        if knowledge_response:
            return f"""{knowledge_response}

**Threat Landscape Analysis:**
- Ransomware attacks continue to increase in sophistication
- Supply chain attacks are becoming more common
- Cloud misconfigurations remain a top vulnerability
- Zero-day exploits are being weaponized faster
- AI-powered attacks are emerging

**Predictive Recommendations:**
- Strengthen backup and recovery procedures
- Implement continuous security validation
- Adopt threat intelligence platforms
- Prepare for quantum-safe cryptography
- Invest in security awareness training"""
        
        return self._process_focused(query, None)
    
    def _process_autonomous(self, query: str, knowledge_response: Optional[str]) -> str:
        """Autonomous mode - proactive recommendations"""
        if knowledge_response:
            return f"""{knowledge_response}

**Autonomous Security Recommendations:**

**Immediate Actions:**
✓ Enable MFA on all critical accounts
✓ Patch known vulnerabilities
✓ Review firewall rules
✓ Verify backup integrity

**Short-term (1-4 weeks):**
✓ Conduct security audit
✓ Update incident response plan
✓ Review access controls
✓ Test disaster recovery

**Long-term (1-6 months):**
✓ Implement SIEM/XDR solution
✓ Establish security metrics/KPIs
✓ Develop security roadmap
✓ Plan compliance initiatives"""
        
        return self._process_focused(query, None)
    
    def get_status(self) -> Dict[str, Any]:
        """
        Get current system status
        
        Returns:
            System status information
        """
        uptime = (datetime.now() - self.start_time).total_seconds()
        
        return {
            "status": "operational",
            "version": self.VERSION,
            "uptime_seconds": uptime,
            "total_queries": self.query_count,
            "available_modes": self.MODES,
            "knowledge_topics": 25,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_capabilities(self) -> Dict[str, Any]:
        """
        Get AI capabilities description
        
        Returns:
            Capabilities information
        """
        return {
            "name": "Cyber AI Production",
            "version": self.VERSION,
            "modes": self.MODES,
            "topics": [
                "Phishing & Social Engineering",
                "Ransomware Protection",
                "SQL Injection Prevention",
                "Cross-Site Scripting (XSS)",
                "Firewall Security",
                "DDoS Protection",
                "Malware Analysis",
                "Encryption & Cryptography",
                "Password Security & MFA",
                "Web Application Security",
                "VPN Security",
                "Zero-Day Vulnerabilities",
                "SIEM Solutions",
                "Incident Response",
                "API Security",
                "Penetration Testing"
            ],
            "features": [
                "Expert cybersecurity knowledge",
                "Multiple processing modes",
                "Real-time threat analysis",
                "Best practice recommendations",
                "Compliance guidance",
                "Code examples and configurations"
            ]
        }
    
    def _check_threat_intel_query(self, query: str) -> Optional[str]:
        """
        Check if query is asking for real-time threat intel (IP/hash/URL analysis).
        
        Returns formatted threat intel response if applicable, None otherwise.
        """
        if not self.threat_intel:
            return None
        
        query_lower = query.lower()
        
        # IP address patterns
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        ip_keywords = ['check ip', 'analyze ip', 'ip reputation', 'ip check', 'scan ip', 
                       'is this ip', 'ip malicious', 'ip analysis', 'threat intel']
        
        # Hash patterns (MD5, SHA1, SHA256)
        hash_pattern = r'\b[a-fA-F0-9]{32,64}\b'
        hash_keywords = ['check hash', 'analyze hash', 'file hash', 'malware hash', 
                         'is this hash', 'hash analysis', 'virustotal']
        
        # URL patterns
        url_keywords = ['check url', 'analyze url', 'is this url', 'url safe', 
                        'scan url', 'malicious url']
        
        # Check for IP analysis request
        if any(kw in query_lower for kw in ip_keywords):
            ip_match = re.search(ip_pattern, query)
            if ip_match:
                ip = ip_match.group()
                return self._format_ip_analysis(ip)
        
        # Check for hash analysis request
        if any(kw in query_lower for kw in hash_keywords):
            hash_match = re.search(hash_pattern, query)
            if hash_match:
                file_hash = hash_match.group()
                return self._format_hash_analysis(file_hash)
        
        # Check for URL analysis request
        if any(kw in query_lower for kw in url_keywords):
            url_pattern = r'https?://[^\s]+'
            url_match = re.search(url_pattern, query)
            if url_match:
                url = url_match.group()
                return self._format_url_analysis(url)
        
        return None
    
    def _format_ip_analysis(self, ip: str) -> str:
        """Format IP threat intel analysis response."""
        try:
            if self.threat_intel is None:
                return f"❌ Threat Intelligence client not initialized for IP {ip}"
            result = self.threat_intel.full_ip_analysis(ip)
            
            response = f"""🔍 **Real-Time IP Threat Analysis**

**Target IP:** `{ip}`
**Timestamp:** {result.get('timestamp', 'N/A')}

---

**📊 RISK ASSESSMENT:**

```
Risk Score: {result['risk_analysis']['risk_score']}/100
Risk Level: {result['risk_analysis']['risk_level']}
```

"""
            # Add risk factors
            if result['risk_analysis']['factors']:
                response += "**Risk Factors:**\n"
                for factor in result['risk_analysis']['factors']:
                    response += f"  ⚠️ {factor}\n"
                response += "\n"
            
            # VirusTotal data
            vt = result['sources'].get('virustotal', {})
            if 'error' not in vt:
                response += f"""---

**🦠 VirusTotal Analysis:**

| Metric | Value |
|--------|-------|
| Country | {vt.get('country', 'N/A')} |
| ASN | {vt.get('asn', 'N/A')} |
| Owner | {vt.get('as_owner', 'N/A')} |
| Malicious | {vt.get('malicious', 0)} |
| Suspicious | {vt.get('suspicious', 0)} |
| Harmless | {vt.get('harmless', 0)} |

"""
            
            # AbuseIPDB data
            abuse = result['sources'].get('abuseipdb', {})
            if 'error' not in abuse:
                response += f"""---

**🚨 AbuseIPDB Report:**

| Metric | Value |
|--------|-------|
| Abuse Score | {abuse.get('abuse_confidence_score', 0)}% |
| Total Reports | {abuse.get('total_reports', 0)} |
| Country | {abuse.get('country', 'N/A')} |
| ISP | {abuse.get('isp', 'N/A')} |
| Is TOR | {'Yes' if abuse.get('is_tor') else 'No'} |

"""
            
            # Shodan data
            shodan = result['sources'].get('shodan', {})
            if 'error' not in shodan and shodan.get('open_ports'):
                response += f"""---

**🔓 Shodan Scan:**

| Metric | Value |
|--------|-------|
| Organization | {shodan.get('organization', 'N/A')} |
| OS | {shodan.get('os', 'N/A')} |
| Open Ports | {', '.join(map(str, shodan.get('open_ports', [])))} |

"""
                if shodan.get('vulnerabilities'):
                    response += f"**⚠️ Known Vulnerabilities:** {', '.join(shodan['vulnerabilities'][:5])}\n\n"
            
            response += "---\n\n**🛡️ Powered by Cyber AI Threat Intelligence**"
            
            return response
            
        except Exception as e:
            return f"❌ Error analyzing IP {ip}: {str(e)}"
    
    def _format_hash_analysis(self, file_hash: str) -> str:
        """Format hash threat intel analysis response."""
        try:
            if self.threat_intel is None:
                return f"❌ Threat Intelligence client not initialized for hash {file_hash}"
            result = self.threat_intel.check_hash_virustotal(file_hash)
            
            if 'error' in result:
                return f"❌ Error analyzing hash: {result['error']}"
            
            status = "🔴 MALICIOUS" if result.get('malicious', 0) > 0 else "🟢 CLEAN"
            
            response = f"""🔍 **Real-Time File Hash Analysis**

**Hash:** `{file_hash}`
**Status:** {status}

---

**📊 VirusTotal Results:**

| Metric | Value |
|--------|-------|
| Detections | {result.get('malicious', 0)}/{result.get('total_scanners', 0)} |
| File Type | {result.get('file_type', 'Unknown')} |
| File Size | {result.get('file_size', 0)} bytes |
| First Seen | {result.get('first_seen', 'N/A')} |

"""
            
            if result.get('names'):
                response += f"**Known Names:** {', '.join(result['names'][:5])}\n\n"
            
            if result.get('tags'):
                response += f"**Tags:** {', '.join(result['tags'][:10])}\n\n"
            
            response += "---\n\n**🛡️ Powered by Cyber AI Threat Intelligence**"
            
            return response
            
        except Exception as e:
            return f"❌ Error analyzing hash: {str(e)}"
    
    def _format_url_analysis(self, url: str) -> str:
        """Format URL threat intel analysis response."""
        try:
            if self.threat_intel is None:
                return f"❌ Threat Intelligence client not initialized for URL {url}"
            result = self.threat_intel.check_url_virustotal(url)
            
            if 'error' in result:
                return f"❌ Error analyzing URL: {result['error']}"
            
            malicious = result.get('malicious', 0)
            status = "🔴 MALICIOUS" if malicious > 0 else "🟢 SAFE"
            
            response = f"""🔍 **Real-Time URL Analysis**

**URL:** `{url}`
**Status:** {status}

---

**📊 VirusTotal Results:**

| Metric | Value |
|--------|-------|
| Malicious | {malicious} |
| Suspicious | {result.get('suspicious', 0)} |
| Harmless | {result.get('harmless', 0)} |
| Final URL | {result.get('final_url', 'N/A')} |

"""
            
            if result.get('categories'):
                response += f"**Categories:** {result['categories']}\n\n"
            
            response += "---\n\n**🛡️ Powered by Cyber AI Threat Intelligence**"
            
            return response
            
        except Exception as e:
            return f"❌ Error analyzing URL: {str(e)}"
