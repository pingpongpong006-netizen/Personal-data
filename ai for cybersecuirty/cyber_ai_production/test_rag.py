"""
RAG Debugging & Testing Script
Tests if RAG retrieval is working correctly
"""

import sys
sys.path.insert(0, '.')

from rag.embedder import get_embedder
from rag.vector_store import load_vector_store

def test_rag_retrieval():
    print("=" * 60)
    print("🔍 RAG RETRIEVAL TEST")
    print("=" * 60)
    
    # Load embedder
    print("\n1️⃣ Loading embedding model...")
    embedder = get_embedder()
    
    # Load vector store
    print("\n2️⃣ Loading vector store...")
    vectorstore = load_vector_store(embedder, index_path="rag/faiss_index")
    
    if vectorstore is None:
        print("❌ Vector store not found!")
        return
    
    # Test queries
    test_queries = [
        "What is phishing?",
        "How does SQL injection work?",
        "What is MITRE ATT&CK?",
        "What are CVE vulnerabilities?",
        "How to detect ransomware?",
        "Hello, how are you?",
    ]
    
    print("\n3️⃣ Testing different queries...\n")
    print("-" * 60)
    
    for query in test_queries:
        print(f"\n🔎 Query: '{query}'")
        print("-" * 40)
        
        # Get results with scores
        results = vectorstore.similarity_search_with_score(query, k=3)
        
        for i, (doc, score) in enumerate(results, 1):
            source = doc.metadata.get('source', 'Unknown')
            source_name = source.split('\\')[-1].split('/')[-1]
            snippet = doc.page_content[:100].replace('\n', ' ')
            
            print(f"  [{i}] Score: {score:.4f}")
            print(f"      Source: {source_name}")
            print(f"      Snippet: {snippet}...")
        
        print()
    
    print("=" * 60)
    print("✅ RAG RETRIEVAL TEST COMPLETE")
    print("=" * 60)
    print("\n💡 NOTE:")
    print("   - Lower score = MORE relevant (FAISS L2 distance)")
    print("   - Same scores for different queries = problem")
    print("   - Different scores = working correctly!")

if __name__ == "__main__":
    test_rag_retrieval()
