"""
RAG Monitoring and Metrics

Tracks RAG performance, usage, and health metrics.
"""

import time
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
from collections import defaultdict, deque
from dataclasses import dataclass, asdict
import threading


logger = logging.getLogger(__name__)


@dataclass
class QueryMetrics:
    """Metrics for a single RAG query"""
    query_id: str
    query_text_hash: str  # Hash for privacy
    timestamp: str
    retrieval_latency_ms: float
    num_docs_retrieved: int
    top_score: float
    sources: List[str]
    success: bool
    error: Optional[str] = None


class RAGMonitor:
    """
    Production monitoring for RAG system
    
    Tracks:
    - Query latency (avg, p50, p95, p99)
    - Retrieval success rate
    - Document hit rate
    - Error rate
    - Queries per second
    """
    
    def __init__(self, window_size: int = 1000):
        """
        Initialize RAG monitor
        
        Args:
            window_size: Number of recent queries to keep in memory
        """
        self.window_size = window_size
        self.lock = threading.Lock()
        
        # Metrics storage
        self.query_history = deque(maxlen=window_size)
        self.latencies = deque(maxlen=window_size)
        self.error_count = 0
        self.total_queries = 0
        
        # Aggregated metrics
        self.metrics_by_category = defaultdict(lambda: {
            "count": 0,
            "latencies": [],
            "errors": 0
        })
        
        # Timestamps
        self.start_time = time.time()
        self.last_query_time = None
        
        logger.info("RAG Monitor initialized")
    
    def record_query(
        self,
        query_hash: str,
        retrieval_latency: float,
        num_docs: int,
        top_score: float,
        sources: List[str],
        success: bool = True,
        error: Optional[str] = None,
        category: str = "general"
    ):
        """
        Record a RAG query for monitoring
        
        Args:
            query_hash: Hash of query text (for privacy)
            retrieval_latency: Time to retrieve documents (seconds)
            num_docs: Number of documents retrieved
            top_score: Score of top document
            sources: List of source document IDs
            success: Whether query succeeded
            error: Error message if failed
            category: Query category
        """
        with self.lock:
            self.total_queries += 1
            self.last_query_time = time.time()
            
            # Record metrics
            query_id = f"q_{self.total_queries}"
            latency_ms = retrieval_latency * 1000
            
            metrics = QueryMetrics(
                query_id=query_id,
                query_text_hash=query_hash,
                timestamp=datetime.now().isoformat(),
                retrieval_latency_ms=latency_ms,
                num_docs_retrieved=num_docs,
                top_score=top_score,
                sources=sources[:3],  # Top 3 sources
                success=success,
                error=error
            )
            
            self.query_history.append(metrics)
            self.latencies.append(latency_ms)
            
            if not success:
                self.error_count += 1
            
            # Update category metrics (type-safe)
            cat_metrics = self.metrics_by_category[category]
            if isinstance(cat_metrics["count"], int):
                cat_metrics["count"] += 1
            if isinstance(cat_metrics["latencies"], list):
                cat_metrics["latencies"].append(latency_ms)
            if not success and isinstance(cat_metrics["errors"], int):
                cat_metrics["errors"] += 1
            
            # Keep only recent latencies per category
            if isinstance(cat_metrics["latencies"], list) and len(cat_metrics["latencies"]) > 100:
                cat_metrics["latencies"] = cat_metrics["latencies"][-100:]
    
    def get_metrics(self) -> Dict:
        """
        Get current metrics snapshot
        
        Returns:
            Dictionary with comprehensive metrics
        """
        with self.lock:
            if not self.latencies:
                return {
                    "status": "no_data",
                    "total_queries": 0
                }
            
            sorted_latencies = sorted(self.latencies)
            n = len(sorted_latencies)
            
            uptime = time.time() - self.start_time
            qps = self.total_queries / uptime if uptime > 0 else 0
            
            return {
                "status": "healthy",
                "uptime_seconds": uptime,
                "total_queries": self.total_queries,
                "queries_per_second": qps,
                "error_rate": self.error_count / self.total_queries if self.total_queries > 0 else 0,
                "latency": {
                    "avg_ms": sum(sorted_latencies) / n,
                    "p50_ms": sorted_latencies[int(n * 0.50)],
                    "p95_ms": sorted_latencies[int(n * 0.95)],
                    "p99_ms": sorted_latencies[int(n * 0.99)],
                    "min_ms": sorted_latencies[0],
                    "max_ms": sorted_latencies[-1]
                },
                "errors": {
                    "total": self.error_count,
                    "rate": self.error_count / self.total_queries if self.total_queries > 0 else 0
                },
                "window_size": len(self.query_history)
            }
    
    def get_category_metrics(self) -> Dict:
        """Get metrics broken down by category"""
        with self.lock:
            category_stats = {}
            
            for category, cat_metrics in self.metrics_by_category.items():
                latencies = cat_metrics.get("latencies", [])
                if isinstance(latencies, list) and latencies:
                    sorted_lat = sorted(latencies)
                    n = len(sorted_lat)
                    count = cat_metrics.get("count", 0)
                    errors = cat_metrics.get("errors", 0)
                    
                    # Ensure count is int for division
                    count_val = count if isinstance(count, int) else 0
                    errors_val = errors if isinstance(errors, int) else 0
                    
                    category_stats[category] = {
                        "count": count_val,
                        "avg_latency_ms": sum(sorted_lat) / n,
                        "p95_latency_ms": sorted_lat[int(n * 0.95)],
                        "error_rate": errors_val / count_val if count_val > 0 else 0
                    }
            
            return category_stats
    
    def get_recent_queries(self, n: int = 10) -> List[Dict]:
        """Get recent query metrics"""
        with self.lock:
            recent = list(self.query_history)[-n:]
            return [asdict(q) for q in recent]
    
    def check_health(self) -> Dict:
        """
        Check RAG system health
        
        Returns:
            Health status with warnings/alerts
        """
        metrics = self.get_metrics()
        
        if metrics["status"] == "no_data":
            return {
                "healthy": True,
                "warnings": [],
                "alerts": []
            }
        
        warnings = []
        alerts = []
        
        # Check latency
        if metrics["latency"]["p95_ms"] > 500:
            warnings.append(f"P95 latency high: {metrics['latency']['p95_ms']:.1f}ms")
        
        if metrics["latency"]["p95_ms"] > 1000:
            alerts.append(f"P95 latency critical: {metrics['latency']['p95_ms']:.1f}ms")
        
        # Check error rate
        if metrics["errors"]["rate"] > 0.05:
            warnings.append(f"Error rate elevated: {metrics['errors']['rate']:.1%}")
        
        if metrics["errors"]["rate"] > 0.10:
            alerts.append(f"Error rate critical: {metrics['errors']['rate']:.1%}")
        
        # Check query rate
        if metrics["queries_per_second"] < 0.01 and metrics["total_queries"] > 100:
            warnings.append("Low query rate - system may be underutilized")
        
        healthy = len(alerts) == 0
        
        return {
            "healthy": healthy,
            "warnings": warnings,
            "alerts": alerts,
            "metrics": metrics
        }
    
    def export_metrics(self, filepath: str):
        """Export metrics to JSON file"""
        metrics = {
            "timestamp": datetime.now().isoformat(),
            "summary": self.get_metrics(),
            "by_category": self.get_category_metrics(),
            "recent_queries": self.get_recent_queries(50)
        }
        
        with open(filepath, 'w') as f:
            json.dump(metrics, f, indent=2)
        
        logger.info(f"Metrics exported to {filepath}")
    
    def reset(self):
        """Reset all metrics"""
        with self.lock:
            self.query_history.clear()
            self.latencies.clear()
            self.error_count = 0
            self.total_queries = 0
            self.metrics_by_category.clear()
            self.start_time = time.time()
            self.last_query_time = None
        
        logger.info("Metrics reset")


# Global monitor instance
_global_monitor = None


def get_monitor() -> RAGMonitor:
    """Get global RAG monitor instance"""
    global _global_monitor
    if _global_monitor is None:
        _global_monitor = RAGMonitor()
    return _global_monitor
