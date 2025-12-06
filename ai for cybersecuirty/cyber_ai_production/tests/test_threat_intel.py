"""
🛡️ CYBER AI - Unit Tests for Threat Intelligence Client
========================================================
Tests the ThreatIntelligenceClient with mocked API responses.
========================================================
"""

import pytest
import responses
import os
from unittest.mock import patch, MagicMock

# Add parent directory to path
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.threat_intel import ThreatIntelligenceClient


class TestThreatIntelligenceClient:
    """Tests for ThreatIntelligenceClient."""
    
    @pytest.fixture
    def client(self):
        """Create a client instance for testing."""
        with patch.dict(os.environ, {
            'VIRUSTOTAL_KEY': 'test_vt_key',
            'ABUSEIPDB_KEY': 'test_abuse_key',
            'SHODAN_KEY': 'test_shodan_key'
        }):
            return ThreatIntelligenceClient()
    
    @pytest.fixture
    def client_no_keys(self):
        """Create a client instance without API keys."""
        with patch.dict(os.environ, {}, clear=True):
            return ThreatIntelligenceClient(config_path="nonexistent.json")
    
    def test_client_initialization(self, client):
        """Test client initializes correctly."""
        assert client is not None
        assert client.cache_ttl == 3600
    
    def test_api_keys_from_env(self, client):
        """Test API keys are loaded from environment variables."""
        assert client.api_keys['virustotal'] == 'test_vt_key'
        assert client.api_keys['abuseipdb'] == 'test_abuse_key'
        assert client.api_keys['shodan'] == 'test_shodan_key'
    
    def test_demo_mode_without_keys(self, client_no_keys):
        """Test demo responses when no API keys configured."""
        result = client_no_keys.check_ip_virustotal("8.8.8.8")
        assert 'source' in result
        assert result['source'] == 'demo'
        assert 'demo_data' in result
    
    def test_cache_mechanism(self, client):
        """Test caching works correctly."""
        # Set cache
        client._set_cache("test_key", {"data": "test_value"})
        
        # Get cache
        cached = client._get_cache("test_key")
        assert cached is not None
        assert cached['data'] == 'test_value'
        
        # Non-existent key
        assert client._get_cache("nonexistent") is None
    
    @responses.activate
    def test_virustotal_ip_check(self, client):
        """Test VirusTotal IP check with mocked response."""
        responses.add(
            responses.GET,
            "https://www.virustotal.com/api/v3/ip_addresses/8.8.8.8",
            json={
                "data": {
                    "id": "8.8.8.8",
                    "attributes": {
                        "country": "US",
                        "asn": 15169,
                        "as_owner": "GOOGLE",
                        "reputation": 0,
                        "last_analysis_stats": {
                            "malicious": 0,
                            "suspicious": 0,
                            "harmless": 80
                        }
                    }
                }
            },
            status=200
        )
        
        result = client.check_ip_virustotal("8.8.8.8")
        
        assert result['source'] == 'virustotal'
        assert result['country'] == 'US'
        assert result['asn'] == 15169
        assert result['malicious'] == 0
    
    @responses.activate
    def test_abuseipdb_check(self, client):
        """Test AbuseIPDB IP check with mocked response."""
        responses.add(
            responses.GET,
            "https://api.abuseipdb.com/api/v2/check",
            json={
                "data": {
                    "ipAddress": "8.8.8.8",
                    "abuseConfidenceScore": 0,
                    "totalReports": 0,
                    "countryCode": "US",
                    "isp": "Google LLC",
                    "isTor": False
                }
            },
            status=200
        )
        
        result = client.check_ip_abuseipdb("8.8.8.8")
        
        assert result['source'] == 'abuseipdb'
        assert result['abuse_confidence_score'] == 0
        assert result['is_tor'] == False
    
    @responses.activate
    def test_shodan_check(self, client):
        """Test Shodan IP check with mocked response."""
        responses.add(
            responses.GET,
            "https://api.shodan.io/shodan/host/8.8.8.8",
            json={
                "ip_str": "8.8.8.8",
                "org": "Google LLC",
                "isp": "Google LLC",
                "os": None,
                "ports": [53, 443],
                "data": [],
                "hostnames": ["dns.google"]
            },
            status=200
        )
        
        result = client.check_ip_shodan("8.8.8.8")
        
        assert result['source'] == 'shodan'
        assert result['organization'] == 'Google LLC'
        assert 53 in result['open_ports']
    
    def test_full_ip_analysis(self, client_no_keys):
        """Test full IP analysis combines all sources."""
        result = client_no_keys.full_ip_analysis("8.8.8.8")
        
        assert 'ip' in result
        assert 'timestamp' in result
        assert 'sources' in result
        assert 'risk_analysis' in result
        
        # Check all sources present
        assert 'virustotal' in result['sources']
        assert 'abuseipdb' in result['sources']
        assert 'shodan' in result['sources']
        
        # Check risk analysis
        assert 'risk_score' in result['risk_analysis']
        assert 'risk_level' in result['risk_analysis']
    
    def test_risk_score_calculation(self, client_no_keys):
        """Test risk score calculation logic."""
        # Clean IP should have low/zero risk
        result = client_no_keys.full_ip_analysis("8.8.8.8")
        assert result['risk_analysis']['risk_level'] == 'CLEAN'
    
    @responses.activate
    def test_hash_check(self, client):
        """Test VirusTotal hash check."""
        test_hash = "d41d8cd98f00b204e9800998ecf8427e"  # MD5 of empty string
        
        responses.add(
            responses.GET,
            f"https://www.virustotal.com/api/v3/files/{test_hash}",
            json={
                "data": {
                    "id": test_hash,
                    "attributes": {
                        "type_description": "Text",
                        "size": 0,
                        "last_analysis_stats": {
                            "malicious": 0,
                            "suspicious": 0
                        },
                        "names": ["empty.txt"],
                        "tags": ["text"]
                    }
                }
            },
            status=200
        )
        
        result = client.check_hash_virustotal(test_hash)
        
        assert result['source'] == 'virustotal'
        assert result['malicious'] == 0
    
    def test_api_error_handling(self, client):
        """Test graceful handling of API errors."""
        with responses.RequestsMock() as rsps:
            rsps.add(
                responses.GET,
                "https://www.virustotal.com/api/v3/ip_addresses/invalid",
                json={"error": "Invalid IP"},
                status=400
            )
            
            result = client.check_ip_virustotal("invalid")
            assert 'error' in result


class TestKnowledgeBase:
    """Tests for KnowledgeBase."""
    
    @pytest.fixture
    def kb(self):
        """Create KnowledgeBase instance."""
        from core.knowledge_base import KnowledgeBase
        return KnowledgeBase()
    
    def test_initialization(self, kb):
        """Test knowledge base initializes."""
        assert kb is not None
    
    def test_identity_response(self, kb):
        """Test identity questions."""
        response = kb.get_response("tum kaun ho?")
        assert response is not None
        assert len(response) > 0
    
    def test_malware_response(self, kb):
        """Test malware knowledge."""
        response = kb.get_response("malware kya hai?")
        assert response is not None
        assert "malware" in response.lower() or "Malware" in response
    
    def test_ransomware_response(self, kb):
        """Test ransomware knowledge."""
        response = kb.get_response("ransomware")
        assert response is not None
    
    def test_unknown_query(self, kb):
        """Test handling of unknown queries."""
        response = kb.get_response("xyz123 unknown query")
        # Should return generic response or None
        # Just verify no crash


class TestCyberAI:
    """Tests for main CyberAI engine."""
    
    @pytest.fixture
    def ai(self):
        """Create CyberAI instance."""
        from core.ai_engine import CyberAI
        return CyberAI()
    
    def test_initialization(self, ai):
        """Test AI engine initializes."""
        assert ai is not None
        assert ai.VERSION == "5.0-Production"
    
    def test_process_query(self, ai):
        """Test query processing."""
        result = ai.process_query("What is phishing?", mode="focused")
        
        assert result['success'] == True
        assert 'response' in result
        assert len(result['response']) > 0
    
    def test_available_modes(self, ai):
        """Test all modes work."""
        for mode in ai.MODES:
            result = ai.process_query("test query", mode=mode)
            assert result['success'] == True
    
    def test_get_status(self, ai):
        """Test status endpoint."""
        status = ai.get_status()
        
        assert 'version' in status
        assert 'status' in status
        assert status['status'] == 'operational'
    
    def test_get_capabilities(self, ai):
        """Test capabilities endpoint."""
        caps = ai.get_capabilities()
        
        assert 'name' in caps
        assert 'version' in caps
        assert 'modes' in caps
        assert 'topics' in caps


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
