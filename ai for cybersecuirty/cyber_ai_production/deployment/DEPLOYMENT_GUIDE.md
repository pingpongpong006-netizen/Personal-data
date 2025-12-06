# Production Deployment Guide

Complete guide for deploying Cybersecurity AI to production with Docker, Gunicorn, Nginx, and monitoring.

---

## 🚀 Deployment Options

### Option 1: Docker Compose (Recommended)

**Best for:** Quick production deployment with Redis, Nginx, Prometheus, Grafana

### Option 2: Systemd Service

**Best for:** Traditional Linux deployments on VMs or bare metal

### Option 3: Kubernetes

**Best for:** Large-scale deployments with auto-scaling

---

## 📦 Option 1: Docker Compose Deployment

### Prerequisites

- Docker 20.10+
- Docker Compose 2.0+
- Domain name (for TLS)
- 2GB RAM minimum, 4GB recommended

### Step 1: Build RAG Index

```bash
cd cyber_ai_production

# Build the RAG index
python build_rag.py

# Verify index created
ls -lh rag/faiss_index/
```

### Step 2: Configure Environment

Create `.env` file:

```bash
cat > .env << 'EOF'
# Flask
FLASK_ENV=production
SECRET_KEY=your-secret-key-here-change-this

# Redis
REDIS_HOST=redis
REDIS_PORT=6379

# API Security
API_KEY_REQUIRED=true
ALLOWED_ORIGINS=https://cyberai.example.com

# RAG
RAG_ENABLED=true
RAG_TOP_K=3

# Monitoring
METRICS_ENABLED=true
EOF
```

### Step 3: Generate TLS Certificates

**Using Let's Encrypt (Production):**

```bash
# Install certbot
sudo apt-get install certbot

# Get certificates
sudo certbot certonly --standalone \
  -d cyberai.example.com \
  --agree-tos \
  --email your@email.com

# Copy to deployment folder
sudo cp /etc/letsencrypt/live/cyberai.example.com/fullchain.pem deployment/ssl/
sudo cp /etc/letsencrypt/live/cyberai.example.com/privkey.pem deployment/ssl/
sudo chown $USER:$USER deployment/ssl/*.pem
```

**Using Self-Signed (Development):**

```bash
mkdir -p deployment/ssl

openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout deployment/ssl/privkey.pem \
  -out deployment/ssl/fullchain.pem \
  -subj "/C=US/ST=State/L=City/O=Org/CN=cyberai.local"
```

### Step 4: Update Nginx Configuration

Edit `deployment/nginx.conf`:

```nginx
# Line 63: Replace with your domain
server_name cyberai.example.com;
```

### Step 5: Build and Start Services

```bash
# Build Docker image
docker-compose build

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f cyberai
```

### Step 6: Verify Deployment

```bash
# Health check
curl https://cyberai.example.com/health

# Test query
curl -X POST https://cyberai.example.com/api/query \
  -H "Content-Type: application/json" \
  -d '{"query":"What is CVE-2021-44228?","mode":"focused"}'

# Check metrics
curl https://cyberai.example.com/metrics
```

### Step 7: Access Monitoring

- **Grafana**: https://cyberai.example.com:3000 (admin/changeme)
- **Prometheus**: https://cyberai.example.com:9090

### Docker Compose Commands

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart cyberai

# View logs
docker-compose logs -f

# Update and restart
docker-compose build cyberai
docker-compose up -d --no-deps cyberai

# Clean up
docker-compose down -v  # WARNING: Deletes volumes
```

---

## 🐧 Option 2: Systemd Service Deployment

### Prerequisites

- Ubuntu 20.04+ / Debian 11+ / RHEL 8+
- Python 3.11
- Nginx
- Redis (optional, for rate limiting)

### Step 1: Create User and Directories

```bash
# Create user
sudo useradd -r -m -d /opt/cyberai -s /bin/bash cyberai

# Create directories
sudo mkdir -p /opt/cyberai/cyber_ai_production
sudo mkdir -p /var/log/cyberai
sudo mkdir -p /run/cyberai

# Set permissions
sudo chown -R cyberai:cyberai /opt/cyberai
sudo chown -R cyberai:cyberai /var/log/cyberai
```

### Step 2: Install Application

```bash
# Copy application files
sudo cp -r . /opt/cyberai/cyber_ai_production/

# Create virtual environment
sudo -u cyberai python3.11 -m venv /opt/cyberai/.venv

# Install dependencies
sudo -u cyberai /opt/cyberai/.venv/bin/pip install -r /opt/cyberai/cyber_ai_production/requirements.txt

# Install Gunicorn
sudo -u cyberai /opt/cyberai/.venv/bin/pip install gunicorn

# Build RAG index
sudo -u cyberai /opt/cyberai/.venv/bin/python /opt/cyberai/cyber_ai_production/build_rag.py
```

### Step 3: Install Systemd Service

```bash
# Copy service file
sudo cp deployment/cyberai.service /etc/systemd/system/

# Reload systemd
sudo systemctl daemon-reload

# Enable and start service
sudo systemctl enable cyberai
sudo systemctl start cyberai

# Check status
sudo systemctl status cyberai

# View logs
sudo journalctl -u cyberai -f
```

### Step 4: Install and Configure Nginx

```bash
# Install Nginx
sudo apt-get install nginx

# Copy configuration
sudo cp deployment/nginx.conf /etc/nginx/nginx.conf

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
```

### Step 5: Install Redis (Optional)

```bash
# Install Redis
sudo apt-get install redis-server

# Configure Redis
sudo sed -i 's/^# maxmemory.*/maxmemory 256mb/' /etc/redis/redis.conf
sudo sed -i 's/^# maxmemory-policy.*/maxmemory-policy allkeys-lru/' /etc/redis/redis.conf

# Restart Redis
sudo systemctl restart redis
sudo systemctl enable redis
```

### Systemd Commands

```bash
# Start service
sudo systemctl start cyberai

# Stop service
sudo systemctl stop cyberai

# Restart service
sudo systemctl restart cyberai

# View status
sudo systemctl status cyberai

# View logs
sudo journalctl -u cyberai -f

# View recent errors
sudo journalctl -u cyberai --since "1 hour ago" -p err
```

---

## ☸️ Option 3: Kubernetes Deployment

See `deployment/kubernetes/` for manifests (not yet created, but can generate).

---

## 🔒 Security Hardening

### 1. Firewall Configuration

```bash
# Allow HTTPS only
sudo ufw allow 443/tcp
sudo ufw allow 22/tcp  # SSH
sudo ufw enable
```

### 2. API Key Authentication

Add to `api/app.py`:

```python
from functools import wraps
from flask import request, jsonify
import os

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or api_key != os.environ.get('API_KEY'):
            return jsonify({'error': 'Invalid API key'}), 401
        return f(*args, **kwargs)
    return decorated_function

# Apply to routes
@app.route('/api/query', methods=['POST'])
@require_api_key
def query():
    # ...
```

Set environment variable:

```bash
export API_KEY="your-secure-api-key-here"
```

### 3. Redis-Backed Rate Limiting

Install Flask-Limiter:

```bash
pip install flask-limiter[redis]
```

Update `api/app.py`:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    storage_uri="redis://localhost:6379"
)

@app.route('/api/query', methods=['POST'])
@limiter.limit("30 per minute")
def query():
    # ...
```

### 4. Secrets Management

Use environment variables or secrets manager:

```bash
# Export secrets
export SECRET_KEY=$(openssl rand -hex 32)
export API_KEY=$(openssl rand -hex 32)
export REDIS_PASSWORD=$(openssl rand -hex 16)
```

---

## 📊 Monitoring Setup

### Grafana Dashboard

1. Access Grafana: https://cyberai.example.com:3000
2. Login (admin/changeme - **CHANGE THIS**)
3. Add Prometheus data source:
   - URL: http://prometheus:9090
4. Import dashboard from `deployment/grafana-dashboards/cyberai-dashboard.json`

### Key Metrics to Monitor

- **Latency**: P50, P95, P99 response times
- **QPS**: Queries per second
- **Error Rate**: % of failed queries
- **RAG Performance**: Retrieval time, document hit rate
- **Resource Usage**: CPU, memory, disk

### Alerts

Add to Prometheus `rules/alerts.yml`:

```yaml
groups:
  - name: cyberai_alerts
    interval: 30s
    rules:
      - alert: HighLatency
        expr: histogram_quantile(0.95, rate(rag_query_duration_seconds_bucket[5m])) > 1.0
        for: 5m
        annotations:
          summary: "P95 latency > 1s"
          
      - alert: HighErrorRate
        expr: rate(rag_errors_total[5m]) / rate(rag_queries_total[5m]) > 0.05
        for: 5m
        annotations:
          summary: "Error rate > 5%"
```

---

## 🔄 Maintenance

### Updating the Application

**Docker:**

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose build cyberai
docker-compose up -d --no-deps cyberai
```

**Systemd:**

```bash
# Pull latest code
cd /opt/cyberai/cyber_ai_production
sudo -u cyberai git pull

# Restart service
sudo systemctl restart cyberai
```

### Rebuilding RAG Index

```bash
# Docker
docker-compose exec cyberai python build_rag.py --rebuild

# Systemd
sudo -u cyberai /opt/cyberai/.venv/bin/python /opt/cyberai/cyber_ai_production/build_rag.py --rebuild
```

### Adding New Knowledge

```bash
# Add PDFs to rag/data/
cp new_report.pdf /opt/cyberai/cyber_ai_production/rag/data/threat_reports/

# Rebuild index
sudo -u cyberai /opt/cyberai/.venv/bin/python /opt/cyberai/cyber_ai_production/build_rag.py --add-only
```

### Log Rotation

Create `/etc/logrotate.d/cyberai`:

```
/var/log/cyberai/*.log {
    daily
    rotate 30
    compress
    delaycompress
    notifempty
    create 0640 cyberai cyberai
    sharedscripts
    postrotate
        systemctl reload cyberai
    endscript
}
```

### Backups

```bash
# Backup RAG index
tar -czf rag-index-backup-$(date +%Y%m%d).tar.gz rag/faiss_index/

# Backup to S3
aws s3 cp rag-index-backup-$(date +%Y%m%d).tar.gz s3://your-bucket/backups/
```

---

## 🧪 Testing Production Deployment

### Smoke Tests

```bash
# Health check
curl -f https://cyberai.example.com/health || echo "FAIL"

# RAG query
curl -X POST https://cyberai.example.com/api/query \
  -H "Content-Type: application/json" \
  -d '{"query":"What is Log4Shell?"}' | jq .

# Metrics endpoint
curl https://cyberai.example.com/metrics | grep rag_
```

### Load Testing

```bash
# Install hey
go install github.com/rakyll/hey@latest

# Run load test
hey -n 1000 -c 10 -m POST \
  -H "Content-Type: application/json" \
  -d '{"query":"Test query"}' \
  https://cyberai.example.com/api/query
```

---

## 📋 Production Checklist

- [ ] RAG index built and tested
- [ ] TLS certificates installed (Let's Encrypt or valid cert)
- [ ] Nginx reverse proxy configured
- [ ] Gunicorn running with 4+ workers
- [ ] Redis installed for rate limiting
- [ ] Firewall configured (443, 22 only)
- [ ] API key authentication enabled
- [ ] Monitoring (Prometheus + Grafana) configured
- [ ] Alerts set up (high latency, error rate)
- [ ] Log rotation configured
- [ ] Backups scheduled (daily RAG index)
- [ ] Health checks passing
- [ ] Load testing completed
- [ ] Documentation updated
- [ ] Secrets rotated (API keys, admin passwords)

---

## 🆘 Troubleshooting

### Service Won't Start

```bash
# Check logs
sudo journalctl -u cyberai -n 50

# Check for port conflicts
sudo netstat -tlnp | grep 8000

# Verify Python path
sudo -u cyberai /opt/cyberai/.venv/bin/python --version
```

### High Latency

```bash
# Check resource usage
docker stats  # Docker
htop          # Systemd

# Check RAG metrics
curl http://localhost:8000/metrics | grep rag_latency

# Increase Gunicorn workers
# Edit docker-compose.yml or cyberai.service
```

### Redis Connection Errors

```bash
# Check Redis status
systemctl status redis  # Systemd
docker-compose logs redis  # Docker

# Test connection
redis-cli ping
```

---

For more help, see:
- RAG_PRODUCTION_HARDENING.md
- RAG_COMPLETE_SUMMARY.md
- PRODUCTION_DEPLOYMENT_CHECKLIST.md
