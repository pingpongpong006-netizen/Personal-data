#!/usr/bin/env python3
"""Test different queries to verify RAG response variety"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_query(query: str):
    """Test a single query and print response"""
    print(f"\n{'='*60}")
    print(f"QUERY: {query}")
    print(f"{'='*60}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/query",
            json={"query": query},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n📝 RESPONSE:")
            resp_text = data.get('response', 'No response') or ''
            print(resp_text[:500])
            print(f"\n📊 Sources: {data.get('sources', [])}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("\n🔍 Testing RAG Response Variety")
    print("="*60)
    
    queries = [
        "What is SQL injection?",
        "What is phishing?",
        "What is a DDoS attack?",
        "What is ransomware?",
        "Tell me about Log4Shell vulnerability"
    ]
    
    for q in queries:
        test_query(q)
    
    print("\n\n✅ Test complete!")
