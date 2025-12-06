# 🚀 Complete Setup Guide - Choose Your Path

You have **two Python compatibility issues** to solve. Pick the path that works best for you:

---

## ✅ **Path A: Docker (Recommended - No Python Issues)**

**Pros:** Bypasses all Python version conflicts, production-ready, same as deployment  
**Cons:** Requires Docker Desktop installation (~500MB)

### Step 1: Install Docker Desktop

**Download:** https://www.docker.com/products/docker-desktop/

**Windows Installation:**
1. Download Docker Desktop for Windows
2. Run installer
3. Restart computer when prompted
4. Launch Docker Desktop
5. Wait for "Docker Desktop is running" in system tray

**Verify:**
```powershell
docker --version
# Expected: Docker version 24.0.0 or higher
```

### Step 2: Run Quick Start Script

```powershell
cd "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"
.\quick-start-docker.bat
```

**OR manually:**

```powershell
# Build image (first time only, ~3-5 minutes)
docker compose -f docker-compose.dev.yml build

# Start app
docker compose -f docker-compose.dev.yml up -d

# View logs
docker compose -f docker-compose.dev.yml logs -f
```

### Step 3: Test It Works

```powershell
# Health check
curl http://localhost:8000/health

# Test RAG query
curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d '{\"query\":\"What is CVE-2021-44228?\"}'
```

**Access:** http://localhost:8000

---

## ✅ **Path B: Local Python 3.11 (For Development)**

**Pros:** Faster iteration, direct debugging  
**Cons:** Requires Python version switch

### Step 1: Install Python 3.11

**Download:** https://www.python.org/downloads/release/python-3118/

**Installation:**
1. Download "Windows installer (64-bit)"
2. **Check "Add Python 3.11 to PATH"**
3. Click "Install Now"
4. Verify: Open new PowerShell and run `python3.11 --version`

### Step 2: Create New Virtual Environment

```powershell
cd "C:\Users\Dell\Desktop\ai for cybersecuirty"

# Deactivate old venv (if active)
deactivate

# Remove old venv
Remove-Item -Recurse -Force .venv

# Create new venv with Python 3.11
python3.11 -m venv .venv

# Activate
.\.venv\Scripts\Activate.ps1

# Verify Python version
python --version
# Expected: Python 3.11.8 or similar
```

### Step 3: Install Dependencies

```powershell
cd cyber_ai_production

# Upgrade pip
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

### Step 4: Build RAG Index

```powershell
python build_rag.py
```

**Expected output:**
```
📚 Building RAG index from rag/data/...
✅ Loaded 2 documents (15+ chunks)
✅ Embeddings created
✅ FAISS index saved
```

### Step 5: Run Tests

```powershell
# Core tests
python -m pytest tests/test_core.py -v

# RAG tests
python -m pytest tests/test_rag.py -v

# Safety tests
python tests/test_rag_safety.py
```

### Step 6: Start Application

```powershell
# Install Gunicorn alternative for Windows
pip install waitress

# Start server
waitress-serve --port=8000 --threads=4 api.app:app
```

**OR use Flask dev server:**

```powershell
python main.py --mode web --port 8000
```

### Step 7: Test It Works

```powershell
# Health check
curl http://localhost:8000/health

# Test RAG query
curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d '{\"query\":\"What is CVE-2021-44228?\"}'
```

---

## 📊 Comparison

| Feature | Docker (Path A) | Local Python 3.11 (Path B) |
|---------|----------------|---------------------------|
| **Setup Time** | 15-20 min | 10-15 min |
| **Disk Space** | ~1.5GB | ~500MB |
| **Python Issues** | None (isolated) | Must manage version |
| **Production Match** | ✅ Exact | ⚠️ Close |
| **Hot Reload** | ⚠️ Requires rebuild | ✅ Native |
| **Debugging** | ⚠️ Container attach | ✅ Direct |
| **Deployment** | ✅ Same as prod | ⚠️ Different |

**Recommendation:** 
- **Use Docker** if you want production-ready deployment and no Python hassles
- **Use Local Python 3.11** if you need fast iteration and direct debugging

---

## 🐛 Troubleshooting

### Docker Path Issues

**"Docker is not recognized"**
- Install Docker Desktop and restart computer
- Verify: `docker --version`

**"Port 8000 in use"**
```powershell
# Find process
netstat -ano | findstr :8000

# Kill it
taskkill /F /PID <pid>

# Or change port in docker-compose.dev.yml
```

**"Container won't start"**
```powershell
# View logs
docker compose -f docker-compose.dev.yml logs

# Rebuild from scratch
docker compose -f docker-compose.dev.yml down -v
docker compose -f docker-compose.dev.yml build --no-cache
docker compose -f docker-compose.dev.yml up -d
```

### Local Python Issues

**"ImportError: No module named 'cgi'"**
- You're still using Python 3.13
- Verify: `python --version` (should show 3.11.x)
- Fix: Recreate venv with `python3.11`

**"ModuleNotFoundError: langchain"**
```powershell
# Reinstall requirements
pip install -r requirements.txt
```

**"FAISS index not found"**
```powershell
# Rebuild RAG index
python build_rag.py
```

---

## ✅ Verification Checklist

Once running, verify these work:

### Health Check
```powershell
curl http://localhost:8000/health
```
**Expected:** `{"status": "healthy", "rag_enabled": true}`

### Test Query
```powershell
curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d '{\"query\":\"What is phishing?\",\"mode\":\"focused\"}'
```
**Expected:** JSON with `answer`, `sources`, `metadata`

### RAG Query
```powershell
curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d '{\"query\":\"What is CVE-2021-44228?\",\"mode\":\"focused\"}'
```
**Expected:** Answer citing `cve_examples.md` with score > 0.9

### Metrics Endpoint
```powershell
curl http://localhost:8000/metrics
```
**Expected:** Prometheus-format metrics

---

## 🎓 Next Steps

Once your app is running:

1. **Add Knowledge:**
   - Drop PDFs in `rag/data/threat_reports/`
   - Rebuild: `python build_rag.py --add-only` (or `docker compose exec app python build_rag.py --add-only`)

2. **Run Full Tests:**
   ```powershell
   pytest tests/ -v --cov
   ```

3. **Monitor Performance:**
   - Visit http://localhost:8000/metrics
   - Check logs for latency and errors

4. **Deploy to Production:**
   - See `deployment/DEPLOYMENT_GUIDE.md`
   - Use full stack: `docker compose up -d`

---

## 📞 Quick Reference

**Docker Commands:**
```powershell
# Start
docker compose -f docker-compose.dev.yml up -d

# Stop
docker compose -f docker-compose.dev.yml down

# Logs
docker compose -f docker-compose.dev.yml logs -f

# Rebuild
docker compose -f docker-compose.dev.yml up -d --build

# Shell access
docker compose -f docker-compose.dev.yml exec app /bin/bash
```

**Local Commands:**
```powershell
# Activate venv
.\.venv\Scripts\Activate.ps1

# Start server
waitress-serve --port=8000 api.app:app

# Run tests
pytest tests/ -v

# Build RAG
python build_rag.py
```

---

## 🎯 Recommended: Start with Docker

**Why Docker first?**
1. ✅ Zero Python version conflicts
2. ✅ Matches production exactly
3. ✅ One-command startup
4. ✅ Easy cleanup (`docker compose down`)
5. ✅ Includes monitoring stack (optional)

**Once Docker works, you can:**
- Switch to local Python 3.11 for development if needed
- Deploy to staging/production with confidence
- Share exact environment with team

---

**Pick your path and let me know if you hit any issues!** 🚀
