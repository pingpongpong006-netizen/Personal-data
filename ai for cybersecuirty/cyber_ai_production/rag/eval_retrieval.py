"""
RAG Retrieval Quality Evaluation

Measures retrieval accuracy, ranking quality, and latency.
"""

import time
import json
from typing import List, Dict, Tuple
from pathlib import Path
import sys

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from rag.embedder import get_embedder
from rag.vector_store import load_vector_store
from rag.retriever import retrieve_with_scores


# Test queries with expected relevant keywords
EVAL_QUERIES = [
    {
        "query": "What is CVE-2021-44228?",
        "expected_keywords": ["log4j", "log4shell", "jndi", "apache"],
        "category": "CVE"
    },
    {
        "query": "How to detect phishing attacks?",
        "expected_keywords": ["email", "phishing", "social engineering", "detection"],
        "category": "MITRE"
    },
    {
        "query": "What is ransomware mitigation?",
        "expected_keywords": ["ransomware", "backup", "encryption", "recovery"],
        "category": "Threat"
    },
    {
        "query": "Explain brute force attacks",
        "expected_keywords": ["brute force", "password", "authentication", "lockout"],
        "category": "MITRE"
    },
    {
        "query": "CVE-2017-0144 EternalBlue",
        "expected_keywords": ["eternalblue", "smb", "windows", "wannacry"],
        "category": "CVE"
    },
    {
        "query": "MITRE ATT&CK lateral movement",
        "expected_keywords": ["lateral movement", "rdp", "smb", "network"],
        "category": "MITRE"
    },
    {
        "query": "How to prevent SQL injection?",
        "expected_keywords": ["sql injection", "prepared statements", "input validation"],
        "category": "Security"
    },
    {
        "query": "Zero-day vulnerability detection",
        "expected_keywords": ["zero-day", "vulnerability", "exploit", "detection"],
        "category": "Threat"
    }
]


def calculate_recall_at_k(retrieved_docs: List, expected_keywords: List[str], k: int = 3) -> float:
    """
    Calculate Recall@k: whether any of the top-k documents contain expected keywords
    
    Args:
        retrieved_docs: List of (doc, score) tuples
        expected_keywords: List of keywords that should appear
        k: Number of top documents to consider
        
    Returns:
        1.0 if at least one keyword found in top-k, else 0.0
    """
    top_k = retrieved_docs[:k]
    
    for doc, _ in top_k:
        content_lower = doc.page_content.lower()
        for keyword in expected_keywords:
            if keyword.lower() in content_lower:
                return 1.0
    
    return 0.0


def calculate_mrr(retrieved_docs: List, expected_keywords: List[str]) -> float:
    """
    Calculate Mean Reciprocal Rank
    
    Args:
        retrieved_docs: List of (doc, score) tuples
        expected_keywords: List of keywords that should appear
        
    Returns:
        1/rank of first relevant document, or 0 if none found
    """
    for rank, (doc, _) in enumerate(retrieved_docs, start=1):
        content_lower = doc.page_content.lower()
        for keyword in expected_keywords:
            if keyword.lower() in content_lower:
                return 1.0 / rank
    
    return 0.0


def calculate_precision_at_k(retrieved_docs: List, expected_keywords: List[str], k: int = 3) -> float:
    """
    Calculate Precision@k: fraction of top-k docs that are relevant
    
    Args:
        retrieved_docs: List of (doc, score) tuples
        expected_keywords: List of keywords that should appear
        k: Number of top documents to consider
        
    Returns:
        Precision score (0.0 to 1.0)
    """
    top_k = retrieved_docs[:k]
    relevant_count = 0
    
    for doc, _ in top_k:
        content_lower = doc.page_content.lower()
        if any(keyword.lower() in content_lower for keyword in expected_keywords):
            relevant_count += 1
    
    return relevant_count / k if k > 0 else 0.0


def evaluate_retrieval(index_path: str = "rag/faiss_index", k: int = 5) -> Dict:
    """
    Evaluate RAG retrieval quality
    
    Args:
        index_path: Path to FAISS index
        k: Number of documents to retrieve
        
    Returns:
        Dictionary with evaluation metrics
    """
    print("="*60)
    print("🔍 RAG RETRIEVAL QUALITY EVALUATION")
    print("="*60)
    
    # Load vector store
    print(f"\n📂 Loading vector store from: {index_path}")
    embedder = get_embedder()
    vectorstore = load_vector_store(embedder, index_path)
    
    if vectorstore is None:
        print("❌ No vector store found. Run 'python build_rag.py' first.")
        return {}
    
    print("✅ Vector store loaded\n")
    
    # Evaluation metrics
    recall_at_1_scores = []
    recall_at_3_scores = []
    recall_at_5_scores = []
    mrr_scores = []
    precision_at_3_scores = []
    latencies = []
    
    results_by_category = {}
    
    print(f"🧪 Running {len(EVAL_QUERIES)} test queries...\n")
    
    for i, test_case in enumerate(EVAL_QUERIES, 1):
        query = test_case["query"]
        expected_keywords = test_case["expected_keywords"]
        category = test_case["category"]
        
        print(f"[{i}/{len(EVAL_QUERIES)}] Query: {query}")
        print(f"    Expected keywords: {', '.join(expected_keywords)}")
        
        # Measure latency
        start_time = time.time()
        retrieved = retrieve_with_scores(vectorstore, query, k=k)
        latency = time.time() - start_time
        latencies.append(latency)
        
        # Calculate metrics
        recall_1 = calculate_recall_at_k(retrieved, expected_keywords, k=1)
        recall_3 = calculate_recall_at_k(retrieved, expected_keywords, k=3)
        recall_5 = calculate_recall_at_k(retrieved, expected_keywords, k=5)
        mrr = calculate_mrr(retrieved, expected_keywords)
        precision_3 = calculate_precision_at_k(retrieved, expected_keywords, k=3)
        
        recall_at_1_scores.append(recall_1)
        recall_at_3_scores.append(recall_3)
        recall_at_5_scores.append(recall_5)
        mrr_scores.append(mrr)
        precision_at_3_scores.append(precision_3)
        
        # Store by category
        if category not in results_by_category:
            results_by_category[category] = {
                "recall_3": [],
                "mrr": []
            }
        results_by_category[category]["recall_3"].append(recall_3)
        results_by_category[category]["mrr"].append(mrr)
        
        print(f"    ✓ Recall@1: {recall_1:.2f} | Recall@3: {recall_3:.2f} | MRR: {mrr:.3f} | Latency: {latency:.3f}s")
        
        # Show top result
        if retrieved:
            top_doc, top_score = retrieved[0]
            snippet = top_doc.page_content[:100].replace('\n', ' ')
            print(f"    Top result (score={top_score:.3f}): {snippet}...\n")
    
    # Calculate aggregate metrics
    print("\n" + "="*60)
    print("📊 AGGREGATE METRICS")
    print("="*60)
    
    metrics = {
        "recall_at_1": sum(recall_at_1_scores) / len(recall_at_1_scores) if recall_at_1_scores else 0,
        "recall_at_3": sum(recall_at_3_scores) / len(recall_at_3_scores) if recall_at_3_scores else 0,
        "recall_at_5": sum(recall_at_5_scores) / len(recall_at_5_scores) if recall_at_5_scores else 0,
        "mean_reciprocal_rank": sum(mrr_scores) / len(mrr_scores) if mrr_scores else 0,
        "precision_at_3": sum(precision_at_3_scores) / len(precision_at_3_scores) if precision_at_3_scores else 0,
        "avg_latency_ms": (sum(latencies) / len(latencies) * 1000) if latencies else 0,
        "p95_latency_ms": sorted(latencies)[int(len(latencies) * 0.95)] * 1000 if latencies else 0,
        "total_queries": len(EVAL_QUERIES)
    }
    
    print(f"\n✅ Recall@1:  {metrics['recall_at_1']:.1%} (found in top-1 result)")
    print(f"✅ Recall@3:  {metrics['recall_at_3']:.1%} (found in top-3 results)")
    print(f"✅ Recall@5:  {metrics['recall_at_5']:.1%} (found in top-5 results)")
    print(f"✅ MRR:       {metrics['mean_reciprocal_rank']:.3f} (ranking quality)")
    print(f"✅ Precision@3: {metrics['precision_at_3']:.1%} (relevance of top-3)")
    print(f"\n⚡ Avg Latency: {metrics['avg_latency_ms']:.1f}ms")
    print(f"⚡ P95 Latency: {metrics['p95_latency_ms']:.1f}ms")
    
    # By category
    print("\n" + "="*60)
    print("📂 METRICS BY CATEGORY")
    print("="*60)
    
    for category, cat_metrics in results_by_category.items():
        avg_recall = sum(cat_metrics["recall_3"]) / len(cat_metrics["recall_3"])
        avg_mrr = sum(cat_metrics["mrr"]) / len(cat_metrics["mrr"])
        print(f"\n{category}:")
        print(f"  Recall@3: {avg_recall:.1%}")
        print(f"  MRR: {avg_mrr:.3f}")
    
    # Quality assessment
    print("\n" + "="*60)
    print("🎯 QUALITY ASSESSMENT")
    print("="*60)
    
    if metrics['recall_at_3'] >= 0.9:
        quality = "EXCELLENT ✅"
    elif metrics['recall_at_3'] >= 0.8:
        quality = "GOOD ✅"
    elif metrics['recall_at_3'] >= 0.7:
        quality = "ACCEPTABLE ⚠️"
    else:
        quality = "NEEDS IMPROVEMENT ❌"
    
    print(f"\nOverall Quality: {quality}")
    print(f"\nRecommendations:")
    
    if metrics['recall_at_3'] < 0.8:
        print("  • Consider reducing chunk size (300-400 chars)")
        print("  • Try different embedding model (multi-qa-mpnet)")
        print("  • Add more diverse training documents")
    
    if metrics['avg_latency_ms'] > 500:
        print("  • Consider using all-MiniLM-L6-v2 (faster)")
        print("  • Implement caching for common queries")
        print("  • Use FAISS-GPU for larger datasets")
    
    if metrics['recall_at_3'] >= 0.8 and metrics['avg_latency_ms'] < 200:
        print("  ✅ System is well-tuned!")
    
    # Save results
    results_file = "rag/eval_results.json"
    with open(results_file, 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"\n💾 Results saved to: {results_file}")
    
    return metrics


if __name__ == "__main__":
    import sys
    
    index_path = sys.argv[1] if len(sys.argv) > 1 else "rag/faiss_index"
    
    try:
        metrics = evaluate_retrieval(index_path)
    except Exception as e:
        print(f"\n❌ Evaluation failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
