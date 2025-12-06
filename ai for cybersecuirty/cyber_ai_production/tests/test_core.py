"""
Test suite for Cyber AI Production
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core import CyberAI, KnowledgeBase


class TestKnowledgeBase(unittest.TestCase):
    """Test knowledge base functionality"""
    
    def setUp(self):
        self.kb = KnowledgeBase()
    
    def test_phishing_response(self):
        """Test phishing knowledge"""
        response = self.kb.get_response("What is phishing?")
        self.assertIsNotNone(response)
        self.assertIn("phishing", response.lower())
        self.assertIn("social engineering", response.lower())
    
    def test_sql_injection_response(self):
        """Test SQL injection knowledge"""
        response = self.kb.get_response("How to prevent SQL injection?")
        self.assertIsNotNone(response)
        self.assertIn("sql injection", response.lower())
        self.assertIn("parameterized", response.lower())
    
    def test_ransomware_response(self):
        """Test ransomware knowledge"""
        response = self.kb.get_response("Tell me about ransomware")
        self.assertIsNotNone(response)
        self.assertIn("ransomware", response.lower())
        self.assertIn("encryption", response.lower())
    
    def test_greeting_response(self):
        """Test greeting handling"""
        response = self.kb.get_response("Hello, how are you?")
        self.assertIsNotNone(response)
        self.assertIn("Cyber AI", response)
    
    def test_unknown_query(self):
        """Test handling of unknown queries"""
        response = self.kb.get_response("xyzabc123randomquery")
        # Should return fallback message, never None
        self.assertIsNotNone(response)
        self.assertIn("cybersecurity", response.lower())


class TestCyberAI(unittest.TestCase):
    """Test AI engine functionality"""
    
    def setUp(self):
        self.ai = CyberAI()
    
    def test_initialization(self):
        """Test AI initialization"""
        self.assertIsNotNone(self.ai)
        self.assertEqual(self.ai.query_count, 0)
        self.assertEqual(self.ai.VERSION, "5.0-Production")
    
    def test_process_query_focused(self):
        """Test focused mode query processing"""
        result = self.ai.process_query("What is phishing?", mode="focused")
        
        self.assertTrue(result["success"])
        self.assertEqual(result["mode"], "focused")
        self.assertIn("response", result)
        self.assertIn("phishing", result["response"].lower())
        self.assertIn("metadata", result)
    
    def test_process_query_comprehensive(self):
        """Test comprehensive mode"""
        result = self.ai.process_query("SQL injection", mode="comprehensive")
        
        self.assertTrue(result["success"])
        self.assertEqual(result["mode"], "comprehensive")
        self.assertIn("Additional Context", result["response"])
    
    def test_query_count_increment(self):
        """Test query counter"""
        initial_count = self.ai.query_count
        self.ai.process_query("test query")
        self.assertEqual(self.ai.query_count, initial_count + 1)
    
    def test_invalid_mode(self):
        """Test invalid mode defaults to focused"""
        result = self.ai.process_query("test", mode="invalid_mode")
        self.assertEqual(result["mode"], "focused")
    
    def test_get_status(self):
        """Test status endpoint"""
        status = self.ai.get_status()
        
        self.assertEqual(status["status"], "operational")
        self.assertEqual(status["version"], "5.0-Production")
        self.assertIn("uptime_seconds", status)
        self.assertIn("total_queries", status)
    
    def test_get_capabilities(self):
        """Test capabilities endpoint"""
        caps = self.ai.get_capabilities()
        
        self.assertEqual(caps["name"], "Cyber AI Production")
        self.assertIn("topics", caps)
        self.assertIn("modes", caps)
        self.assertGreaterEqual(len(caps["topics"]), 15)


class TestResponseStructure(unittest.TestCase):
    """Test response structure consistency"""
    
    def setUp(self):
        self.ai = CyberAI()
    
    def test_response_has_required_fields(self):
        """Test response contains all required fields"""
        result = self.ai.process_query("test")
        
        required_fields = [
            "success", "query", "mode", "response",
            "friendly_response", "metadata"
        ]
        
        for field in required_fields:
            self.assertIn(field, result)
    
    def test_metadata_structure(self):
        """Test metadata contains required information"""
        result = self.ai.process_query("test")
        metadata = result["metadata"]
        
        self.assertIn("processing_time", metadata)
        self.assertIn("timestamp", metadata)
        self.assertIn("version", metadata)
        self.assertIn("mode", metadata)
    
    def test_backward_compatibility(self):
        """Test backward compatibility fields"""
        result = self.ai.process_query("test")
        
        # Should have compatibility fields
        self.assertIn("brain_response", result)
        self.assertIn("data", result)


def run_tests():
    """Run all tests"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestKnowledgeBase))
    suite.addTests(loader.loadTestsFromTestCase(TestCyberAI))
    suite.addTests(loader.loadTestsFromTestCase(TestResponseStructure))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
