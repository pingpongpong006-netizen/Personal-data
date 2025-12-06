# 🐳 Docker Quick Start Guide

**The fastest way to get Cybersecurity AI running - no Python version issues!**

---

## ⚡ Super Quick Start (2 Commands)

### Windows

```cmd
cd cyber_ai_production
quick-start-docker.bat
```

### Linux/Mac

```bash
cd cyber_ai_production
chmod +x quick-start-docker.sh
./quick-start-docker.sh
```

**That's it!** The app will be running at http://localhost:8000

---

## 🎯 Manual Quick Start (3 Commands)

If you prefer to run commands manually:

### Step 1: Build the Image

```bash
cd cyber_ai_production
docker compose -f docker-compose.dev.yml build
```

**Expected:** Docker pulls Python 3.11 base image and installs all dependencies (~2-3 minutes first time)

### Step 2: Start the Application

```bash
docker compose -f docker-compose.dev.yml up -d
```

**Expected:** Container starts in detached mode

### Step 3: Verify It's Running

```bash
# Health check
curl http://localhost:8000/health

# Test RAG query
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query":"What is CVE-2021-44228?","mode":"focused"}'
```

**Expected:** JSON response with answer, sources, and metadata

---

## 🔍 View Logs

```bash
# Follow logs in real-time
docker compose -f docker-compose.dev.yml logs -f

# View last 50 lines
docker compose -f docker-compose.dev.yml logs --tail=50

# View only app logs
docker compose -f docker-compose.dev.yml logs -f app
```

---

## 🛠️ Common Commands

### Start

```bash
docker compose -f docker-compose.dev.yml up -d
```

### Stop

```bash
docker compose -f docker-compose.dev.yml down
```

### Restart

```bash
docker compose -f docker-compose.dev.yml restart
```

### Rebuild After Code Changes

```bash
docker compose -f docker-compose.dev.yml up -d --build
```

### Execute Commands Inside Container

```bash
# Rebuild RAG index
docker compose -f docker-compose.dev.yml exec app python build_rag.py

# Run tests
docker compose -f docker-compose.dev.yml exec app pytest tests/ -v

# Open shell
docker compose -f docker-compose.dev.yml exec app /bin/bash
```

### Clean Up Everything

```bash
# Stop and remove containers + volumes
docker compose -f docker-compose.dev.yml down -v

# Remove images too
docker compose -f docker-compose.dev.yml down -v --rmi all
```

---

## 📊 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **App** | http://localhost:8000 | Main application |
| **Health Check** | http://localhost:8000/health | Service status |
| **Metrics** | http://localhost:8000/metrics | Performance metrics |

---

## 🐛 Troubleshooting

### Container won't start

```bash
# View detailed logs
docker compose -f docker-compose.dev.yml logs

# Check container status
docker compose -f docker-compose.dev.yml ps

# Rebuild from scratch
docker compose -f docker-compose.dev.yml down -v
docker compose -f docker-compose.dev.yml build --no-cache
docker compose -f docker-compose.dev.yml up -d
```

### Port 8000 already in use

```bash
# Find what's using port 8000
# Windows
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000

# Kill the process or change port in docker-compose.dev.yml:
# ports:
#   - "8001:8000"  # Use 8001 instead
```

### RAG index not built

```bash
# Build RAG index inside container
docker compose -f docker-compose.dev.yml exec app python build_rag.py

# Or rebuild container (it auto-builds on startup)
docker compose -f docker-compose.dev.yml up -d --force-recreate
```

### Changes not reflected

```bash
# For development changes, rebuild:
docker compose -f docker-compose.dev.yml up -d --build

# Or if using volume mounts (code changes auto-reload):
docker compose -f docker-compose.dev.yml restart
```

---

## 🚀 Full Production Stack

To run the **complete stack** (App + Redis + Nginx + Prometheus + Grafana):

```bash
# Use full production compose
docker compose up -d

# Access points:
# - App: http://localhost:8000
# - Nginx: http://localhost (proxies to app)
# - Prometheus: http://localhost:9090
# - Grafana: http://localhost:3000 (admin/changeme)
```

See `deployment/DEPLOYMENT_GUIDE.md` for full production deployment.

---

## ✅ Verification Checklist

- [ ] Docker installed and running
- [ ] Image built successfully (`docker images | grep cyberai`)
- [ ] Container running (`docker ps | grep cyberai-dev`)
- [ ] Health check passes (`curl http://localhost:8000/health`)
- [ ] RAG query works (test with CVE query)
- [ ] Logs show no errors (`docker compose -f docker-compose.dev.yml logs`)

---

## 🎓 Next Steps

Once Docker is working:

1. **Add your knowledge**: Drop PDFs in `rag/data/` and rebuild RAG index
2. **Run tests**: `docker compose -f docker-compose.dev.yml exec app pytest tests/ -v`
3. **Monitor metrics**: Visit http://localhost:8000/metrics
4. **Deploy to production**: See `deployment/DEPLOYMENT_GUIDE.md`

---

## 💡 Why Docker?

✅ **No Python version conflicts** - Uses Python 3.11 internally  
✅ **Reproducible** - Same environment everywhere  
✅ **Fast setup** - 2 commands to running app  
✅ **Production-ready** - Same setup for dev/staging/prod  
✅ **Easy cleanup** - `docker compose down` removes everything  

---

**Need help?** Check logs with `docker compose -f docker-compose.dev.yml logs -f`

Your app is now running at **http://localhost:8000** 🎉
