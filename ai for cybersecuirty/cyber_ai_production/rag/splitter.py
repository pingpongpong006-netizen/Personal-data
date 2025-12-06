"""
Document Splitter for RAG System

Splits documents into optimally-sized chunks for embedding and retrieval.
"""

from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_documents(docs: List[Document], chunk_size: int = 500, chunk_overlap: int = 50) -> List[Document]:
    """
    Split documents into chunks optimized for cybersecurity content
    
    Args:
        docs: List of Document objects
        chunk_size: Maximum size of each chunk (default: 500 chars)
        chunk_overlap: Overlap between chunks (default: 50 chars)
        
    Returns:
        List of chunked Document objects
    """
    print(f"✂️  Splitting {len(docs)} documents into chunks...")
    
    # RecursiveCharacterTextSplitter intelligently splits on:
    # 1. Paragraphs (\n\n)
    # 2. Sentences (\n)
    # 3. Words (space)
    # This preserves semantic meaning better than naive splitting
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        length_function=len
    )
    
    chunks = splitter.split_documents(docs)
    
    print(f"✅ Created {len(chunks)} chunks")
    print(f"   Avg chunk size: {sum(len(c.page_content) for c in chunks) // len(chunks)} chars")
    
    return chunks


def split_for_cybersecurity(docs: List[Document]) -> List[Document]:
    """
    Split documents with cybersecurity-specific optimizations
    
    Uses smaller chunks (300 chars) for better precision on:
    - CVE descriptions
    - MITRE ATT&CK techniques
    - Threat intelligence reports
    - IOCs (Indicators of Compromise)
    
    Args:
        docs: List of Document objects
        
    Returns:
        List of chunked Document objects
    """
    return split_documents(docs, chunk_size=300, chunk_overlap=30)
