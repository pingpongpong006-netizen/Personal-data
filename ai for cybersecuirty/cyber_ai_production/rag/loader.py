"""
Document Loader for RAG System

Loads PDFs, markdown, and text files from the knowledge base.
"""

import os
import logging
from typing import List
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

logger = logging.getLogger(__name__)


def load_documents(directory: str) -> List[Document]:
    """
    Load documents from a directory
    
    Supports:
    - PDF files (.pdf)
    - Text files (.txt)
    - Markdown files (.md)
    
    Args:
        directory: Path to directory containing documents
        
    Returns:
        List of Document objects
    """
    docs = []
    
    if not os.path.exists(directory):
        print(f"⚠️  Warning: Directory does not exist: {directory}")
        return docs
    
    print(f"📂 Loading documents from: {directory}")
    
    # Walk through directory and subdirectories
    for root, _, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            
            try:
                # Load PDFs
                if file.endswith(".pdf"):
                    print(f"  📄 Loading PDF: {file}")
                    loader = PyPDFLoader(path)
                    docs.extend(loader.load())
                
                # Load text and markdown
                elif file.endswith(".txt") or file.endswith(".md"):
                    print(f"  📝 Loading text: {file}")
                    loader = TextLoader(path, encoding='utf-8')
                    docs.extend(loader.load())
                
            except Exception as e:
                print(f"  ❌ Error loading {file}: {e}")
                continue
    
    print(f"✅ Loaded {len(docs)} documents")
    return docs


def load_from_url(url: str) -> List[Document]:
    """
    Load document from URL (future enhancement)
    
    Args:
        url: URL to load document from
        
    Returns:
        List of Document objects
    """
    # Future: Add web scraping for threat intel feeds
    logger.warning(f"URL loading not yet implemented: {url}")
    return []
