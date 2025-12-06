"""
RAG Safety and Production Hardening

Input sanitization, output filtering, and safety checks.
"""

import re
import hashlib
import logging
from typing import Optional, List, Dict, Tuple


logger = logging.getLogger(__name__)


# PII patterns (basic - extend for production)
PII_PATTERNS = {
    "email": re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
    "ssn": re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
    "phone": re.compile(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'),
    "credit_card": re.compile(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'),
    "ipv4": re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b'),  # May be needed for cybersecurity
}


# Sensitive keywords that might indicate PII or credentials
SENSITIVE_KEYWORDS = [
    "password", "secret", "api_key", "token", "credential",
    "private_key", "access_key", "ssn", "social security"
]


def sanitize_query(query: str, max_length: int = 5000) -> Tuple[str, List[str]]:
    """
    Sanitize user query for RAG processing
    
    Args:
        query: Raw user query
        max_length: Maximum allowed query length
        
    Returns:
        Tuple of (sanitized_query, warnings)
    """
    warnings = []
    
    # 1. Length check
    if len(query) > max_length:
        query = query[:max_length]
        warnings.append(f"Query truncated to {max_length} characters")
    
    # 2. Strip whitespace
    query = query.strip()
    
    # 3. Check for empty query
    if not query:
        warnings.append("Empty query")
        return "", warnings
    
    # 4. Check for suspicious patterns (injection attempts)
    suspicious_patterns = [
        r'<script',
        r'javascript:',
        r'eval\(',
        r'exec\(',
        r'__import__',
        r'system\(',
        r'drop\s+table',
        r'union\s+select'
    ]
    
    for pattern in suspicious_patterns:
        if re.search(pattern, query, re.IGNORECASE):
            warnings.append(f"Suspicious pattern detected: {pattern}")
            logger.warning(f"Suspicious query pattern: {pattern}")
    
    # 5. Check for sensitive keywords (warn only, don't block)
    for keyword in SENSITIVE_KEYWORDS:
        if keyword in query.lower():
            warnings.append(f"Query contains sensitive keyword: {keyword}")
            logger.info(f"Query contains sensitive keyword: {keyword}")
    
    return query, warnings


def redact_pii(text: str, redact_ips: bool = False) -> str:
    """
    Redact PII from text before returning to user
    
    Args:
        text: Text to redact
        redact_ips: Whether to redact IP addresses (often needed in cybersecurity context)
        
    Returns:
        Redacted text
    """
    redacted = text
    
    # Redact emails
    redacted = PII_PATTERNS["email"].sub("[EMAIL_REDACTED]", redacted)
    
    # Redact SSNs
    redacted = PII_PATTERNS["ssn"].sub("[SSN_REDACTED]", redacted)
    
    # Redact phone numbers
    redacted = PII_PATTERNS["phone"].sub("[PHONE_REDACTED]", redacted)
    
    # Redact credit cards
    redacted = PII_PATTERNS["credit_card"].sub("[CARD_REDACTED]", redacted)
    
    # Optionally redact IPs (be careful - often needed in security context)
    if redact_ips:
        redacted = PII_PATTERNS["ipv4"].sub("[IP_REDACTED]", redacted)
    
    return redacted


def hash_query(query: str) -> str:
    """
    Create privacy-preserving hash of query for logging
    
    Args:
        query: Query text
        
    Returns:
        SHA256 hash
    """
    return hashlib.sha256(query.encode('utf-8')).hexdigest()[:16]


def validate_sources(sources: List[str], allowed_paths: Optional[List[str]] = None) -> List[str]:
    """
    Validate and sanitize source file paths
    
    Args:
        sources: List of source file paths
        allowed_paths: Optional list of allowed base paths
        
    Returns:
        Validated source list
    """
    validated = []
    
    for source in sources:
        # Basic path traversal check
        if ".." in source or source.startswith("/"):
            logger.warning(f"Suspicious source path: {source}")
            continue
        
        # Check allowed paths if specified
        if allowed_paths:
            if not any(source.startswith(path) for path in allowed_paths):
                logger.warning(f"Source not in allowed paths: {source}")
                continue
        
        validated.append(source)
    
    return validated


def create_safe_response(
    answer: str,
    sources: List[Dict],
    query_hash: str,
    redact_pii_from_answer: bool = True
) -> Dict:
    """
    Create a safe, production-ready response with explainability
    
    Args:
        answer: Generated answer
        sources: Retrieved source documents with scores
        query_hash: Hash of original query
        redact_pii_from_answer: Whether to redact PII from answer
        
    Returns:
        Safe response dictionary with citations
    """
    # Redact PII if requested
    if redact_pii_from_answer:
        answer = redact_pii(answer, redact_ips=False)  # Don't redact IPs in cybersecurity context
    
    # Format sources with citations
    formatted_sources = []
    for i, source in enumerate(sources[:5], 1):  # Top 5 sources max
        formatted_sources.append({
            "id": f"source_{i}",
            "document": source.get("document", "unknown"),
            "score": round(source.get("score", 0.0), 3),
            "snippet": source.get("snippet", "")[:200]  # Limit snippet length
        })
    
    return {
        "answer": answer,
        "sources": formatted_sources,
        "metadata": {
            "query_id": query_hash,
            "num_sources": len(formatted_sources),
            "pii_redacted": redact_pii_from_answer
        }
    }


class RateLimiter:
    """
    Simple in-memory rate limiter for RAG queries
    
    Production should use Redis or similar distributed store
    """
    
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        """
        Initialize rate limiter
        
        Args:
            max_requests: Maximum requests per window
            window_seconds: Time window in seconds
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}  # {client_id: [timestamps]}
        self.lock = __import__('threading').Lock()
    
    def is_allowed(self, client_id: str) -> Tuple[bool, Optional[str]]:
        """
        Check if request is allowed
        
        Args:
            client_id: Unique client identifier (IP, user ID, etc.)
            
        Returns:
            Tuple of (allowed, error_message)
        """
        import time
        
        now = time.time()
        
        with self.lock:
            # Clean old entries
            if client_id in self.requests:
                self.requests[client_id] = [
                    ts for ts in self.requests[client_id]
                    if now - ts < self.window_seconds
                ]
            else:
                self.requests[client_id] = []
            
            # Check limit
            if len(self.requests[client_id]) >= self.max_requests:
                return False, f"Rate limit exceeded: {self.max_requests} requests per {self.window_seconds}s"
            
            # Record request
            self.requests[client_id].append(now)
            return True, None
    
    def get_usage(self, client_id: str) -> Dict:
        """Get current usage for client"""
        import time
        
        now = time.time()
        
        with self.lock:
            if client_id not in self.requests:
                return {
                    "current_requests": 0,
                    "max_requests": self.max_requests,
                    "window_seconds": self.window_seconds,
                    "remaining": self.max_requests
                }
            
            # Clean old entries
            self.requests[client_id] = [
                ts for ts in self.requests[client_id]
                if now - ts < self.window_seconds
            ]
            
            current = len(self.requests[client_id])
            
            return {
                "current_requests": current,
                "max_requests": self.max_requests,
                "window_seconds": self.window_seconds,
                "remaining": self.max_requests - current
            }


# Global rate limiter instance
_global_rate_limiter = None


def get_rate_limiter() -> RateLimiter:
    """Get global rate limiter instance"""
    global _global_rate_limiter
    if _global_rate_limiter is None:
        _global_rate_limiter = RateLimiter(max_requests=100, window_seconds=60)
    return _global_rate_limiter
