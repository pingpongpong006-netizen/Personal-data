# 💼 Commercial SaaS Features Guide

Transform your Cybersecurity AI into a commercial Software-as-a-Service platform.

---

## 📋 Table of Contents

1. [Multi-Tenancy Architecture](#multi-tenancy)
2. [API Key Management](#api-keys)
3. [User Management](#user-management)
4. [Usage-Based Billing](#billing)
5. [Premium Features](#premium-features)
6. [Analytics Dashboard](#analytics)
7. [Implementation Guide](#implementation)

---

## 🏢 Multi-Tenancy Architecture <a name="multi-tenancy"></a>

### Database Schema

```python
# models/tenant.py
from datetime import datetime
from typing import Optional
import uuid

class Tenant:
    """Multi-tenant organization"""
    
    def __init__(self):
        self.tenant_id: str = str(uuid.uuid4())
        self.name: str = ""
        self.plan: str = "free"  # free, pro, enterprise
        self.created_at: datetime = datetime.now()
        self.active: bool = True
        self.monthly_quota: int = 1000  # queries per month
        self.used_quota: int = 0
        
class User:
    """User within a tenant"""
    
    def __init__(self):
        self.user_id: str = str(uuid.uuid4())
        self.tenant_id: str = ""
        self.email: str = ""
        self.role: str = "user"  # user, admin, owner
        self.api_keys: list = []
        self.created_at: datetime = datetime.now()
        self.last_login: Optional[datetime] = None
```

### Tenant Isolation

```python
# core/tenant_manager.py

class TenantManager:
    """Manage multi-tenant isolation"""
    
    def __init__(self, db_connection):
        self.db = db_connection
    
    def get_tenant(self, tenant_id: str):
        """Get tenant by ID"""
        return self.db.query(Tenant).filter(Tenant.tenant_id == tenant_id).first()
    
    def check_quota(self, tenant_id: str) -> bool:
        """Check if tenant has remaining quota"""
        tenant = self.get_tenant(tenant_id)
        if not tenant:
            return False
        
        if tenant.plan == "enterprise":
            return True  # Unlimited
        
        return tenant.used_quota < tenant.monthly_quota
    
    def increment_usage(self, tenant_id: str):
        """Increment tenant query usage"""
        tenant = self.get_tenant(tenant_id)
        if tenant:
            tenant.used_quota += 1
            self.db.commit()
```

---

## 🔑 API Key Management <a name="api-keys"></a>

### API Key Generation

```python
# models/api_key.py

import secrets
import hashlib
from datetime import datetime, timedelta

class APIKey:
    """Secure API key with rate limiting"""
    
    @staticmethod
    def generate_key():
        """Generate secure API key"""
        return f"cyber_{''.join(secrets.token_urlsafe(32))}"
    
    @staticmethod
    def hash_key(key: str) -> str:
        """Hash API key for storage"""
        return hashlib.sha256(key.encode()).hexdigest()
    
    def __init__(self, user_id: str, tenant_id: str):
        self.key_id: str = str(uuid.uuid4())
        self.key_hash: str = ""  # Store hashed, not plain
        self.user_id: str = user_id
        self.tenant_id: str = tenant_id
        self.name: str = "Default Key"
        self.created_at: datetime = datetime.now()
        self.expires_at: Optional[datetime] = None
        self.last_used: Optional[datetime] = None
        self.rate_limit: int = 100  # requests per hour
        self.active: bool = True


# api/auth.py

from functools import wraps
from flask import request, jsonify

def require_api_key(f):
    """Decorator to require API key"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        
        if not api_key:
            return jsonify({
                "error": "Missing API key",
                "message": "Include X-API-Key header"
            }), 401
        
        # Validate API key
        key_hash = APIKey.hash_key(api_key)
        key_record = db.query(APIKey).filter(
            APIKey.key_hash == key_hash,
            APIKey.active == True
        ).first()
        
        if not key_record:
            return jsonify({
                "error": "Invalid API key"
            }), 401
        
        # Check expiration
        if key_record.expires_at and key_record.expires_at < datetime.now():
            return jsonify({
                "error": "API key expired"
            }), 401
        
        # Check tenant quota
        if not tenant_manager.check_quota(key_record.tenant_id):
            return jsonify({
                "error": "Quota exceeded",
                "message": "Upgrade plan or wait for quota reset"
            }), 429
        
        # Rate limiting
        if not rate_limiter.check_api_key(key_record.key_id, key_record.rate_limit):
            return jsonify({
                "error": "Rate limit exceeded"
            }), 429
        
        # Update last used
        key_record.last_used = datetime.now()
        db.commit()
        
        # Pass tenant/user context to route
        request.tenant_id = key_record.tenant_id
        request.user_id = key_record.user_id
        
        return f(*args, **kwargs)
    
    return decorated_function


# Updated API route
@app.route('/api/query', methods=['POST'])
@require_api_key
def api_query():
    \"\"\"Protected API endpoint\"\"\"
    data = request.get_json()
    query = data.get('query')
    
    # Process with tenant context
    tenant_id = request.tenant_id
    
    # Increment usage
    tenant_manager.increment_usage(tenant_id)
    
    # Process query
    result = ai.process_query(query)
    
    return jsonify(result)
```

---

## 👥 User Management <a name="user-management"></a>

### Registration & Authentication

```python
# api/auth_routes.py

from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from datetime import datetime, timedelta

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    \"\"\"Register new user and tenant\"\"\"
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    company_name = data.get('company')
    
    # Validation
    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400
    
    # Check if user exists
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return jsonify({"error": "User already exists"}), 409
    
    # Create tenant
    tenant = Tenant()
    tenant.name = company_name or email.split('@')[0]
    tenant.plan = "free"
    tenant.monthly_quota = 1000
    db.add(tenant)
    
    # Create user
    user = User()
    user.tenant_id = tenant.tenant_id
    user.email = email
    user.password_hash = generate_password_hash(password)
    user.role = "owner"
    db.add(user)
    
    # Create default API key
    api_key_plain = APIKey.generate_key()
    api_key = APIKey(user.user_id, tenant.tenant_id)
    api_key.key_hash = APIKey.hash_key(api_key_plain)
    api_key.name = "Default API Key"
    db.add(api_key)
    
    db.commit()
    
    return jsonify({
        "message": "Registration successful",
        "tenant_id": tenant.tenant_id,
        "user_id": user.user_id,
        "api_key": api_key_plain,  # Show once!
        "plan": "free",
        "monthly_quota": 1000
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    \"\"\"User login\"\"\"
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    
    user = db.query(User).filter(User.email == email).first()
    
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid credentials"}), 401
    
    # Generate JWT token
    token = jwt.encode({
        'user_id': user.user_id,
        'tenant_id': user.tenant_id,
        'exp': datetime.utcnow() + timedelta(days=7)
    }, app.config['SECRET_KEY'], algorithm='HS256')
    
    user.last_login = datetime.now()
    db.commit()
    
    return jsonify({
        "token": token,
        "user_id": user.user_id,
        "email": user.email,
        "role": user.role
    })
```

---

## 💳 Usage-Based Billing <a name="billing"></a>

### Pricing Plans

```python
# models/pricing.py

PRICING_PLANS = {
    "free": {
        "name": "Free",
        "price": 0,
        "monthly_queries": 1000,
        "rate_limit": 10,  # per minute
        "features": ["Basic cybersecurity knowledge", "Community support"]
    },
    "pro": {
        "name": "Professional",
        "price": 49,  # USD/month
        "monthly_queries": 10000,
        "rate_limit": 100,
        "features": [
            "Advanced RAG knowledge",
            "Priority support",
            "Custom knowledge upload",
            "Analytics dashboard"
        ]
    },
    "enterprise": {
        "name": "Enterprise",
        "price": 499,  # USD/month
        "monthly_queries": -1,  # Unlimited
        "rate_limit": 1000,
        "features": [
            "Unlimited queries",
            "Dedicated support",
            "Custom AI training",
            "On-premise deployment",
            "SLA guarantee",
            "Advanced analytics"
        ]
    }
}


# services/billing.py

import stripe

class BillingService:
    \"\"\"Handle subscription billing\"\"\"
    
    def __init__(self, stripe_api_key):
        stripe.api_key = stripe_api_key
    
    def create_subscription(self, tenant_id: str, plan: str, payment_method: str):
        \"\"\"Create Stripe subscription\"\"\"
        tenant = db.query(Tenant).filter(Tenant.tenant_id == tenant_id).first()
        
        if plan not in PRICING_PLANS:
            raise ValueError("Invalid plan")
        
        # Create Stripe customer if doesn't exist
        if not tenant.stripe_customer_id:
            customer = stripe.Customer.create(
                email=tenant.owner_email,
                payment_method=payment_method,
                invoice_settings={'default_payment_method': payment_method}
            )
            tenant.stripe_customer_id = customer.id
        
        # Create subscription
        subscription = stripe.Subscription.create(
            customer=tenant.stripe_customer_id,
            items=[{'price': PRICING_PLANS[plan]['stripe_price_id']}],
            expand=['latest_invoice.payment_intent']
        )
        
        # Update tenant plan
        tenant.plan = plan
        tenant.monthly_quota = PRICING_PLANS[plan]['monthly_queries']
        tenant.subscription_id = subscription.id
        db.commit()
        
        return subscription
    
    def cancel_subscription(self, tenant_id: str):
        \"\"\"Cancel subscription (downgrade to free)\"\"\"
        tenant = db.query(Tenant).filter(Tenant.tenant_id == tenant_id).first()
        
        if tenant.subscription_id:
            stripe.Subscription.delete(tenant.subscription_id)
            tenant.plan = "free"
            tenant.monthly_quota = 1000
            tenant.subscription_id = None
            db.commit()


# api/billing_routes.py

@app.route('/api/upgrade', methods=['POST'])
@require_authentication
def upgrade_plan():
    \"\"\"Upgrade subscription plan\"\"\"
    data = request.get_json()
    
    plan = data.get('plan')
    payment_method = data.get('payment_method')
    
    try:
        subscription = billing_service.create_subscription(
            request.tenant_id,
            plan,
            payment_method
        )
        
        return jsonify({
            "message": f"Successfully upgraded to {plan}",
            "subscription_id": subscription.id,
            "status": subscription.status
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 400
```

---

## ⭐ Premium Features <a name="premium-features"></a>

### Feature Gating

```python
# core/feature_flags.py

def has_feature(tenant_id: str, feature: str) -> bool:
    \"\"\"Check if tenant has access to feature\"\"\"
    tenant = db.query(Tenant).filter(Tenant.tenant_id == tenant_id).first()
    
    if not tenant:
        return False
    
    plan_features = PRICING_PLANS[tenant.plan]['features']
    return feature in plan_features


# Premium features

@app.route('/api/query/advanced', methods=['POST'])
@require_api_key
def advanced_query():
    \"\"\"Advanced RAG query (Pro+ only)\"\"\"
    if not has_feature(request.tenant_id, "Advanced RAG knowledge"):
        return jsonify({
            "error": "Premium feature",
            "message": "Upgrade to Pro plan to access advanced RAG"
        }), 403
    
    # Process with GPT-4 or advanced LLM
    data = request.get_json()
    query = data.get('query')
    
    # Use premium LLM integration
    result = ai.process_query_with_llm(query, model="gpt-4")
    
    return jsonify(result)


@app.route('/api/knowledge/upload', methods=['POST'])
@require_api_key
def upload_knowledge():
    \"\"\"Upload custom knowledge (Pro+ only)\"\"\"
    if not has_feature(request.tenant_id, "Custom knowledge upload"):
        return jsonify({
            "error": "Premium feature",
            "message": "Upgrade to Pro to upload custom documents"
        }), 403
    
    file = request.files['file']
    
    # Save to tenant-specific RAG storage
    tenant_rag_path = f"rag/data/tenants/{request.tenant_id}/"
    file.save(os.path.join(tenant_rag_path, file.filename))
    
    # Rebuild RAG index for this tenant
    build_tenant_rag_index(request.tenant_id)
    
    return jsonify({
        "message": "Document uploaded successfully",
        "filename": file.filename
    })
```

---

## 📊 Analytics Dashboard <a name="analytics"></a>

### Usage Analytics

```python
# api/analytics_routes.py

@app.route('/api/analytics/usage', methods=['GET'])
@require_authentication
def get_usage_analytics():
    \"\"\"Get tenant usage analytics\"\"\"
    tenant_id = request.tenant_id
    
    # Query usage from last 30 days
    usage = db.query(QueryLog).filter(
        QueryLog.tenant_id == tenant_id,
        QueryLog.timestamp >= datetime.now() - timedelta(days=30)
    ).all()
    
    # Aggregate metrics
    total_queries = len(usage)
    avg_latency = sum(q.latency_ms for q in usage) / total_queries if usage else 0
    
    queries_by_day = {}
    for query in usage:
        day = query.timestamp.date()
        queries_by_day[day] = queries_by_day.get(day, 0) + 1
    
    return jsonify({
        "total_queries": total_queries,
        "avg_latency_ms": avg_latency,
        "queries_by_day": queries_by_day,
        "quota_used": tenant.used_quota,
        "quota_limit": tenant.monthly_quota,
        "quota_percentage": (tenant.used_quota / tenant.monthly_quota * 100) if tenant.monthly_quota > 0 else 0
    })
```

---

## 🔧 Implementation Guide <a name="implementation"></a>

### Step 1: Database Setup

```bash
# Install dependencies
pip install sqlalchemy psycopg2-binary stripe pyjwt

# Create database
createdb cyberai_saas

# Run migrations
python manage.py db upgrade
```

### Step 2: Add SaaS Module

```
cyber_ai_production/
├── saas/                    # NEW
│   ├── models/
│   │   ├── tenant.py
│   │   ├── user.py
│   │   └── api_key.py
│   ├── services/
│   │   ├── tenant_manager.py
│   │   ├── billing_service.py
│   │   └── analytics_service.py
│   └── routes/
│       ├── auth.py
│       ├── billing.py
│       └── analytics.py
```

### Step 3: Update docker-compose.yml

```yaml
services:
  app:
    # ... existing config ...
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/cyberai_saas
      - STRIPE_API_KEY=${STRIPE_API_KEY}
      - JWT_SECRET=${JWT_SECRET}
    depends_on:
      - db
  
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: cyberai_saas
      POSTGRES_USER: cyberai
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

### Step 4: Environment Variables

```bash
# .env
DATABASE_URL=postgresql://cyberai:password@localhost:5432/cyberai_saas
STRIPE_API_KEY=sk_test_...
JWT_SECRET=your-secret-key-change-in-production
ADMIN_EMAIL=admin@yourcompany.com
```

### Step 5: Create Admin Dashboard

```html
<!-- api/templates/dashboard.html -->
<!DOCTYPE html>
<html>
<head>
    <title>CyberAI Dashboard</title>
    <style>
        .metric { display: inline-block; margin: 20px; }
        .chart { width: 800px; height: 400px; }
    </style>
</head>
<body>
    <h1>CyberAI Analytics Dashboard</h1>
    
    <div class="metrics">
        <div class="metric">
            <h3>Queries This Month</h3>
            <p class="value">{{ usage_data.total_queries }}</p>
        </div>
        
        <div class="metric">
            <h3>Quota Remaining</h3>
            <p class="value">{{ usage_data.quota_remaining }}</p>
        </div>
        
        <div class="metric">
            <h3>Avg Latency</h3>
            <p class="value">{{ usage_data.avg_latency_ms }}ms</p>
        </div>
    </div>
    
    <canvas id="usageChart" class="chart"></canvas>
    
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script>
        // Render usage chart
        const ctx = document.getElementById('usageChart');
        new Chart(ctx, {
            type: 'line',
            data: {{ chart_data | tojson }}
        });
    </script>
</body>
</html>
```

---

## 🚀 Quick Start (SaaS Version)

```bash
# 1. Clone and setup
cd cyber_ai_production

# 2. Install additional dependencies
pip install sqlalchemy psycopg2-binary stripe pyjwt

# 3. Setup database
createdb cyberai_saas
python manage.py db upgrade

# 4. Configure environment
cp .env.example .env
# Edit .env with your Stripe API key, etc.

# 5. Start with Docker
docker-compose -f docker-compose.saas.yml up -d

# 6. Access dashboard
open http://localhost:8000/dashboard
```

---

## 📈 Monetization Strategy

### Revenue Projections

**Free Tier:**
- 1,000 queries/month
- Community support
- **Cost:** $0
- **Target:** Developers, students
- **Conversion:** 5-10% to paid

**Pro Tier ($49/month):**
- 10,000 queries/month
- Advanced RAG
- Priority support
- **Target:** Small businesses, security teams
- **Value:** $0.0049 per query

**Enterprise Tier ($499/month):**
- Unlimited queries
- Custom AI training
- SLA guarantee
- **Target:** Large enterprises, MSPs
- **Value:** Custom contracts, upsell services

### Break-even Analysis

**Costs per customer:**
- Infrastructure: $10/month (AWS/GCP)
- Support: $5/month
- Margin: $34 (Pro), $484 (Enterprise)

**Break-even:** ~30 Pro customers or 3 Enterprise

---

## 🎯 Go-to-Market Checklist

- [ ] Set up Stripe account
- [ ] Design pricing page
- [ ] Create landing page
- [ ] Set up customer support (Intercom/Zendesk)
- [ ] Add analytics (Google Analytics, Mixpanel)
- [ ] Create documentation site
- [ ] Launch beta program
- [ ] Prepare marketing materials
- [ ] Set up email campaigns (Mailchimp/SendGrid)
- [ ] Create demo videos

---

**Ready to build a commercial SaaS platform? Let's implement these features! 💰**
