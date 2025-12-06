"""
Retriever for RAG System

Retrieves relevant documents from vector store based on query.
"""

from typing import List
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


def get_retriever(vectorstore: FAISS, k: int = 3, search_type: str = "similarity"):
    """
    Create retriever from vector store
    
    Args:
        vectorstore: FAISS vector store
        k: Number of documents to retrieve
        search_type: Type of search ("similarity" or "mmr")
            - similarity: Standard cosine similarity
            - mmr: Maximal Marginal Relevance (more diverse results)
        
    Returns:
        Retriever object
    """
    print(f"🔍 Creating retriever (k={k}, search_type={search_type})")
    
    retriever = vectorstore.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
    
    return retriever


def retrieve_documents(vectorstore: FAISS, query: str, k: int = 3) -> List[Document]:
    """
    Retrieve relevant documents for a query
    
    Args:
        vectorstore: FAISS vector store
        query: Search query
        k: Number of documents to retrieve
        
    Returns:
        List of relevant Document objects
    """
    print(f"🔍 Searching for: '{query[:50]}...'")
    
    # Similarity search
    docs = vectorstore.similarity_search(query, k=k)
    
    print(f"✅ Found {len(docs)} relevant documents")
    return docs


def retrieve_with_scores(vectorstore: FAISS, query: str, k: int = 3) -> List[tuple]:
    """
    Retrieve documents with relevance scores
    
    Args:
        vectorstore: FAISS vector store
        query: Search query
        k: Number of documents to retrieve
        
    Returns:
        List of (Document, score) tuples
    """
    print(f"🔍 Searching with scores: '{query[:50]}...'")
    
    # Similarity search with scores (lower score = more relevant)
    docs_with_scores = vectorstore.similarity_search_with_score(query, k=k)
    
    print(f"✅ Found {len(docs_with_scores)} documents")
    for i, (doc, score) in enumerate(docs_with_scores):
        print(f"   [{i+1}] Score: {score:.4f} | {doc.page_content[:60]}...")
    
    return docs_with_scores


def retrieve_mmr(vectorstore: FAISS, query: str, k: int = 3, fetch_k: int = 10, lambda_mult: float = 0.5) -> List[Document]:
    """
    Retrieve documents using Maximal Marginal Relevance (MMR)
    
    MMR balances relevance and diversity - useful when you want
    varied perspectives or when query is ambiguous.
    
    Args:
        vectorstore: FAISS vector store
        query: Search query
        k: Number of documents to return
        fetch_k: Number of documents to fetch initially
        lambda_mult: Balance between relevance (1.0) and diversity (0.0)
        
    Returns:
        List of diverse relevant documents
    """
    print(f"🔍 MMR search: '{query[:50]}...'")
    
    docs = vectorstore.max_marginal_relevance_search(
        query,
        k=k,
        fetch_k=fetch_k,
        lambda_mult=lambda_mult
    )
    
    print(f"✅ Found {len(docs)} diverse documents")
    return docs
