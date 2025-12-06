"""
Test RAG Safety and Monitoring Features

Quick smoke tests for production hardening.
"""

import unittest
import time
from rag.safety import (
    sanitize_query,
    redact_pii,
    hash_query,
    validate_sources,
    get_rate_limiter
)
from rag.monitoring import get_monitor


class TestSafety(unittest.TestCase):
    """Test safety features"""
    
    def test_sanitize_valid_query(self):
        """Test sanitizing a valid query"""
        query, warnings = sanitize_query("What is CVE-2021-44228?")
        self.assertEqual(query, "What is CVE-2021-44228?")
        self.assertEqual(len(warnings), 0)
    
    def test_sanitize_long_query(self):
        """Test query length limit"""
        long_query = "A" * 10000
        query, warnings = sanitize_query(long_query, max_length=5000)
        self.assertEqual(len(query), 5000)
        self.assertIn("truncated", warnings[0].lower())
    
    def test_sanitize_empty_query(self):
        """Test empty query handling"""
        query, warnings = sanitize_query("   ")
        self.assertEqual(query, "")
        self.assertIn("empty", warnings[0].lower())
    
    def test_sanitize_injection_patterns(self):
        """Test detection of injection patterns"""
        malicious_queries = [
            "<script>alert('xss')</script>",
            "'; DROP TABLE users; --",
            "javascript:alert(1)",
            "eval('malicious code')"
        ]
        
        for malicious in malicious_queries:
            query, warnings = sanitize_query(malicious)
            self.assertGreater(len(warnings), 0, f"Should warn about: {malicious}")
    
    def test_sanitize_sensitive_keywords(self):
        """Test detection of sensitive keywords"""
        query, warnings = sanitize_query("What is my password?")
        self.assertGreater(len(warnings), 0)
        self.assertIn("password", warnings[0].lower())
    
    def test_redact_email(self):
        """Test email redaction"""
        text = "Contact us at support@example.com"
        redacted = redact_pii(text)
        self.assertIn("[EMAIL_REDACTED]", redacted)
        self.assertNotIn("support@example.com", redacted)
    
    def test_redact_ssn(self):
        """Test SSN redaction"""
        text = "SSN: 123-45-6789"
        redacted = redact_pii(text)
        self.assertIn("[SSN_REDACTED]", redacted)
        self.assertNotIn("123-45-6789", redacted)
    
    def test_redact_phone(self):
        """Test phone number redaction"""
        text = "Call 555-123-4567"
        redacted = redact_pii(text)
        self.assertIn("[PHONE_REDACTED]", redacted)
        self.assertNotIn("555-123-4567", redacted)
    
    def test_redact_credit_card(self):
        """Test credit card redaction"""
        text = "Card: 4111-1111-1111-1111"
        redacted = redact_pii(text)
        self.assertIn("[CARD_REDACTED]", redacted)
        self.assertNotIn("4111-1111-1111-1111", redacted)
    
    def test_redact_ip_optional(self):
        """Test IP address redaction (optional)"""
        text = "Server IP: 192.168.1.100"
        
        # Don't redact IPs by default (needed in cybersecurity)
        not_redacted = redact_pii(text, redact_ips=False)
        self.assertIn("192.168.1.100", not_redacted)
        
        # Redact when explicitly requested
        redacted = redact_pii(text, redact_ips=True)
        self.assertIn("[IP_REDACTED]", redacted)
        self.assertNotIn("192.168.1.100", redacted)
    
    def test_hash_query(self):
        """Test query hashing for privacy"""
        query = "What is Log4Shell?"
        hash1 = hash_query(query)
        hash2 = hash_query(query)
        
        # Same query should produce same hash
        self.assertEqual(hash1, hash2)
        
        # Hash should be 16 chars
        self.assertEqual(len(hash1), 16)
        
        # Different queries should produce different hashes
        hash3 = hash_query("Different query")
        self.assertNotEqual(hash1, hash3)
    
    def test_validate_sources(self):
        """Test source path validation"""
        sources = [
            "rag/data/mitre_attack.md",
            "rag/data/cve_examples.md",
            "../etc/passwd",  # Path traversal
            "/etc/shadow"     # Absolute path
        ]
        
        validated = validate_sources(sources)
        
        # Should only keep valid sources
        self.assertEqual(len(validated), 2)
        self.assertIn("rag/data/mitre_attack.md", validated)
        self.assertNotIn("../etc/passwd", validated)
        self.assertNotIn("/etc/shadow", validated)


class TestRateLimiter(unittest.TestCase):
    """Test rate limiting"""
    
    def test_basic_rate_limiting(self):
        """Test basic rate limiting"""
        limiter = get_rate_limiter()
        client_id = "test_client_1"
        
        # First request should be allowed
        allowed, msg = limiter.is_allowed(client_id)
        self.assertTrue(allowed)
        self.assertIsNone(msg)
    
    def test_rate_limit_exceeded(self):
        """Test rate limit exceeded"""
        # Create limiter with low limit for testing
        from rag.safety import RateLimiter
        limiter = RateLimiter(max_requests=5, window_seconds=60)
        
        client_id = "test_client_2"
        
        # First 5 requests should be allowed
        for i in range(5):
            allowed, msg = limiter.is_allowed(client_id)
            self.assertTrue(allowed, f"Request {i+1} should be allowed")
        
        # 6th request should be blocked
        allowed, msg = limiter.is_allowed(client_id)
        self.assertFalse(allowed)
        self.assertIsNotNone(msg)
        if msg:  # Type-safe check
            self.assertIn("rate limit", msg.lower())
    
    def test_rate_limit_different_clients(self):
        """Test rate limiting per client"""
        from rag.safety import RateLimiter
        limiter = RateLimiter(max_requests=5, window_seconds=60)
        
        # Client 1 uses up their quota
        for i in range(5):
            limiter.is_allowed("client_1")
        
        # Client 2 should still be allowed
        allowed, msg = limiter.is_allowed("client_2")
        self.assertTrue(allowed)
    
    def test_rate_limit_usage(self):
        """Test usage tracking"""
        from rag.safety import RateLimiter
        limiter = RateLimiter(max_requests=10, window_seconds=60)
        
        client_id = "test_client_3"
        
        # Make 3 requests
        for i in range(3):
            limiter.is_allowed(client_id)
        
        # Check usage
        usage = limiter.get_usage(client_id)
        self.assertEqual(usage["current_requests"], 3)
        self.assertEqual(usage["max_requests"], 10)
        self.assertEqual(usage["remaining"], 7)


class TestMonitoring(unittest.TestCase):
    """Test monitoring features"""
    
    def test_monitor_initialization(self):
        """Test monitor initialization"""
        monitor = get_monitor()
        self.assertIsNotNone(monitor)
    
    def test_record_query(self):
        """Test recording a query"""
        monitor = get_monitor()
        monitor.reset()  # Start fresh
        
        monitor.record_query(
            query_hash="test_query_1",
            retrieval_latency=0.150,  # 150ms
            num_docs=3,
            top_score=0.95,
            sources=["doc1.md", "doc2.md", "doc3.md"],
            success=True,
            category="CVE"
        )
        
        metrics = monitor.get_metrics()
        self.assertEqual(metrics["total_queries"], 1)
        self.assertAlmostEqual(metrics["latency"]["avg_ms"], 150.0, delta=1.0)
    
    def test_multiple_queries(self):
        """Test recording multiple queries"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record 10 queries
        for i in range(10):
            monitor.record_query(
                query_hash=f"query_{i}",
                retrieval_latency=0.100 + (i * 0.01),  # 100ms, 110ms, ...
                num_docs=3,
                top_score=0.90,
                sources=["doc.md"],
                success=True,
                category="General"
            )
        
        metrics = monitor.get_metrics()
        self.assertEqual(metrics["total_queries"], 10)
        self.assertGreater(metrics["latency"]["avg_ms"], 100)
        self.assertLess(metrics["latency"]["avg_ms"], 200)
    
    def test_error_tracking(self):
        """Test error tracking"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record 8 successful, 2 failed
        for i in range(8):
            monitor.record_query(
                f"success_{i}", 0.100, 3, 0.9, ["doc.md"],
                success=True
            )
        
        for i in range(2):
            monitor.record_query(
                f"error_{i}", 0.100, 0, 0.0, [],
                success=False, error="Test error"
            )
        
        metrics = monitor.get_metrics()
        self.assertEqual(metrics["total_queries"], 10)
        self.assertEqual(metrics["errors"]["total"], 2)
        self.assertAlmostEqual(metrics["errors"]["rate"], 0.2, delta=0.01)
    
    def test_category_metrics(self):
        """Test category-based metrics"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record queries in different categories
        monitor.record_query("q1", 0.100, 3, 0.9, ["doc.md"], True, category="CVE")
        monitor.record_query("q2", 0.150, 3, 0.9, ["doc.md"], True, category="CVE")
        monitor.record_query("q3", 0.200, 3, 0.9, ["doc.md"], True, category="MITRE")
        
        cat_metrics = monitor.get_category_metrics()
        
        self.assertIn("CVE", cat_metrics)
        self.assertIn("MITRE", cat_metrics)
        self.assertEqual(cat_metrics["CVE"]["count"], 2)
        self.assertEqual(cat_metrics["MITRE"]["count"], 1)
    
    def test_health_check_healthy(self):
        """Test health check when system is healthy"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record fast queries with low error rate
        for i in range(20):
            monitor.record_query(
                f"q_{i}", 0.050, 3, 0.9, ["doc.md"],
                success=True
            )
        
        health = monitor.check_health()
        self.assertTrue(health["healthy"])
        self.assertEqual(len(health["alerts"]), 0)
    
    def test_health_check_high_latency_warning(self):
        """Test health check with high latency"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record slow queries
        for i in range(20):
            monitor.record_query(
                f"q_{i}", 0.600, 3, 0.9, ["doc.md"],  # 600ms
                success=True
            )
        
        health = monitor.check_health()
        self.assertGreater(len(health["warnings"]), 0)
    
    def test_health_check_high_error_rate(self):
        """Test health check with high error rate"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record 50% errors
        for i in range(10):
            monitor.record_query(f"success_{i}", 0.100, 3, 0.9, ["doc.md"], True)
            monitor.record_query(f"error_{i}", 0.100, 0, 0.0, [], False, error="Test")
        
        health = monitor.check_health()
        self.assertGreater(len(health["warnings"]), 0)
    
    def test_recent_queries(self):
        """Test retrieving recent queries"""
        monitor = get_monitor()
        monitor.reset()
        
        # Record 5 queries
        for i in range(5):
            monitor.record_query(f"q_{i}", 0.100, 3, 0.9, ["doc.md"], True)
        
        recent = monitor.get_recent_queries(3)
        self.assertEqual(len(recent), 3)
        self.assertIn("query_id", recent[0])
        self.assertIn("retrieval_latency_ms", recent[0])


def run_smoke_tests():
    """Run quick smoke tests"""
    print("🔍 Running RAG Safety & Monitoring Smoke Tests...")
    print("=" * 60)
    
    # Test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestSafety))
    suite.addTests(loader.loadTestsFromTestCase(TestRateLimiter))
    suite.addTests(loader.loadTestsFromTestCase(TestMonitoring))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Summary
    print("\n" + "=" * 60)
    if result.wasSuccessful():
        print("✅ All safety & monitoring tests passed!")
    else:
        print(f"❌ {len(result.failures)} failures, {len(result.errors)} errors")
    print("=" * 60)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_smoke_tests()
    exit(0 if success else 1)
