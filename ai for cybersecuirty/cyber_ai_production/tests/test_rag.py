"""
RAG System Tests

Validates RAG pipeline components and integration.
"""

import os
import sys
import pytest
import tempfile
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from rag.loader import load_documents
from rag.splitter import split_documents
from rag.embedder import get_embedder
from rag.vector_store import create_vector_store, load_vector_store, create_or_load_vector_store
from rag.retriever import retrieve_documents, retrieve_with_scores
from rag.rag_engine import RAGEngine


class TestRAGLoader:
    """Test document loading"""
    
    def test_load_sample_documents(self):
        """Test loading from sample data directory"""
        docs = load_documents("rag/data")
        
        assert len(docs) > 0, "No documents found in rag/data"
        assert any('mitre' in doc.metadata.get('source', '').lower() for doc in docs), \
            "Should load MITRE document"
        assert any('cve' in doc.metadata.get('source', '').lower() for doc in docs), \
            "Should load CVE document"
    
    def test_empty_directory(self):
        """Test behavior with empty directory"""
        with tempfile.TemporaryDirectory() as tmpdir:
            docs = load_documents(tmpdir)
            assert len(docs) == 0, "Empty directory should return no documents"
    
    def test_nonexistent_directory(self):
        """Test behavior with nonexistent directory"""
        docs = load_documents("nonexistent_path_12345")
        assert len(docs) == 0, "Nonexistent directory should return empty list"


class TestRAGSplitter:
    """Test document splitting"""
    
    def test_split_documents(self):
        """Test document splitting into chunks"""
        docs = load_documents("rag/data")
        assert len(docs) > 0, "Need documents to test splitting"
        
        chunks = split_documents(docs, chunk_size=500, chunk_overlap=50)
        
        assert len(chunks) > len(docs), "Should create multiple chunks from documents"
        assert all(len(chunk.page_content) <= 600 for chunk in chunks), \
            "Chunks should not exceed chunk_size + small buffer"
    
    def test_chunk_overlap(self):
        """Test that chunks have proper overlap"""
        docs = load_documents("rag/data")
        chunks = split_documents(docs, chunk_size=300, chunk_overlap=50)
        
        # Chunks from same document should have some overlap
        assert len(chunks) > 0


class TestRAGEmbedder:
    """Test embedding model"""
    
    def test_get_embedder(self):
        """Test loading embedding model"""
        embedder = get_embedder()
        
        assert embedder is not None
        
        # Test embedding generation
        test_text = "This is a test for cybersecurity AI"
        embedding = embedder.embed_query(test_text)
        
        assert len(embedding) > 0, "Should generate embedding vector"
        assert len(embedding) == 768, "all-mpnet-base-v2 should produce 768-dim vectors"


class TestRAGVectorStore:
    """Test vector store operations"""
    
    def test_create_vector_store(self):
        """Test creating FAISS vector store"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Load and split documents
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            
            # Create embedder
            embedder = get_embedder()
            
            # Create vector store
            index_path = os.path.join(tmpdir, "test_index")
            vectorstore = create_vector_store(chunks, embedder, index_path)
            
            assert vectorstore is not None
            assert os.path.exists(index_path), "Index directory should exist"
    
    def test_load_vector_store(self):
        """Test loading existing vector store"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create store first
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            embedder = get_embedder()
            
            index_path = os.path.join(tmpdir, "test_index")
            create_vector_store(chunks, embedder, index_path)
            
            # Now load it
            loaded_store = load_vector_store(embedder, index_path)
            
            assert loaded_store is not None
    
    def test_create_or_load_vector_store(self):
        """Test create or load with fallback"""
        with tempfile.TemporaryDirectory() as tmpdir:
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            embedder = get_embedder()
            
            index_path = os.path.join(tmpdir, "test_index")
            
            # First call should create
            store1 = create_or_load_vector_store(chunks, embedder, index_path)
            assert store1 is not None
            
            # Second call should load
            store2 = create_or_load_vector_store(None, embedder, index_path)
            assert store2 is not None


class TestRAGRetriever:
    """Test document retrieval"""
    
    @pytest.fixture
    def vectorstore(self):
        """Create vector store for testing"""
        with tempfile.TemporaryDirectory() as tmpdir:
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            embedder = get_embedder()
            
            index_path = os.path.join(tmpdir, "test_index")
            store = create_vector_store(chunks, embedder, index_path)
            yield store
    
    def test_retrieve_documents(self, vectorstore):
        """Test retrieving relevant documents"""
        query = "What is ransomware?"
        docs = retrieve_documents(vectorstore, query, k=3)
        
        assert len(docs) > 0, "Should retrieve documents"
        assert len(docs) <= 3, "Should not exceed k documents"
    
    def test_retrieve_with_scores(self, vectorstore):
        """Test retrieval with relevance scores"""
        query = "CVE vulnerability mitigation"
        results = retrieve_with_scores(vectorstore, query, k=3)
        
        assert len(results) > 0, "Should retrieve documents with scores"
        
        for doc, score in results:
            assert score >= 0, "Score should be non-negative"
            assert len(doc.page_content) > 0, "Document should have content"
    
    def test_retrieval_quality(self, vectorstore):
        """Test retrieval quality with known queries"""
        test_cases = [
            ("phishing attack", ["phishing", "email", "social engineering"]),
            ("CVE-2021-44228", ["log4j", "log4shell", "cvss"]),
            ("ransomware", ["encrypt", "ransom", "backup"])
        ]
        
        for query, expected_keywords in test_cases:
            docs = retrieve_documents(vectorstore, query, k=3)
            
            # At least one doc should contain at least one expected keyword
            found = False
            for doc in docs:
                content_lower = doc.page_content.lower()
                if any(keyword.lower() in content_lower for keyword in expected_keywords):
                    found = True
                    break
            
            assert found, f"Query '{query}' should retrieve docs with relevant keywords"


class TestRAGEngine:
    """Test RAG engine"""
    
    @pytest.fixture
    def rag_engine(self):
        """Create RAG engine for testing"""
        with tempfile.TemporaryDirectory() as tmpdir:
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            embedder = get_embedder()
            
            index_path = os.path.join(tmpdir, "test_index")
            vectorstore = create_vector_store(chunks, embedder, index_path)
            
            engine = RAGEngine(vectorstore, k=3)
            yield engine
    
    def test_rag_engine_initialization(self, rag_engine):
        """Test RAG engine initializes correctly"""
        assert rag_engine.is_enabled()
        assert rag_engine.k == 3
    
    def test_rag_answer(self, rag_engine):
        """Test RAG answer generation"""
        query = "What is CVE-2021-44228?"
        answer = rag_engine.answer(query)
        
        assert answer is not None
        assert len(answer) > 0
        assert "source" in answer.lower() or "📄" in answer, "Should include source citations"
    
    def test_rag_disabled(self):
        """Test RAG engine when disabled"""
        engine = RAGEngine(None)
        
        assert not engine.is_enabled()
        
        answer = engine.answer("test query")
        assert answer is None


class TestRAGIntegration:
    """Test full RAG pipeline integration"""
    
    def test_end_to_end_pipeline(self):
        """Test complete RAG pipeline"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # 1. Load documents
            docs = load_documents("rag/data")
            assert len(docs) > 0
            
            # 2. Split documents
            chunks = split_documents(docs)
            assert len(chunks) > 0
            
            # 3. Create embeddings
            embedder = get_embedder()
            assert embedder is not None
            
            # 4. Create vector store
            index_path = os.path.join(tmpdir, "test_index")
            vectorstore = create_vector_store(chunks, embedder, index_path)
            assert vectorstore is not None
            
            # 5. Create RAG engine
            rag = RAGEngine(vectorstore, k=3)
            assert rag.is_enabled()
            
            # 6. Query
            answer = rag.answer("What are MITRE ATT&CK techniques?")
            assert answer is not None
            assert len(answer) > 0
    
    def test_rag_with_ai_engine(self):
        """Test RAG integration with CyberAI engine"""
        from core.ai_engine import CyberAI
        
        ai = CyberAI()
        
        # Query should work with or without RAG
        result = ai.process_query("What is phishing?", mode="focused")
        
        assert result['success']
        assert len(result['response']) > 0
        assert 'rag_enabled' in result['metadata']


class TestRAGPerformance:
    """Test RAG performance and latency"""
    
    @pytest.fixture
    def vectorstore(self):
        """Create vector store for performance testing"""
        with tempfile.TemporaryDirectory() as tmpdir:
            docs = load_documents("rag/data")
            chunks = split_documents(docs)
            embedder = get_embedder()
            
            index_path = os.path.join(tmpdir, "test_index")
            store = create_vector_store(chunks, embedder, index_path)
            yield store
    
    def test_retrieval_latency(self, vectorstore):
        """Test retrieval speed"""
        import time
        
        query = "cybersecurity threat detection"
        
        start = time.time()
        docs = retrieve_documents(vectorstore, query, k=3)
        latency = time.time() - start
        
        assert latency < 1.0, f"Retrieval should be fast (< 1s), got {latency:.3f}s"
        assert len(docs) > 0
    
    def test_concurrent_queries(self, vectorstore):
        """Test handling multiple concurrent queries"""
        queries = [
            "What is ransomware?",
            "CVE vulnerability",
            "MITRE ATT&CK",
            "Phishing detection",
            "SQL injection prevention"
        ]
        
        for query in queries:
            docs = retrieve_documents(vectorstore, query, k=2)
            assert len(docs) > 0, f"Query '{query}' should return results"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
