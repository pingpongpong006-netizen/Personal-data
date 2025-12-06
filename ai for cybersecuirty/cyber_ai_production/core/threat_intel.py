"""
🛡️ CYBER AI - REAL-TIME THREAT INTELLIGENCE API CLIENT
=========================================================
Integrates with external cybersecurity APIs:
- VirusTotal (Malware/URL scanning)
- AbuseIPDB (IP reputation)
- Shodan (Device/service discovery)
- Have I Been Pwned (Breach checking)

Security: API keys loaded from environment variables first,
then falls back to config file, then Windows Credential Manager.
=========================================================
"""

import requests
import json
import hashlib
import logging
from datetime import datetime
from typing import Dict, Any, Optional, List
import os

logger = logging.getLogger("ThreatIntel")

class ThreatIntelligenceClient:
    """Real-time threat intelligence API client with secure key management."""
    
    def __init__(self, config_path: str = "config/api_keys.json"):
        """
        Initialize with API keys from secure sources.
        
        Priority order:
        1. Environment variables (most secure)
        2. Windows Credential Manager (keyring)
        3. Config file (fallback)
        """
        self.api_keys = self._load_api_keys_secure(config_path)
        self.cache: Dict[str, Any] = {}
        self.cache_ttl = 3600  # 1 hour cache
        logger.info("ThreatIntelligenceClient initialized")
        
    def _load_api_keys_secure(self, config_path: str) -> Dict[str, str]:
        """
        Load API keys securely with priority:
        1. Environment variables
        2. Windows Credential Manager (keyring)
        3. Config JSON file
        """
        keys = {
            "virustotal": "",
            "abuseipdb": "",
            "shodan": "",
            "hibp": ""
        }
        
        # Priority 1: Environment variables
        env_mapping = {
            "virustotal": "VIRUSTOTAL_KEY",
            "abuseipdb": "ABUSEIPDB_KEY",
            "shodan": "SHODAN_KEY",
            "hibp": "HIBP_KEY"
        }
        
        for key_name, env_var in env_mapping.items():
            env_value = os.getenv(env_var)
            if env_value:
                keys[key_name] = env_value
                logger.debug(f"Loaded {key_name} from environment variable")
        
        # Priority 2: Windows Credential Manager (keyring)
        try:
            import keyring
            for key_name in keys:
                if not keys[key_name]:  # Only if not already set
                    cred_value = keyring.get_password("cyber_ai", key_name)
                    if cred_value:
                        keys[key_name] = cred_value
                        logger.debug(f"Loaded {key_name} from keyring")
        except ImportError:
            pass  # keyring not installed
        except Exception as e:
            logger.warning(f"Keyring error: {e}")
        
        # Priority 3: Config file (fallback)
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    file_keys = json.load(f)
                    for key_name in keys:
                        if not keys[key_name] and file_keys.get(key_name):
                            keys[key_name] = file_keys[key_name]
                            logger.debug(f"Loaded {key_name} from config file")
            except Exception as e:
                logger.warning(f"Config file error: {e}")
        
        # Log status
        configured = [k for k, v in keys.items() if v]
        if configured:
            logger.info(f"API keys configured: {', '.join(configured)}")
        else:
            logger.warning("No API keys configured - using demo mode")
        
        return keys
    
    def _get_cache(self, key: str) -> Optional[Any]:
        """Get cached result if still valid."""
        if key in self.cache:
            cached = self.cache[key]
            if (datetime.now() - cached['time']).seconds < self.cache_ttl:
                return cached['data']
        return None
    
    def _set_cache(self, key: str, data: Any):
        """Cache result."""
        self.cache[key] = {'data': data, 'time': datetime.now()}
    
    # ========== VIRUSTOTAL ==========
    
    def check_ip_virustotal(self, ip: str) -> Dict[str, Any]:
        """
        Check IP reputation on VirusTotal.
        
        Returns:
            Dict with malicious score, country, ASN, etc.
        """
        cache_key = f"vt_ip_{ip}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached
        
        if not self.api_keys.get('virustotal'):
            return self._demo_vt_ip_response(ip)
        
        try:
            url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
            headers = {"x-apikey": self.api_keys['virustotal']}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                result = self._parse_vt_ip_response(data)
                self._set_cache(cache_key, result)
                return result
            else:
                return {"error": f"API returned {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}
    
    def check_hash_virustotal(self, file_hash: str) -> Dict[str, Any]:
        """
        Check file hash on VirusTotal.
        
        Args:
            file_hash: MD5, SHA1, or SHA256 hash
            
        Returns:
            Dict with detection count, malware family, etc.
        """
        cache_key = f"vt_hash_{file_hash}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached
        
        if not self.api_keys.get('virustotal'):
            return self._demo_vt_hash_response(file_hash)
        
        try:
            url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
            headers = {"x-apikey": self.api_keys['virustotal']}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                result = self._parse_vt_hash_response(data)
                self._set_cache(cache_key, result)
                return result
            elif response.status_code == 404:
                return {"status": "clean", "message": "Hash not found in VirusTotal database"}
            else:
                return {"error": f"API returned {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}
    
    def check_url_virustotal(self, url_to_check: str) -> Dict[str, Any]:
        """Check URL reputation on VirusTotal."""
        cache_key = f"vt_url_{hashlib.md5(url_to_check.encode()).hexdigest()}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached
        
        if not self.api_keys.get('virustotal'):
            return self._demo_vt_url_response(url_to_check)
        
        try:
            import base64
            url_id = base64.urlsafe_b64encode(url_to_check.encode()).decode().strip("=")
            api_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"
            headers = {"x-apikey": self.api_keys['virustotal']}
            response = requests.get(api_url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                result = self._parse_vt_url_response(data)
                self._set_cache(cache_key, result)
                return result
            else:
                return {"error": f"API returned {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}
    
    # ========== ABUSEIPDB ==========
    
    def check_ip_abuseipdb(self, ip: str) -> Dict[str, Any]:
        """
        Check IP abuse reports on AbuseIPDB.
        
        Returns:
            Dict with abuse confidence score, reports, country, etc.
        """
        cache_key = f"abuseipdb_{ip}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached
        
        if not self.api_keys.get('abuseipdb'):
            return self._demo_abuseipdb_response(ip)
        
        try:
            url = "https://api.abuseipdb.com/api/v2/check"
            headers = {
                "Key": self.api_keys['abuseipdb'],
                "Accept": "application/json"
            }
            params = {"ipAddress": ip, "maxAgeInDays": 90}
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                result = self._parse_abuseipdb_response(data)
                self._set_cache(cache_key, result)
                return result
            else:
                return {"error": f"API returned {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}
    
    # ========== SHODAN ==========
    
    def check_ip_shodan(self, ip: str) -> Dict[str, Any]:
        """
        Get Shodan information for an IP.
        
        Returns:
            Dict with open ports, services, vulnerabilities, etc.
        """
        cache_key = f"shodan_{ip}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached
        
        if not self.api_keys.get('shodan'):
            return self._demo_shodan_response(ip)
        
        try:
            url = f"https://api.shodan.io/shodan/host/{ip}"
            params = {"key": self.api_keys['shodan']}
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                result = self._parse_shodan_response(data)
                self._set_cache(cache_key, result)
                return result
            else:
                return {"error": f"API returned {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}
    
    # ========== DEMO RESPONSES ==========
    
    def _demo_vt_ip_response(self, ip: str) -> Dict[str, Any]:
        """Demo response when no API key configured."""
        return {
            "ip": ip,
            "source": "demo",
            "message": "Configure VirusTotal API key for real data",
            "demo_data": {
                "country": "US",
                "asn": "AS15169",
                "as_owner": "GOOGLE",
                "reputation": 0,
                "malicious_votes": 0,
                "harmless_votes": 10
            }
        }
    
    def _demo_vt_hash_response(self, file_hash: str) -> Dict[str, Any]:
        """Demo response for hash check."""
        return {
            "hash": file_hash,
            "source": "demo",
            "message": "Configure VirusTotal API key for real data",
            "demo_data": {
                "detections": 0,
                "total_scanners": 70,
                "status": "clean",
                "file_type": "Unknown",
                "first_seen": "N/A"
            }
        }
    
    def _demo_vt_url_response(self, url: str) -> Dict[str, Any]:
        """Demo response for URL check."""
        return {
            "url": url,
            "source": "demo",
            "message": "Configure VirusTotal API key for real data",
            "demo_data": {
                "malicious": 0,
                "suspicious": 0,
                "harmless": 65,
                "status": "clean"
            }
        }
    
    def _demo_abuseipdb_response(self, ip: str) -> Dict[str, Any]:
        """Demo response for AbuseIPDB."""
        return {
            "ip": ip,
            "source": "demo",
            "message": "Configure AbuseIPDB API key for real data",
            "demo_data": {
                "abuse_confidence_score": 0,
                "total_reports": 0,
                "country": "Unknown",
                "isp": "Unknown",
                "is_tor": False,
                "categories": []
            }
        }
    
    def _demo_shodan_response(self, ip: str) -> Dict[str, Any]:
        """Demo response for Shodan."""
        return {
            "ip": ip,
            "source": "demo",
            "message": "Configure Shodan API key for real data",
            "demo_data": {
                "open_ports": [],
                "services": [],
                "vulnerabilities": [],
                "os": "Unknown",
                "organization": "Unknown"
            }
        }
    
    # ========== PARSE RESPONSES ==========
    
    def _parse_vt_ip_response(self, data: Dict) -> Dict[str, Any]:
        """Parse VirusTotal IP response."""
        attrs = data.get('data', {}).get('attributes', {})
        stats = attrs.get('last_analysis_stats', {})
        
        return {
            "source": "virustotal",
            "ip": data.get('data', {}).get('id', ''),
            "country": attrs.get('country', 'Unknown'),
            "asn": attrs.get('asn', 0),
            "as_owner": attrs.get('as_owner', 'Unknown'),
            "reputation": attrs.get('reputation', 0),
            "malicious": stats.get('malicious', 0),
            "suspicious": stats.get('suspicious', 0),
            "harmless": stats.get('harmless', 0),
            "last_analysis": attrs.get('last_analysis_date', 'N/A')
        }
    
    def _parse_vt_hash_response(self, data: Dict) -> Dict[str, Any]:
        """Parse VirusTotal hash response."""
        attrs = data.get('data', {}).get('attributes', {})
        stats = attrs.get('last_analysis_stats', {})
        
        return {
            "source": "virustotal",
            "hash": data.get('data', {}).get('id', ''),
            "file_type": attrs.get('type_description', 'Unknown'),
            "file_size": attrs.get('size', 0),
            "malicious": stats.get('malicious', 0),
            "suspicious": stats.get('suspicious', 0),
            "total_scanners": sum(stats.values()),
            "first_seen": attrs.get('first_submission_date', 'N/A'),
            "names": attrs.get('names', [])[:5],
            "tags": attrs.get('tags', [])[:10]
        }
    
    def _parse_vt_url_response(self, data: Dict) -> Dict[str, Any]:
        """Parse VirusTotal URL response."""
        attrs = data.get('data', {}).get('attributes', {})
        stats = attrs.get('last_analysis_stats', {})
        
        return {
            "source": "virustotal",
            "url": attrs.get('url', ''),
            "malicious": stats.get('malicious', 0),
            "suspicious": stats.get('suspicious', 0),
            "harmless": stats.get('harmless', 0),
            "final_url": attrs.get('last_final_url', ''),
            "title": attrs.get('title', ''),
            "categories": attrs.get('categories', {})
        }
    
    def _parse_abuseipdb_response(self, data: Dict) -> Dict[str, Any]:
        """Parse AbuseIPDB response."""
        info = data.get('data', {})
        
        return {
            "source": "abuseipdb",
            "ip": info.get('ipAddress', ''),
            "abuse_confidence_score": info.get('abuseConfidenceScore', 0),
            "total_reports": info.get('totalReports', 0),
            "country": info.get('countryCode', 'Unknown'),
            "isp": info.get('isp', 'Unknown'),
            "domain": info.get('domain', ''),
            "is_tor": info.get('isTor', False),
            "is_whitelisted": info.get('isWhitelisted', False),
            "last_reported": info.get('lastReportedAt', 'Never')
        }
    
    def _parse_shodan_response(self, data: Dict) -> Dict[str, Any]:
        """Parse Shodan response."""
        ports = data.get('ports', [])
        vulns = data.get('vulns', [])
        
        services = []
        for item in data.get('data', [])[:5]:
            services.append({
                "port": item.get('port'),
                "protocol": item.get('transport', 'tcp'),
                "product": item.get('product', 'Unknown'),
                "version": item.get('version', '')
            })
        
        return {
            "source": "shodan",
            "ip": data.get('ip_str', ''),
            "organization": data.get('org', 'Unknown'),
            "isp": data.get('isp', 'Unknown'),
            "os": data.get('os', 'Unknown'),
            "country": data.get('country_name', 'Unknown'),
            "city": data.get('city', 'Unknown'),
            "open_ports": ports,
            "services": services,
            "vulnerabilities": vulns[:10] if vulns else [],
            "hostnames": data.get('hostnames', [])[:5]
        }
    
    # ========== COMBINED ANALYSIS ==========
    
    def full_ip_analysis(self, ip: str) -> Dict[str, Any]:
        """
        Perform full threat analysis on an IP using all available sources.
        
        Returns comprehensive threat intelligence report.
        """
        result = {
            "ip": ip,
            "timestamp": datetime.now().isoformat(),
            "sources": {}
        }
        
        # VirusTotal
        result["sources"]["virustotal"] = self.check_ip_virustotal(ip)
        
        # AbuseIPDB
        result["sources"]["abuseipdb"] = self.check_ip_abuseipdb(ip)
        
        # Shodan
        result["sources"]["shodan"] = self.check_ip_shodan(ip)
        
        # Calculate overall risk score
        result["risk_analysis"] = self._calculate_risk_score(result["sources"])
        
        return result
    
    def _calculate_risk_score(self, sources: Dict) -> Dict[str, Any]:
        """Calculate overall risk score from all sources."""
        score = 0
        factors = []
        
        # VirusTotal factors
        vt = sources.get("virustotal", {})
        if vt.get("malicious", 0) > 0:
            score += 30
            factors.append(f"VirusTotal: {vt['malicious']} malicious detections")
        
        # AbuseIPDB factors
        abuse = sources.get("abuseipdb", {})
        abuse_score = abuse.get("abuse_confidence_score", 0)
        if abuse_score > 50:
            score += 40
            factors.append(f"AbuseIPDB: {abuse_score}% abuse confidence")
        elif abuse_score > 0:
            score += 20
            factors.append(f"AbuseIPDB: {abuse_score}% abuse confidence")
        
        # Shodan factors
        shodan = sources.get("shodan", {})
        vulns = shodan.get("vulnerabilities", [])
        if vulns:
            score += 30
            factors.append(f"Shodan: {len(vulns)} known vulnerabilities")
        
        # Determine risk level
        if score >= 70:
            risk_level = "CRITICAL"
        elif score >= 50:
            risk_level = "HIGH"
        elif score >= 30:
            risk_level = "MEDIUM"
        elif score > 0:
            risk_level = "LOW"
        else:
            risk_level = "CLEAN"
        
        return {
            "risk_score": min(score, 100),
            "risk_level": risk_level,
            "factors": factors
        }


# ========== USAGE EXAMPLE ==========

if __name__ == "__main__":
    print("🛡️ Cyber AI - Threat Intelligence Client")
    print("=" * 50)
    
    client = ThreatIntelligenceClient()
    
    # Test IP analysis
    test_ip = "8.8.8.8"
    print(f"\n📍 Analyzing IP: {test_ip}")
    
    result = client.full_ip_analysis(test_ip)
    print(json.dumps(result, indent=2, default=str))
