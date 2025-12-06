# 🛡️ Cyber AI Production

**Production-Ready Cybersecurity Intelligence Assistant with RAG**

Version 6.0 | Clean Architecture | RAG-Enhanced | Production-Hardened

---

## 🎯 Overview

Cyber AI is a **professional-grade cybersecurity assistant** with expert knowledge across 25+ security topics. Now enhanced with **RAG (Retrieval-Augmented Generation)** for advanced knowledge retrieval, comprehensive safety features, and enterprise-grade monitoring.

### ✨ Version 6.0 Highlights

**🚀 RAG System (New)**
- Advanced semantic search with FAISS vector database
- 768-dimensional embeddings (all-mpnet-base-v2)
- Sample knowledge: 10+ MITRE ATT&CK techniques, 6 critical CVEs
- Automatic integration with fallback to rule-based knowledge

**🛡️ Production Safety (New)**
- Input sanitization (injection detection, length limits)
- PII redaction (emails, SSNs, phones, credit cards)
- Rate limiting (100 req/60s per client)
- Privacy-preserving logging (query hashing)

**📊 Monitoring & Observability (New)**
- Performance metrics (latency p50/p95/p99, QPS, error rate)
- Health checks with automatic alerts
- Category-based analysis (CVE, MITRE, Threat, General)
- Metrics export for Grafana/Prometheus

**🧪 Testing & Quality (Enhanced)**
- 58 total tests (39 core + 19 RAG)
- 30+ safety/monitoring tests
- Quality evaluation (Recall@k, MRR, Precision@k)
- Performance benchmarks (P95 < 500ms target)

### ✨ Core Features

- ✅ **Expert Knowledge Base** - 25+ cybersecurity topics (Phishing, Ransomware, SQL Injection, XSS, Firewalls, etc.)
- ✅ **Multiple Modes** - Focused, Comprehensive, Creative, Predictive, Autonomous
- ✅ **Web Interface** - ChatGPT-style UI with conversation history
- ✅ **RESTful API** - Easy integration with other systems
- ✅ **CLI Mode** - Terminal-based interaction
- ✅ **Production Ready** - Clean code, proper logging, error handling
- ✅ **Zero Complexity** - Single clear entry point, no confusing duplicates

---

## 📁 Project Structure

```
cyber_ai_production/
├── core/                      # Core AI engine
│   ├── __init__.py
│   ├── ai_engine.py          # Main orchestrator
│   └── knowledge_base.py     # Cybersecurity knowledge
│
├── api/                       # Web API layer
│   ├── __init__.py
│   └── app.py                # Flask application
│
├── deployment/                # Deployment files
│   ├── start.bat             # Windows launcher
│   ├── start.sh              # Linux/Mac launcher
│   └── config.json           # Configuration
│
├── tests/                     # Test suite
│   └── (test files)
│
├── docs/                      # Documentation
│   └── (documentation files)
│
├── main.py                    # Single entry point
└── requirements.txt           # Dependencies
```

---

## 🚀 RAG System (Retrieval-Augmented Generation)

### What is RAG?

RAG enhances the AI with **semantic search** over external knowledge sources. Instead of relying only on pre-programmed rules, the AI can:
- 📄 Search through PDFs, reports, CVE databases
- 🔍 Find relevant information using vector similarity
- 📚 Cite sources with confidence scores
- 🎯 Provide more accurate, up-to-date answers

### Quick RAG Setup

```bash
# 1. Build RAG index from sample knowledge
python build_rag.py

# 2. Test RAG quality (Recall, MRR, latency)
python rag/eval_retrieval.py

# 3. Run safety tests
python tests/test_rag_safety.py

# 4. Start AI with RAG enabled
python main.py --mode web
```

### RAG Features

- **FAISS Vector Database**: Fast semantic search with 768-dim embeddings
- **Intelligent Chunking**: Preserves semantic meaning (500 chars, 50 overlap)
- **Sample Knowledge**: 10+ MITRE ATT&CK techniques, 6 critical CVEs
- **Auto-fallback**: Graceful degradation to rule-based KB if RAG fails
- **Production Safety**: Input sanitization, PII redaction, rate limiting
- **Monitoring**: P95 latency tracking, error rates, health checks

### RAG Documentation

- `RAG_QUICKSTART.md` - 5-minute setup guide
- `RAG_SYSTEM_COMPLETE.md` - Comprehensive overview  
- `RAG_PRODUCTION_HARDENING.md` - Safety & monitoring
- `RAG_COMPLETE_SUMMARY.md` - Complete summary

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8+
- Virtual environment (recommended)

### 2. Installation

```bash
# Navigate to cyber_ai_production folder
cd cyber_ai_production

# Install dependencies
pip install -r requirements.txt
```

### 3. Run in Web Mode (Recommended)

**Windows:**
```cmd
deployment\start.bat
```

**Linux/Mac:**
```bash
chmod +x deployment/start.sh
./deployment/start.sh
```

**Or manually:**
```bash
python main.py --mode web --port 5000
```

Then open: **http://127.0.0.1:5000**

### 4. Run in CLI Mode

```bash
python main.py --mode cli
```

---

## 💻 Usage Examples

### Web Interface

1. Open http://127.0.0.1:5000
2. Type your cybersecurity question
3. Get expert-level responses instantly

**Example queries:**
- "What is phishing?"
- "How to prevent SQL injection?"
- "Best practices for firewall security"
- "Ransomware protection strategies"

### API Usage

**Query Endpoint:**
```bash
curl -X POST http://127.0.0.1:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is ransomware?", "mode": "focused"}'
```

**Status Endpoint:**
```bash
curl http://127.0.0.1:5000/api/status
```

**Capabilities Endpoint:**
```bash
curl http://127.0.0.1:5000/api/capabilities
```

### CLI Mode

```
$ python main.py --mode cli

🔹 Your Question: What is phishing?

🛡️ CYBER AI RESPONSE:
----------------------------------------------------------------------
Phishing is a social engineering attack where attackers impersonate 
legitimate entities to steal sensitive information...

**Common Types:**
- Email phishing (mass emails)
- Spear phishing (targeted attacks)
...
----------------------------------------------------------------------
⏱️  Processing time: 0.003s
```

---

## 📚 Available Topics

Cyber AI provides expert guidance on:

### 🛡️ Threats & Attacks
- Phishing & Social Engineering
- Ransomware
- Malware Analysis
- DDoS Protection
- Zero-Day Vulnerabilities

### 🔒 Application Security
- SQL Injection Prevention
- Cross-Site Scripting (XSS)
- API Security
- Web Application Hardening
- Secure Coding Practices

### 🌐 Infrastructure Security
- Firewall Configuration & Hardening
- VPN Security
- Network Segmentation
- Intrusion Detection/Prevention

### 🔐 Identity & Access
- Password Security & Best Practices
- Multi-Factor Authentication (MFA)
- Encryption & Cryptography
- Access Control

### 📊 Operations & Compliance
- Incident Response Planning
- SIEM Solutions
- Penetration Testing
- Compliance Frameworks (GDPR, PCI-DSS, HIPAA)

---

## 🎨 Processing Modes

### 1. **Focused** (Default)
Direct, concise answers for quick insights.

### 2. **Comprehensive**
Detailed analysis with implementation steps and compliance considerations.

### 3. **Creative**
Innovative approaches and emerging technologies.

### 4. **Predictive**
Threat landscape analysis and future-focused recommendations.

### 5. **Autonomous**
Proactive recommendations with immediate, short-term, and long-term actions.

---

## 🔧 Configuration

Edit `deployment/config.json`:

```json
{
  "server": {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": false
  },
  "ai": {
    "default_mode": "focused",
    "log_level": "INFO"
  }
}
```

---

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_core.py -v

# With coverage
python -m pytest tests/ --cov=core --cov=api
```

---

## 📡 API Reference

### POST /api/query

Process a cybersecurity query.

**Request:**
```json
{
  "query": "How to prevent SQL injection?",
  "mode": "focused"
}
```

**Response:**
```json
{
  "success": true,
  "query": "How to prevent SQL injection?",
  "mode": "focused",
  "response": "SQL Injection (SQLi) is a code injection attack...",
  "metadata": {
    "processing_time": 0.003,
    "timestamp": "2025-12-02T17:30:00",
    "version": "5.0-Production"
  }
}
```

### GET /api/status

Get system status.

**Response:**
```json
{
  "status": "operational",
  "version": "5.0-Production",
  "uptime_seconds": 3600,
  "total_queries": 42,
  "available_modes": ["focused", "comprehensive", "creative", "predictive", "autonomous"]
}
```

### GET /api/capabilities

Get AI capabilities.

**Response:**
```json
{
  "name": "Cyber AI Production",
  "version": "5.0-Production",
  "topics": [...],
  "features": [...]
}
```

---

## 🔐 Security Considerations

This system provides **educational and advisory information only**:

- ✅ Use for legitimate security research and education
- ✅ Implement recommendations in test environments first
- ✅ Adapt guidance to your specific requirements
- ❌ Never use for unauthorized access or malicious activities
- ❌ Not a replacement for professional security audits

---

## 🛠️ Development

### Adding New Topics

Edit `core/knowledge_base.py`:

```python
# Add new topic detection
elif 'new_topic' in query_lower:
    return """Your expert response here..."""
```

### Adding New Modes

Edit `core/ai_engine.py`:

```python
def _process_custom_mode(self, query: str, knowledge_response: Optional[str]) -> str:
    """Custom processing logic"""
    # Your implementation
```

---

## 📊 Performance

- **Response Time:** < 10ms average
- **Memory:** ~50MB base
- **Concurrent Users:** 100+ (with proper deployment)
- **Queries/Second:** 1000+ (rule-based responses)

---

## 🚢 Deployment

### Production Deployment Options

#### 1. Docker (Recommended)

```bash
# Build and run with docker-compose
docker-compose up -d

# Or build manually
docker build -t cyberai:latest .
docker run -d -p 5000:8000 --env-file .env cyberai:latest
```

The `docker-compose.yml` includes:
- CyberAI app with Gunicorn (4 workers)
- Redis for caching/rate limiting
- Prometheus for metrics
- Grafana for dashboards
- Nginx reverse proxy

#### 2. Windows Service (NSSM)

```powershell
# Install as Windows service
.\scripts\nssm_install.ps1

# Or with custom paths
.\scripts\nssm_install.ps1 -NssmPath "C:\tools\nssm.exe"
```

Service management:
```powershell
nssm start CyberAI
nssm stop CyberAI
nssm restart CyberAI
```

#### 3. Nginx Reverse Proxy + TLS

```bash
# Copy config
sudo cp nginx/cyberai.conf /etc/nginx/sites-available/
sudo ln -s /etc/nginx/sites-available/cyberai.conf /etc/nginx/sites-enabled/

# Get SSL certificate
sudo certbot --nginx -d your.domain.example

# Reload nginx
sudo nginx -t && sudo systemctl reload nginx
```

---

## 🔐 Security & Secrets

### Environment Variables

Never commit secrets to git! Use environment variables:

```powershell
# Run the secrets setup script
.\scripts\setup_secrets.ps1

# Or set manually
[Environment]::SetEnvironmentVariable("VIRUSTOTAL_KEY", "your-key", "User")
[Environment]::SetEnvironmentVariable("ABUSEIPDB_KEY", "your-key", "User")
[Environment]::SetEnvironmentVariable("API_SERVER_TOKEN", "your-token", "User")
```

### Token Rotation

```powershell
# Rotate API token
.\scripts\rotate_token.ps1 -NewToken "new-secure-token"

# Or generate random token
.\scripts\rotate_token.ps1 -GenerateRandom
```

---

## 📊 Monitoring

### Prometheus Metrics

Available at `/metrics` endpoint:
- Request latency histograms
- Request count by endpoint
- Error rates
- Custom application metrics

### Health Alerts

```powershell
# Run health check (schedule in Task Scheduler)
.\scripts\health_check_alert.ps1
```

### Grafana Dashboards

Access Grafana at `http://localhost:3000` (when using docker-compose).
Default credentials: admin/admin

---

## 🔄 CI/CD

### GitHub Secrets Required

Before running CI, add these repository secrets:
- `VIRUSTOTAL_KEY`
- `ABUSEIPDB_KEY`
- `SHODAN_KEY`
- `API_SERVER_TOKEN`
- `DOCKERHUB_USERNAME` (optional)
- `DOCKERHUB_TOKEN` (optional)

### Pipeline Features

- ✅ Unit tests with coverage
- ✅ Security scanning (bandit, pip-audit)
- ✅ Docker image builds
- ✅ Code quality checks

---

## 🔒 Security Checklist

See `SECURITY_CHECKLIST.md` for a comprehensive audit guide covering:
- Secrets management
- Access control
- Network security
- Runtime security
- Backup procedures
- Penetration testing

---

## 📝 License

Educational and research purposes. See LICENSE file.

---

## 🤝 Contributing

This is a production-ready, stable system. For enhancements:

1. Test thoroughly
2. Maintain clean architecture
3. Document changes
4. Follow existing code style

---

## 📞 Support

- Documentation: `docs/` folder
- Issues: Check logs in console output
- Architecture: See `ARCHITECTURE.md`

---

## 🎯 Comparison with Previous Versions

### ❌ Old System Problems:
- 6+ competing AI systems
- Duplicate code everywhere
- Confusing file names (ultimate_, super_, mega_)
- No clear entry point
- 50+ unnecessary demo files

### ✅ Production System:
- **Single clear entry point** (`main.py`)
- **Clean architecture** (core/, api/, deployment/)
- **Professional naming** (no marketing buzzwords)
- **Production-ready** (proper logging, error handling)
- **Easy to maintain** (modular, well-documented)
- **Zero complexity** (one way to do things)

---

## 🔮 Future Enhancements (Optional)

For advanced ML capabilities, see `docs/ML_ENHANCEMENT_GUIDE.md`:

- Real ML threat classification
- Anomaly detection models
- NLP query understanding
- Learning from feedback
- Predictive analytics

**Current system is production-ready without ML.**

---

**Built with ❤️ for cybersecurity professionals**

Version 5.0 - Production Release
