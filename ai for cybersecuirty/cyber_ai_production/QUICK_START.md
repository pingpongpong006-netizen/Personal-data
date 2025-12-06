# 🚀 Cyber AI - Quick Start Guide

## ✅ Option 1: Local Python (NO Docker needed)

### Start AI Server:
```
Double-click: start_local.bat
```

**Access at:** http://localhost:8000

---

## 🐋 Option 2: Docker (When Docker is working)

### Build & Run:
```bash
docker compose -f docker-compose.dev.yml up --build
```

**Access at:** http://localhost:8000

---

## 📡 Test Your AI

### Health Check:
```
http://localhost:8000/health
```

### Ask a Question:
```
http://localhost:8000/query?q=what+is+phishing
```

### View Metrics:
```
http://localhost:8000/metrics
```

---

## 🔧 Troubleshooting

### Docker hanging?
1. Close Docker Desktop
2. Run: `wsl --shutdown`
3. Restart Docker Desktop
4. Or use **start_local.bat** instead!

### Python not found?
Install Python 3.11+ from python.org

### Port 8000 already in use?
Edit `start_local.bat` and change `8000` to `8001`

---

## 📚 Documentation

- **Full Guide:** ULTIMATE_IT_CYBER_AI_COMPLETE.md
- **Deployment:** CYBERSECURITY_DEPLOYMENT_GUIDE.md
- **Enterprise:** ENTERPRISE_INTEGRATION_GUIDE.md
