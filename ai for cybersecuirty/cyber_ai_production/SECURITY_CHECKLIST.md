# 🛡️ Cyber AI - Security Audit Checklist

## Overview
This checklist provides a comprehensive security audit guide for the Cyber AI production deployment.

---

## 🔐 1. Secrets Management

| Item | Status | Notes |
|------|--------|-------|
| ☐ Move all secrets to KeyVault/Secret Manager or OS keyring | | Use Azure KeyVault, AWS Secrets Manager, or HashiCorp Vault |
| ☐ Rotate API keys every 90 days (or sooner) | | Set calendar reminder |
| ☐ Audit git history for accidental secrets | | Run `truffleHog` or `git-secrets` |
| ☐ Never commit `.env` or `api_keys.json` | | Verify in `.gitignore` |
| ☐ Use environment variables for all credentials | | ✅ Implemented |

### Commands to audit git history:
```bash
# Install truffleHog
pip install truffleHog

# Scan repository
trufflehog git file://. --only-verified

# Alternative: git-secrets
git secrets --scan-history
```

---

## 🔒 2. Access Control

| Item | Status | Notes |
|------|--------|-------|
| ☐ API endpoints require Bearer token | | ✅ Implemented in `/api/query` |
| ☐ Admin endpoints limited to specific IPs or VPN | | Configure in Nginx |
| ☐ Principle of least privilege for service accounts | | Review Windows service account |
| ☐ Rate limiting on all endpoints | | ✅ Configured in Nginx |
| ☐ Failed login attempt logging and alerting | | Monitor logs |

### Verify API authentication:
```powershell
# Should fail without token
Invoke-RestMethod -Uri "http://localhost:5000/api/query" -Method POST -Body '{"query":"test"}'

# Should succeed with token
$headers = @{ "Authorization" = "Bearer $env:API_SERVER_TOKEN" }
Invoke-RestMethod -Uri "http://localhost:5000/api/query" -Method POST -Headers $headers -Body '{"query":"test"}'
```

---

## 🌐 3. Network Security

| Item | Status | Notes |
|------|--------|-------|
| ☐ Do NOT expose Flask directly to internet | | Use Nginx reverse proxy |
| ☐ TLS 1.2+ only, strong cipher suites | | Configured via Let's Encrypt |
| ☐ Firewall rules: allow only necessary ports | | 443 (HTTPS), 22 (SSH from admin IPs) |
| ☐ Use WAF if public-facing | | Consider Cloudflare or AWS WAF |
| ☐ Bind Flask to 127.0.0.1 or Unix socket | | ✅ When behind Nginx |

### Firewall setup (Ubuntu):
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp from YOUR_ADMIN_IP
sudo ufw allow 443/tcp
sudo ufw enable
```

---

## 📦 4. Dependencies

| Item | Status | Notes |
|------|--------|-------|
| ☐ Run `pip-audit` regularly | | Add to CI/CD |
| ☐ Run `safety check` before deployment | | Add to CI/CD |
| ☐ Pin dependency versions in `requirements.txt` | | Prevent supply chain attacks |
| ☐ Review and update dependencies monthly | | Check changelogs |

### Dependency scanning commands:
```bash
pip install pip-audit safety

# Check for vulnerabilities
pip-audit -r requirements.txt
safety check

# Update outdated packages (review first!)
pip list --outdated
```

---

## 🏃 5. Runtime Security

| Item | Status | Notes |
|------|--------|-------|
| ☐ Run app as non-root user | | ✅ Docker uses `cyberai` user |
| ☐ Set resource limits (memory/CPU) | | ✅ Configured in docker-compose.yml |
| ☐ Use read-only filesystem where possible | | Mount volumes read-only |
| ☐ Disable debug mode in production | | `FLASK_DEBUG=0` |
| ☐ Set secure Flask SECRET_KEY | | Random 32+ character string |

### Verify non-root in Docker:
```bash
docker exec -it cyberai whoami
# Should output: cyberai (not root)
```

---

## 📝 6. Logging & Monitoring

| Item | Status | Notes |
|------|--------|-------|
| ☐ Centralized logs (ELK/Graylog/CloudWatch) | | Consider for production |
| ☐ Log rotation configured | | ✅ 10MB/5 files |
| ☐ No sensitive data in logs | | Review log output |
| ☐ Alert on security events | | Failed auth, errors |
| ☐ Health check monitoring | | ✅ Prometheus + Grafana |

### Log locations:
- Application logs: `logs/cyber_ai_api.log`
- Service logs: `logs/service_stdout.log`, `logs/service_stderr.log`
- Nginx logs: `/var/log/nginx/cyberai_*.log`

---

## 💾 7. Backups

| Item | Status | Notes |
|------|--------|-------|
| ☐ Regular automated backups | | ✅ `scripts/backup.ps1` |
| ☐ Backup verification (test restore) | | Monthly drill |
| ☐ Encrypt backups at rest | | Use 7-Zip with AES-256 |
| ☐ Offsite backup storage | | Cloud or different location |
| ☐ Backup retention policy | | 30 days minimum |

### Test backup restore:
```powershell
# Create test backup
.\scripts\backup.ps1

# Test restore to temp location
Expand-Archive -Path "D:\backups\cyber_ai\latest\*.zip" -DestinationPath "D:\temp\restore_test"
```

---

## 🧪 8. Testing

| Item | Status | Notes |
|------|--------|-------|
| ☐ Unit tests with good coverage | | ✅ `tests/test_threat_intel.py` |
| ☐ Integration tests | | Test full API flow |
| ☐ Mock external APIs in tests | | ✅ Using `responses` library |
| ☐ Fuzz testing for RAG endpoints | | Random/malformed input |
| ☐ Load testing | | Use `locust` or `k6` |

### Run tests:
```bash
# Install test dependencies
pip install pytest pytest-cov responses

# Run tests with coverage
pytest tests/ -v --cov=core --cov=api
```

---

## 🔍 9. Penetration Testing

| Item | Status | Notes |
|------|--------|-------|
| ☐ Run OWASP ZAP scan | | Quarterly |
| ☐ Test for SSRF vulnerabilities | | URL/IP inputs |
| ☐ Test for injection attacks | | SQL, Command, Template |
| ☐ Test for open redirects | | URL parameters |
| ☐ Review for IDOR | | Object reference checks |

### OWASP ZAP quick scan:
```bash
# Run ZAP in Docker
docker run -t owasp/zap2docker-stable zap-baseline.py -t https://your.domain.example
```

---

## 🚀 10. CI/CD Security

| Item | Status | Notes |
|------|--------|-------|
| ☐ GitHub Secrets for credentials | | ✅ Configured |
| ☐ Signed artifacts/images | | Docker Content Trust |
| ☐ PR approvals required | | Branch protection |
| ☐ Security scanning in pipeline | | ✅ bandit, pip-audit |
| ☐ No secrets in CI logs | | Use masking |

### Enable Docker Content Trust:
```bash
export DOCKER_CONTENT_TRUST=1
docker push your-image:tag
```

---

## 📋 Audit Schedule

| Frequency | Tasks |
|-----------|-------|
| **Daily** | Review security alerts, check health monitors |
| **Weekly** | Review access logs, check for failed auth attempts |
| **Monthly** | Update dependencies, run vulnerability scans, backup test |
| **Quarterly** | Rotate API keys, penetration testing, full audit |
| **Annually** | Third-party security audit, disaster recovery drill |

---

## 🚨 Incident Response

1. **Detect**: Monitor alerts, logs, user reports
2. **Contain**: Isolate affected systems, revoke compromised credentials
3. **Investigate**: Analyze logs, determine scope
4. **Remediate**: Patch vulnerabilities, rotate all secrets
5. **Recover**: Restore from clean backups if needed
6. **Document**: Post-incident report, update procedures

### Emergency contacts:
- Security team: [your-security-team@company.com]
- On-call: [your-oncall-number]

---

## ✅ Sign-off

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Developer | | | |
| Security | | | |
| Operations | | | |

---

*Last updated: December 2025*
*Review due: March 2026*
