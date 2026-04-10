# 🛡️ FraudGuard

A full-stack machine learning application that detects fraudulent transactions using XGBoost, SMOTE, and AI-powered explanations via Claude.

---

## 📖 Overview

FraudGuard provides:
- **Risk Scorer** — input any transaction and get an instant fraud probability score with Claude AI explanation
- **Dashboard** — interactive charts: fraud trends, category breakdown, hourly heatmap, amount distribution
- **Model Insights** — feature importance, ROC-AUC, F1, precision, recall, pipeline diagram
- **Transaction Log** — searchable, filterable table with CSV export

---

## 🛠️ Tech Stack

| Layer      | Library                        |
|------------|-------------------------------|
| Language   | Python 3.10+                  |
| ML Model   | XGBoost                       |
| Pipeline   | Scikit-learn                  |
| Balancing  | Imbalanced-learn (SMOTE)      |
| Data       | Pandas, NumPy                 |
| Charts     | Plotly                        |
| UI         | Streamlit                     |
| AI         | Anthropic Claude API          |

---

## 🚀 Quick Start

### 1. Clone and install

```bash
git clone https://github.com/your-username/fraud-detection.git
cd fraud-detection
pip install -r requirements.txt
```

### 2. Generate synthetic dataset

```bash
python data/generate_data.py
# → saves data/fraud_data.csv  (50,000 rows, ~1.4% fraud rate)
```

### 3. Train the model

```bash
python models/train.py
# → saves models/xgb_fraud.joblib
# → saves models/label_encoder.joblib
# → saves models/model_meta.joblib
```

### 4. Add your Anthropic API key

```toml
# .streamlit/secrets.toml
ANTHROPIC_API_KEY = "sk-ant-..."
```

Or via environment variable:
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### 5. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501

---

## 📂 Folder Structure

```
fraudguard/
├── app.py                     ← Streamlit entrypoint + sidebar nav
├── requirements.txt
├── .streamlit/
│   ├── config.toml            ← Theme (Royal Blue palette)
│   └── secrets.toml           ← API keys (gitignored)
├── data/
│   ├── generate_data.py       ← Synthetic data generator
│   └── fraud_data.csv         ← Generated (gitignored)
├── models/
│   ├── train.py               ← XGBoost + SMOTE training
│   ├── xgb_fraud.joblib       ← Trained model (gitignored)
│   ├── label_encoder.joblib
│   └── model_meta.joblib      ← Metrics + feature importance
├── pages/
│   ├── overview.py            ← Landing / project overview
│   ├── dashboard.py           ← Analytics dashboard
│   ├── scorer.py              ← AI-powered risk scorer
│   ├── model_insights.py      ← Evaluation + pipeline
│   └── txn_log.py             ← Transaction table + filters
└── utils/
    ├── styles.py              ← CSS + brand palette constants
    ├── predictor.py           ← Inference wrapper
    └── data_loader.py         ← Cached data loader
```

---

## 🎨 Color Palette

| Role         | Color   | Hex       |
|--------------|---------|-----------|
| Primary      | Royal Blue | `#0052CC` |
| Background   | Light Mist | `#F4F5F7` |
| Text         | Navy Blue  | `#172B4D` |
| Call to action | Amber Gold | `#FFAB00` |
| Neutral      | Steel Grey | `#7A869A` |

---

## 📊 Model Performance (typical)

| Metric     | Score  |
|------------|--------|
| ROC-AUC    | ~0.98  |
| F1 Score   | ~0.93  |
| Precision  | ~0.91  |
| Recall     | ~0.95  |

*Results vary with random seed and synthetic data generation.*

---

## ⚙️ Environment Variables

| Variable            | Description                         |
|---------------------|-------------------------------------|
| `ANTHROPIC_API_KEY` | Claude API key for AI explanations  |

---

## 📝 License

MIT
