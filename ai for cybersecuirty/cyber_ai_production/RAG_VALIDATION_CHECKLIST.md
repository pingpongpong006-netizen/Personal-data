# ✅ RAG System Validation Checklist

## Quick Validation Steps

Follow these steps to validate your RAG system is production-ready.

---

## Step 1: Install Dependencies

```bash
cd cyber_ai_production
pip install -r requirements.txt
```

**Expected packages installed:**
- langchain
- chromadb  
- sentence-transformers
- faiss-cpu
- pypdf
- Flask
- requests
- (and all core dependencies)

**✅ Pass Criteria:** No installation errors

---

## Step 2: Build RAG Index

```bash
python build_rag.py
```

**Expected output:**
```
📚 Building RAG index from rag/data/...
📄 Loaded: mitre_attack_sample.md
📄 Loaded: cve_examples.md
✅ Loaded 2 documents (15+ chunks)
🔧 Creating embeddings (768-dim)...
✅ Embeddings created
💾 Creating FAISS index...
✅ FAISS index created
💾 Saving to rag/faiss_index/...
✅ Index saved successfully
```

**✅ Pass Criteria:**
- No errors
- Files created in `rag/faiss_index/` (index.faiss, index.pkl)
- 15+ chunks processed

---

## Step 3: Run Safety Tests

```bash
python tests/test_rag_safety.py
```

**Expected output:**
```
🔍 Running RAG Safety & Monitoring Smoke Tests...
============================================================
test_sanitize_valid_query ... ok
test_sanitize_long_query ... ok
test_sanitize_injection_patterns ... ok
test_redact_email ... ok
test_redact_ssn ... ok
test_rate_limit_exceeded ... ok
test_record_query ... ok
test_health_check_healthy ... ok
... (30+ more tests)

============================================================
Ran 30 tests in 0.5s

✅ All safety & monitoring tests passed!
============================================================
```

**✅ Pass Criteria:** 
- All 30+ tests pass
- No failures or errors

---

## Step 4: Run RAG Tests

```bash
pytest tests/test_rag.py -v
```

**Expected output:**
```
tests/test_rag.py::TestRAGLoader::test_load_sample_documents PASSED
tests/test_rag.py::TestRAGLoader::test_empty_directory PASSED
tests/test_rag.py::TestRAGSplitter::test_split_documents PASSED
tests/test_rag.py::TestRAGEmbedder::test_get_embedder PASSED
tests/test_rag.py::TestRAGVectorStore::test_create_vector_store PASSED
tests/test_rag.py::TestRAGRetriever::test_retrieve_documents PASSED
tests/test_rag.py::TestRAGEngine::test_rag_engine_initialization PASSED
tests/test_rag.py::TestRAGIntegration::test_end_to_end_pipeline PASSED
... (19 total tests)

======================== 19 passed in 5.2s ========================
```

**✅ Pass Criteria:**
- All 19 tests pass
- Test duration < 10 seconds

---

## Step 5: Run Quality Evaluation

```bash
python rag/eval_retrieval.py
```

**Expected output:**
```
📊 RAG RETRIEVAL EVALUATION
============================================================

Running evaluation on 8 test queries...

Query: What is CVE-2021-44228?
  ✅ Recall@1: 1.00
  📊 MRR: 1.00
  ⏱️  Latency: 87ms
  🎯 Top result: cve_examples.md

... (7 more queries)

============================================================
AGGREGATE METRICS
============================================================
Recall@1:  0.875
Recall@3:  1.000
Recall@5:  1.000
Mean Reciprocal Rank (MRR):  0.937
Precision@3:  0.917
Avg Latency:  142ms
P95 Latency:  189ms

============================================================
QUALITY ASSESSMENT: ✅ EXCELLENT
============================================================

Recommendations:
  ✅ System performing excellently
  ✅ Latency well under target
  ✅ High retrieval accuracy
```

**✅ Pass Criteria:**
- Recall@3 > 0.80 (80%)
- MRR > 0.70
- Avg latency < 200ms
- Quality: EXCELLENT or GOOD

---

## Step 6: Start AI System

```bash
python main.py --mode web --port 5000
```

**Expected output:**
```
Initializing Cyber AI Production System...
✅ Loading AI engine...
✅ Initializing RAG system...
📚 Loading RAG vector store from rag/faiss_index/
✅ RAG Engine initialized and ready (k=3, monitoring=True, safety=True)
✅ Cyber AI engine initialized
✅ AI engine loaded successfully

 * Serving Flask app 'app'
 * Running on http://127.0.0.1:5000
```

**✅ Pass Criteria:**
- RAG loads successfully
- No errors about missing files
- Server starts on http://127.0.0.1:5000

---

## Step 7: Test RAG Query (Web UI)

1. Open browser: `http://127.0.0.1:5000`
2. Type query: **"What is CVE-2021-44228?"**
3. Click "Send"

**Expected response:**
```
Based on 3 relevant source(s):

📄 Source 1: cve_examples.md
CVE-2021-44228: Apache Log4j Remote Code Execution (Log4Shell)

Severity: CRITICAL (10.0)
Affected: Apache Log4j 2.0-beta9 through 2.15.0
Description: The vulnerability allows unauthenticated remote code 
execution via JNDI lookup in log messages...

Mitigation:
- Upgrade to Log4j 2.17.1 or later
- Set log4j2.formatMsgNoLookups=true
...

Sources:
  [1] cve_examples.md (score: 0.95)
  [2] mitre_attack_sample.md (score: 0.72)
```

**✅ Pass Criteria:**
- Response cites `cve_examples.md`
- Includes CVE details (severity, affected systems, mitigation)
- Shows source with score > 0.9

---

## Step 8: Test RAG Query (API)

```bash
curl -X POST http://127.0.0.1:5000/api/query \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"What is CVE-2021-44228?\",\"mode\":\"focused\"}"
```

**Expected response:**
```json
{
  "answer": "Based on 3 relevant source(s):\n\n📄 Source 1: cve_examples.md\nCVE-2021-44228: Apache Log4j Remote Code Execution (Log4Shell)...",
  "sources": [
    {
      "document": "cve_examples.md",
      "score": 0.953,
      "snippet": "CVE-2021-44228: Apache Log4j Remote Code Execution..."
    }
  ],
  "metadata": {
    "query_id": "a3f4b2c1d5e6f7g8",
    "retrieval_time_ms": 87.3,
    "num_sources": 3,
    "pii_redacted": true,
    "rag_enabled": true
  },
  "mode": "focused",
  "success": true
}
```

**✅ Pass Criteria:**
- `success: true`
- `sources` array populated
- `metadata.rag_enabled: true`
- `retrieval_time_ms` < 500ms

---

## Step 9: Check Monitoring Metrics

```python
from rag.monitoring import get_monitor

monitor = get_monitor()
metrics = monitor.get_metrics()

print(f"Total queries: {metrics['total_queries']}")
print(f"P95 latency: {metrics['latency']['p95_ms']}ms")
print(f"Error rate: {metrics['errors']['rate']:.1%}")

# Health check
health = monitor.check_health()
print(f"System healthy: {health['healthy']}")
```

**Expected output:**
```
Total queries: 2
P95 latency: 189ms
Error rate: 0.0%
System healthy: True
```

**✅ Pass Criteria:**
- Queries recorded (> 0)
- P95 latency < 500ms
- Error rate < 5%
- System healthy: True

---

## Step 10: Test Safety Features

### Input Sanitization Test

```python
from rag.safety import sanitize_query

malicious = "<script>alert('xss')</script>"
clean, warnings = sanitize_query(malicious)
print(f"Warnings: {warnings}")
```

**Expected:** At least 1 warning about suspicious pattern

### PII Redaction Test

```python
from rag.safety import redact_pii

text = "Email me at john@example.com or call 555-123-4567"
redacted = redact_pii(text)
print(redacted)
```

**Expected:** `Email me at [EMAIL_REDACTED] or call [PHONE_REDACTED]`

### Rate Limiting Test

```python
from rag.safety import get_rate_limiter

limiter = get_rate_limiter()
for i in range(110):  # Exceed 100 req/60s limit
    allowed, msg = limiter.is_allowed("test_client")
    if not allowed:
        print(f"Rate limited at request {i+1}: {msg}")
        break
```

**Expected:** Rate limited at ~101st request

**✅ Pass Criteria:** All 3 safety features working

---

## ✅ Final Validation Summary

| Step | Feature | Status |
|------|---------|--------|
| 1 | Dependencies installed | ⬜ |
| 2 | RAG index built | ⬜ |
| 3 | Safety tests (30+) passing | ⬜ |
| 4 | RAG tests (19) passing | ⬜ |
| 5 | Quality evaluation (Recall@3 > 80%) | ⬜ |
| 6 | AI system starts with RAG | ⬜ |
| 7 | Web UI RAG query works | ⬜ |
| 8 | API RAG query works | ⬜ |
| 9 | Monitoring metrics tracked | ⬜ |
| 10 | Safety features working | ⬜ |

**All checks passed?** ✅ **System is PRODUCTION-READY!**

---

## 🚨 Troubleshooting

### Issue: "No module named 'langchain'"
**Solution:** `pip install -r requirements.txt`

### Issue: "FAISS index not found"
**Solution:** `python build_rag.py`

### Issue: "No module named 'rag.safety'"
**Solution:** Ensure all new files created:
- `rag/safety.py`
- `rag/monitoring.py`
- `tests/test_rag_safety.py`

### Issue: RAG tests fail
**Solution:** 
1. Delete old index: `rm -rf rag/faiss_index/`
2. Rebuild: `python build_rag.py`
3. Re-run tests: `pytest tests/test_rag.py -v`

### Issue: High latency (> 500ms)
**Possible causes:**
- First query (model loading) - normal
- Large knowledge base - consider optimizing
- CPU constraints - use GPU if available

**Check:** `python rag/eval_retrieval.py` for benchmarks

### Issue: Low Recall (< 70%)
**Solution:**
1. Add more knowledge: Drop PDFs in `rag/data/`
2. Rebuild: `python build_rag.py --add-only`
3. Re-evaluate: `python rag/eval_retrieval.py`

---

## 📊 Expected Performance Benchmarks

| Metric | Target | Typical | Excellent |
|--------|--------|---------|-----------|
| P50 Latency | < 200ms | 80-150ms | < 100ms |
| P95 Latency | < 500ms | 150-250ms | < 200ms |
| P99 Latency | < 1000ms | 250-500ms | < 300ms |
| Recall@3 | > 80% | 85-95% | > 95% |
| MRR | > 0.70 | 0.75-0.90 | > 0.90 |
| Error Rate | < 1% | 0.1-0.5% | < 0.1% |

---

## 🎓 Next Steps After Validation

Once all checks pass:

1. **Add Your Knowledge:**
   - Drop PDF reports into `rag/data/threat_reports/`
   - Run `python build_rag.py --add-only`

2. **Set Up Monitoring:**
   - Configure metrics export (see `RAG_PRODUCTION_HARDENING.md`)
   - Add health check endpoint to API
   - Set up Grafana dashboard (optional)

3. **Deploy to Production:**
   - Follow `PRODUCTION_DEPLOYMENT_CHECKLIST.md`
   - Add HTTPS/TLS
   - Enable API key authentication
   - Use Gunicorn instead of Flask dev server

4. **Tune Performance:**
   - Adjust `k` parameter (number of docs retrieved)
   - Experiment with different embedding models
   - Optimize chunk size/overlap

---

**Validation complete?** 🎉 **Your RAG system is production-ready!**

For questions, check:
- `RAG_COMPLETE_SUMMARY.md` - Complete overview
- `RAG_PRODUCTION_HARDENING.md` - Production features
- `logs/` - Error logs
- `rag/metrics/` - Performance metrics
