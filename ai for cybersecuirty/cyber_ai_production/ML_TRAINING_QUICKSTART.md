# 🎓 ML Training Quick Reference

**Quick guide to training ML models for your Cyber AI**

---

## 🎯 Three Upgrade Paths

### 1️⃣ **ML Classification** (Easiest) ⭐ RECOMMENDED TO START
**Time:** 1-2 days  
**Difficulty:** ⭐⭐☆☆☆  
**Value:** High

**What:** Train models to detect/classify cyber threats

**Datasets:**
- CIC-IDS 2017/2018 → Intrusion detection
- Phishing Websites (Kaggle) → URL classification
- CIC Malware → Malware detection
- NSL-KDD → Network anomalies

**Quick Start:**
```python
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

# Load dataset
df = pd.read_csv("cicids_2017.csv")
X = df.drop("label", axis=1)
y = df["label"]

# Train
model = RandomForestClassifier(n_estimators=400, random_state=42)
model.fit(X_train, y_train)

# Save
import joblib
joblib.dump(model, "intrusion_detector.pkl")
```

**Integrate:**
```python
# In your ai_engine.py
model = joblib.load("models/intrusion_detector.pkl")
prediction = model.predict(features)
```

---

### 2️⃣ **NLP Fine-Tuning** (Medium) ⭐⭐ BEST FOR TEXT
**Time:** 3-5 days  
**Difficulty:** ⭐⭐⭐☆☆  
**Value:** Very High

**What:** Fine-tune transformer models for cyber text (phishing, logs, threats)

**Models to Fine-Tune:**
- DistilBERT (fastest, good quality)
- RoBERTa (better quality, slower)
- DeBERTa (best quality, slowest)

**Datasets:**
- Phishing Emails Dataset → Email classification
- CERT Insider Threat → Behavioral text
- CVE Descriptions → Vulnerability NLP
- MITRE ATT&CK → Attack technique text

**Quick Start:**
```python
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    Trainer, 
    TrainingArguments
)

# Load model
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name, 
    num_labels=3  # phishing, malware, benign
)

# Prepare data
def tokenize(batch):
    return tokenizer(batch["text"], truncation=True, padding=True)

# Train
training_args = TrainingArguments(
    output_dir="./cyber_model",
    num_train_epochs=3,
    per_device_train_batch_size=16,
    learning_rate=2e-5
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset
)

trainer.train()
model.save_pretrained("./cyber_threat_classifier")
```

**Integrate:**
```python
from transformers import pipeline

classifier = pipeline(
    "text-classification", 
    model="./cyber_threat_classifier"
)

result = classifier("Suspicious login from unknown IP")
# → {'label': 'intrusion', 'score': 0.98}
```

---

### 3️⃣ **RAG System** (Advanced) ⭐⭐⭐ ENTERPRISE-GRADE
**Time:** 1-2 weeks  
**Difficulty:** ⭐⭐⭐⭐☆  
**Value:** Extremely High

**What:** Retrieval-Augmented Generation - combines knowledge retrieval + LLM

**Why RAG?**
- ✅ Always current (update knowledge without retraining)
- ✅ Cites sources (shows where answer came from)
- ✅ No hallucinations (grounded in documents)
- ✅ Scales infinitely (add more documents)

**Knowledge Sources:**
- MITRE ATT&CK techniques
- CVE database (NIST NVD)
- CIS Benchmarks
- OWASP guides
- Threat intelligence reports
- Security logs
- Vendor advisories

**Quick Start:**
```python
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.llms import HuggingFacePipeline

# 1. Create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Load documents
from langchain.document_loaders import DirectoryLoader
loader = DirectoryLoader("./cyber_docs", glob="**/*.txt")
documents = loader.load()

# 3. Create vector store
vectorstore = FAISS.from_documents(documents, embeddings)
vectorstore.save_local("cyber_knowledge")

# 4. Query with RAG
vectorstore = FAISS.load_local("cyber_knowledge", embeddings)
qa_chain = RetrievalQA.from_chain_type(
    llm=your_llm,
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3})
)

answer = qa_chain("What are the latest ransomware TTPs?")
```

**Integrate:**
```python
# In ai_engine.py
class CyberAI:
    def __init__(self):
        self.rules = KnowledgeBase()  # Fast rules
        self.rag = RAGEngine()        # Deep knowledge
    
    def process_query(self, query):
        # Try rules first (fast)
        if self.rules.has_match(query):
            return self.rules.respond(query)
        
        # Use RAG for complex queries
        return self.rag.query(query)
```

---

## 📊 Comparison Matrix

| Feature | ML Classification | NLP Fine-Tuning | RAG System |
|---------|------------------|-----------------|------------|
| **Setup Time** | 1-2 days | 3-5 days | 1-2 weeks |
| **Cost** | Free (CPU) | Free-$$$ (GPU) | Free-$$ (GPU optional) |
| **Accuracy** | 85-95% | 90-98% | 95-99%+ |
| **Update Speed** | Retrain needed | Retrain needed | Instant (add docs) |
| **Explainability** | High | Medium | Very High |
| **Use Case** | Binary/multi-class | Text understanding | Knowledge Q&A |

---

## 🎯 Recommended Path for YOU

Based on your production system:

```
Week 1: ML Classification
├── Train intrusion detector (CIC-IDS)
├── Train phishing classifier (Kaggle)
└── Integrate into ai_engine.py

Week 2-3: NLP Model
├── Fine-tune DistilBERT on cyber text
├── Add query intent classification
└── Improve response routing

Week 4-6: RAG (Optional but Powerful)
├── Build MITRE ATT&CK vector store
├── Add CVE database
├── Integrate with LangChain
└── Deploy hybrid system
```

**Result:** Enterprise-grade cyber AI with rule-based speed + ML intelligence

---

## 🛠️ Tool Requirements

### For ML Classification
```bash
pip install scikit-learn pandas numpy joblib
```

### For NLP Fine-Tuning
```bash
pip install transformers torch datasets accelerate
```

### For RAG
```bash
pip install langchain faiss-cpu sentence-transformers
# Or for GPU: faiss-gpu
```

### Optional but Useful
```bash
pip install wandb          # Experiment tracking
pip install optuna         # Hyperparameter tuning  
pip install mlflow         # Model management
```

---

## 📚 Free GPU Resources

If you don't have a GPU:

1. **Google Colab** (Free)
   - 15GB RAM, Tesla T4 GPU
   - 12 hours per session
   - Perfect for training

2. **Kaggle Notebooks** (Free)
   - 16GB RAM, Tesla P100 GPU
   - 30 hours/week free
   - Built-in datasets

3. **Paperspace Gradient** (Free tier)
   - 8GB RAM, GPU access
   - Good for quick experiments

4. **Hugging Face Spaces** (Free)
   - Host trained models
   - Inference API

---

## ⚠️ Important Notes

### Dataset Safety
- ⚠️ Malware datasets are DANGEROUS
- Use isolated VMs only
- Never run malware on production systems
- Follow responsible disclosure

### Model Evaluation
Always test on held-out data:
```python
from sklearn.metrics import classification_report, confusion_matrix

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
```

### Version Control
```bash
# Track model versions
git lfs track "*.pkl"
git lfs track "*.pt"

# Or use MLflow/Weights & Biases
```

---

## 🎓 Learning Resources

### Beginner
- Andrew Ng's ML Course (Coursera)
- FastAI Practical Deep Learning
- Kaggle Learn (free micro-courses)

### Intermediate
- Hugging Face NLP Course (free)
- DeepLearning.AI Specializations
- Stanford CS224N (NLP)

### Advanced
- Papers with Code (latest research)
- Arxiv ML papers
- Real-world Kaggle competitions

---

## 🚀 Next Steps

1. **Read** `docs/ML_ENHANCEMENT_GUIDE.md` (full details)
2. **Pick** one path to start (recommend: ML Classification)
3. **Download** a dataset (CIC-IDS or Phishing)
4. **Train** your first model (1 day)
5. **Integrate** into production system
6. **Expand** to other models as needed

---

## 💡 Pro Tips

✅ **Start small** - One model at a time  
✅ **Validate first** - Test on real data before deploying  
✅ **Monitor performance** - Track accuracy over time  
✅ **Keep rules** - Hybrid systems work best  
✅ **Document** - Save training configs and results  
✅ **Version models** - Track what's in production  

---

**You already have a solid foundation. ML is an enhancement, not a requirement.** 🎯

**Questions? Check `ML_ENHANCEMENT_GUIDE.md` for implementation details!**
