"""
Build RAG Vector Database

Run this script to create/update the RAG knowledge base.

Usage:
    python build_rag.py              # Build from scratch
    python build_rag.py --rebuild    # Force rebuild
    python build_rag.py --add-only   # Add new documents only
"""

import os
import sys
import argparse

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.loader import load_documents
from rag.splitter import split_documents
from rag.embedder import get_embedder
from rag.vector_store import create_or_load_vector_store, add_documents_to_store, load_vector_store


def build_rag_index(data_dir: str = "rag/data", index_path: str = "rag/faiss_index", force_rebuild: bool = False):
    """
    Build RAG vector database
    
    Args:
        data_dir: Directory containing documents
        index_path: Path to save FAISS index
        force_rebuild: If True, rebuild index even if exists
    """
    print("="*60)
    print("🚀 Building RAG Vector Database")
    print("="*60)
    
    # Step 1: Load documents
    print("\n📂 Step 1: Loading documents...")
    docs = load_documents(data_dir)
    
    if len(docs) == 0:
        print("\n⚠️  No documents found!")
        print(f"   Please add files to: {data_dir}")
        print("\n   Supported formats:")
        print("   - PDF files (.pdf)")
        print("   - Text files (.txt)")
        print("   - Markdown files (.md)")
        print("\n   Recommended sources:")
        print("   - MITRE ATT&CK documentation")
        print("   - CVE descriptions")
        print("   - Threat intelligence reports")
        print("   - Security best practices guides")
        return False
    
    # Step 2: Split into chunks
    print("\n✂️  Step 2: Splitting documents...")
    chunks = split_documents(docs)
    
    # Step 3: Load embedding model
    print("\n🧠 Step 3: Loading embedding model...")
    embedder = get_embedder()
    
    # Step 4: Create or load vector store
    print("\n🔨 Step 4: Creating vector store...")
    vectorstore = create_or_load_vector_store(
        chunks=chunks,
        embedder=embedder,
        index_path=index_path,
        force_rebuild=force_rebuild
    )
    
    if vectorstore is None:
        print("\n❌ Failed to create vector store")
        return False
    
    print("\n" + "="*60)
    print("✅ RAG DATABASE BUILD COMPLETE")
    print("="*60)
    print(f"\n📊 Statistics:")
    print(f"   - Documents loaded: {len(docs)}")
    print(f"   - Chunks created: {len(chunks)}")
    print(f"   - Index location: {index_path}")
    print(f"\n💡 Next steps:")
    print(f"   1. Start the AI: python main.py --mode web")
    print(f"   2. RAG will automatically enhance responses")
    print(f"   3. Add more documents to {data_dir} and rebuild")
    
    return True


def add_new_documents(data_dir: str = "rag/data", index_path: str = "rag/faiss_index"):
    """
    Add new documents to existing index
    
    Args:
        data_dir: Directory containing new documents
        index_path: Path to existing FAISS index
    """
    print("="*60)
    print("➕ Adding New Documents to RAG")
    print("="*60)
    
    # Load existing index
    print("\n📂 Loading existing index...")
    embedder = get_embedder()
    vectorstore = load_vector_store(embedder, index_path)
    
    if vectorstore is None:
        print("\n❌ No existing index found. Run without --add-only first.")
        return False
    
    # Load new documents
    print("\n📄 Loading new documents...")
    docs = load_documents(data_dir)
    
    if len(docs) == 0:
        print("\n⚠️  No new documents found")
        return False
    
    # Split documents
    print("\n✂️  Splitting documents...")
    chunks = split_documents(docs)
    
    # Add to existing store
    print("\n➕ Adding to vector store...")
    add_documents_to_store(vectorstore, chunks, index_path)
    
    print("\n✅ Documents added successfully")
    return True


def test_rag_search(index_path: str = "rag/faiss_index"):
    """
    Test RAG search with sample queries
    
    Args:
        index_path: Path to FAISS index
    """
    print("="*60)
    print("🧪 Testing RAG Search")
    print("="*60)
    
    # Load index
    embedder = get_embedder()
    vectorstore = load_vector_store(embedder, index_path)
    
    if vectorstore is None:
        print("\n❌ No index found. Build it first with: python build_rag.py")
        return
    
    # Test queries
    test_queries = [
        "What is a ransomware attack?",
        "How to detect SQL injection?",
        "MITRE ATT&CK techniques",
        "CVE vulnerabilities"
    ]
    
    print("\n🔍 Running test searches...\n")
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 40)
        
        docs = vectorstore.similarity_search(query, k=2)
        
        if docs:
            for i, doc in enumerate(docs):
                source = doc.metadata.get('source', 'Unknown')
                content = doc.page_content[:150].replace('\n', ' ')
                print(f"  [{i+1}] {content}...")
                print(f"      Source: {source}")
        else:
            print("  No results found")
    
    print("\n✅ Test complete")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build RAG vector database")
    parser.add_argument("--rebuild", action="store_true", help="Force rebuild index")
    parser.add_argument("--add-only", action="store_true", help="Add new documents to existing index")
    parser.add_argument("--test", action="store_true", help="Test RAG search")
    parser.add_argument("--data-dir", default="rag/data", help="Directory containing documents")
    parser.add_argument("--index-path", default="rag/faiss_index", help="Path to FAISS index")
    
    args = parser.parse_args()
    
    try:
        if args.test:
            test_rag_search(args.index_path)
        elif args.add_only:
            add_new_documents(args.data_dir, args.index_path)
        else:
            build_rag_index(args.data_dir, args.index_path, args.rebuild)
    except KeyboardInterrupt:
        print("\n\n⚠️  Build interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
