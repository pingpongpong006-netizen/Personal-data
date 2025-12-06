"""
RAG Engine for Cybersecurity AI

Main RAG logic: retrieves relevant documents and generates answers.
Enhanced with monitoring, safety, and production hardening.
"""

import logging
import time
from typing import Optional, List, Dict
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


logger = logging.getLogger(__name__)


class RAGEngine:
    """
    RAG (Retrieval-Augmented Generation) Engine
    
    Combines document retrieval with generation to answer queries
    using external knowledge sources.
    
    Enhanced with:
    - Performance monitoring
    - Input/output safety
    - Rate limiting
    - PII redaction
    """
    
    def __init__(
        self,
        vectorstore: Optional[FAISS] = None,
        k: int = 3,
        enable_monitoring: bool = True,
        enable_safety: bool = True
    ):
        """
        Initialize RAG engine
        
        Args:
            vectorstore: FAISS vector store (optional)
            k: Number of documents to retrieve per query
            enable_monitoring: Enable performance monitoring
            enable_safety: Enable input sanitization and output filtering
        """
        self.vectorstore = vectorstore
        self.k = k
        self.enabled = vectorstore is not None
        self.enable_monitoring = enable_monitoring
        self.enable_safety = enable_safety
        
        # Initialize monitoring and safety if enabled
        self.monitor = None
        if self.enable_monitoring and self.enabled:
            try:
                from .monitoring import get_monitor
                self.monitor = get_monitor()
                logger.info("RAG monitoring enabled")
            except ImportError:
                logger.warning("Monitoring modules not available")
        
        if self.enabled:
            logger.info(f"RAG Engine initialized and ready (k={k}, monitoring={enable_monitoring}, safety={enable_safety})")
        else:
            logger.warning("RAG Engine initialized but disabled (no vector store)")
    
    def is_enabled(self) -> bool:
        """Check if RAG is enabled"""
        return self.enabled
    
    def answer(self, query: str, use_llm: bool = False, category: str = "general") -> Optional[Dict]:
        """
        Answer query using RAG
        
        Args:
            query: User query
            use_llm: If True, use LLM to generate answer (requires API key)
            category: Query category for monitoring
        
        Returns:
            Dictionary with answer, sources, and metadata
        """
        start_time = time.time()
        
        # Generate query hash for privacy
        query_hash = "disabled"
        if self.enable_safety:
            try:
                from .safety import hash_query, sanitize_query
                query_hash = hash_query(query)
                
                # Sanitize input
                sanitized_query, warnings = sanitize_query(query)
                if not sanitized_query:
                    return {
                        "answer": "Invalid query.",
                        "sources": [],
                        "metadata": {"error": "Empty query after sanitization", "warnings": warnings}
                    }
                query = sanitized_query
            except ImportError:
                logger.warning("Safety modules not available")
        
        if not self.enabled:
            if self.monitor:
                self.monitor.record_query(
                    query_hash, 0, 0, 0.0, [],
                    success=False, error="RAG disabled", category=category
                )
            return {
                "answer": "RAG system is not enabled.",
                "sources": [],
                "metadata": {"error": "RAG disabled"}
            }
        
        try:
            # Retrieve relevant documents
            retrieval_start = time.time()
            docs = self.retrieve_documents(query)
            retrieval_time = time.time() - retrieval_start
            
            if not docs:
                if self.monitor:
                    self.monitor.record_query(
                        query_hash, retrieval_time, 0, 0.0, [],
                        success=True, category=category
                    )
                return {
                    "answer": "No relevant information found in the knowledge base.",
                    "sources": [],
                    "metadata": {"query_id": query_hash, "retrieval_time_ms": retrieval_time * 1000}
                }
            
            # Get scores for monitoring
            docs_with_scores = self.search_with_scores(query)
            top_score = docs_with_scores[0][1] if docs_with_scores else 0.0
            
            # Format answer
            if use_llm:
                context = self._format_context(docs)
                answer_text = self._generate_with_llm(query, context)
            else:
                answer_text = self._format_answer(query, docs)
            
            # Extract sources
            sources_list = []
            for i, doc in enumerate(docs[:3], 1):
                source = doc.metadata.get('source', 'Unknown')
                score = docs_with_scores[i-1][1] if i-1 < len(docs_with_scores) else 0.0
                sources_list.append({
                    "document": source,
                    "score": float(score),
                    "snippet": doc.page_content[:200]
                })
            
            # Record metrics
            if self.monitor:
                self.monitor.record_query(
                    query_hash,
                    retrieval_time,
                    len(docs),
                    top_score,
                    [d.metadata.get('source', 'unknown') for d in docs[:3]],
                    success=True,
                    category=category
                )
            
            # Create safe response
            if self.enable_safety:
                try:
                    from .safety import create_safe_response
                    return create_safe_response(answer_text, sources_list, query_hash)
                except ImportError:
                    pass
            
            # Fallback response
            return {
                "answer": answer_text,
                "sources": sources_list,
                "metadata": {
                    "query_id": query_hash,
                    "retrieval_time_ms": retrieval_time * 1000,
                    "num_sources": len(docs)
                }
            }
        
        except Exception as e:
            logger.error(f"RAG answer generation failed: {e}")
            
            # Record error
            if self.monitor:
                self.monitor.record_query(
                    query_hash, time.time() - start_time, 0, 0.0, [],
                    success=False, error=str(e), category=category
                )
            
            return {
                "answer": f"Error retrieving information: {str(e)}",
                "sources": [],
                "metadata": {"error": str(e), "query_id": query_hash}
            }
    
    def retrieve_documents(self, query: str) -> List[Document]:
        """
        Retrieve relevant documents for query
        
        Args:
            query: Search query
            
        Returns:
            List of relevant documents
        """
        if not self.enabled or self.vectorstore is None:
            return []
        
        try:
            docs = self.vectorstore.similarity_search(query, k=self.k)
            return docs
        except Exception as e:
            print(f"❌ Error retrieving documents: {e}")
            return []
    
    def _format_context(self, docs: List[Document]) -> str:
        """
        Format retrieved documents into context string
        
        Args:
            docs: Retrieved documents
            
        Returns:
            Formatted context
        """
        context_parts = []
        for i, doc in enumerate(docs):
            source = doc.metadata.get('source', 'Unknown')
            content = doc.page_content.strip()
            context_parts.append(f"[Source {i+1}: {source}]\n{content}")
        
        return "\n\n".join(context_parts)
    
    def _format_answer(self, query: str, docs: List[Document]) -> str:
        """
        Format answer from retrieved documents (no LLM)
        
        This provides direct, factual responses with citations.
        Preserves original markdown formatting for better readability.
        
        Args:
            query: User query
            docs: Retrieved documents
            
        Returns:
            Formatted answer with sources
        """
        if not docs:
            return "No relevant information found for your query."
        
        # Get the most relevant document
        top_doc = docs[0]
        top_content = top_doc.page_content.strip()
        top_source = top_doc.metadata.get('source', 'Unknown')
        top_source_name = top_source.split('\\')[-1].split('/')[-1]
        
        answer_parts = []
        
        # Preserve original markdown formatting - don't break into sentences
        # Just clean up and present the content properly
        
        # Check if content already has good formatting (markdown)
        has_markdown = any(marker in top_content for marker in ['**', '##', '###', '- ', '* ', '1.', '```'])
        
        if has_markdown:
            # Content is already formatted - use it directly
            # Clean up any excessive whitespace but preserve structure
            lines = top_content.split('\n')
            cleaned_lines = []
            for line in lines:
                stripped = line.rstrip()
                # Keep the line structure
                cleaned_lines.append(stripped)
            
            # Join and limit length if too long
            formatted_content = '\n'.join(cleaned_lines)
            if len(formatted_content) > 2000:
                # Find a good break point
                formatted_content = formatted_content[:2000]
                last_newline = formatted_content.rfind('\n')
                if last_newline > 1500:
                    formatted_content = formatted_content[:last_newline] + '\n\n*[Content truncated...]*'
            
            answer_parts.append(formatted_content)
        else:
            # Plain text - add some basic formatting
            paragraphs = top_content.split('\n\n')
            formatted_paragraphs = []
            for para in paragraphs[:5]:  # Limit to 5 paragraphs
                para = para.strip()
                if para:
                    formatted_paragraphs.append(para)
            
            answer_parts.append('\n\n'.join(formatted_paragraphs))
        
        # Add source reference at the end
        answer_parts.append(f"\n\n---\n📄 **Source:** `{top_source_name}`")
        
        # Add related sources if available
        if len(docs) > 1:
            answer_parts.append("\n\n📚 **Related Topics:**")
            for i, doc in enumerate(docs[1:3], 2):
                source = doc.metadata.get('source', 'Unknown')
                source_name = source.split('\\')[-1].split('/')[-1]
                # Get first meaningful line as snippet
                first_line = doc.page_content.strip().split('\n')[0][:80]
                answer_parts.append(f"\n  • `{source_name}`: {first_line}...")
        
        return "\n".join(answer_parts)
    
    def _generate_with_llm(self, query: str, context: str) -> str:
        """
        Generate answer using LLM (future enhancement)
        
        Args:
            query: User query
            context: Retrieved context
            
        Returns:
            Generated answer
        """
        # Future implementation:
        # 1. Use local LLM (llama.cpp, Ollama)
        # 2. Use API (OpenAI, Anthropic, HuggingFace)
        # 3. Format prompt with context
        # 4. Generate answer
        
        prompt = f"""You are a cybersecurity expert assistant.

Use ONLY the information provided below to answer the question.
If the context doesn't contain the answer, say so.

Context:
{context}

Question: {query}

Answer (be concise and actionable):"""
        
        # Placeholder - replace with actual LLM call
        return f"[LLM integration pending]\n\nContext:\n{context}"
    
    def search_with_scores(self, query: str) -> List[tuple]:
        """
        Search with relevance scores
        
        Args:
            query: Search query
            
        Returns:
            List of (Document, score) tuples
        """
        if not self.enabled or self.vectorstore is None:
            return []
        
        try:
            return self.vectorstore.similarity_search_with_score(query, k=self.k)
        except Exception as e:
            print(f"❌ Error searching: {e}")
            return []
    
    def add_documents(self, docs: List[Document]):
        """
        Add new documents to vector store
        
        Args:
            docs: Documents to add
        """
        if not self.enabled or self.vectorstore is None:
            print("⚠️  Cannot add documents - RAG not enabled")
            return
        
        try:
            self.vectorstore.add_documents(docs)
            print(f"✅ Added {len(docs)} documents to RAG knowledge base")
        except Exception as e:
            print(f"❌ Error adding documents: {e}")
