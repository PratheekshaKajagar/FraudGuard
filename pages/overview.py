"""
FraudGuard — Overview page
"""

import streamlit as st


def render():
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-badge">● XGBoost · SMOTE · Streamlit · Claude AI</div>
        <div class="hero-title">Detect fraud<br>before it <span>strikes</span></div>
        <p class="hero-sub">
            FraudGuard uses a trained XGBoost model combined with Claude AI to analyze
            transaction patterns in real time and flag suspicious activity with precision.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Feature cards ─────────────────────────────────────────────────────────
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div style="background:#fff;border:0.5px solid #DFE1E6;border-top:3px solid #0052CC;
                    border-radius:0 0 12px 12px;padding:18px">
            <div style="font-size:13px;font-weight:600;color:#172B4D;margin-bottom:6px">
                Real-time risk scoring
            </div>
            <div style="font-size:12px;color:#7A869A;line-height:1.6">
                Input any transaction to receive an instant fraud probability score
                with key risk factors and an AI-generated explanation.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div style="background:#fff;border:0.5px solid #DFE1E6;border-top:3px solid #FFAB00;
                    border-radius:0 0 12px 12px;padding:18px">
            <div style="font-size:13px;font-weight:600;color:#172B4D;margin-bottom:6px">
                Trend analytics
            </div>
            <div style="font-size:12px;color:#7A869A;line-height:1.6">
                Visualize fraud rates over time, category breakdowns, hourly
                heatmaps, and interactive distribution charts.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div style="background:#fff;border:0.5px solid #DFE1E6;border-top:3px solid #00875A;
                    border-radius:0 0 12px 12px;padding:18px">
            <div style="font-size:13px;font-weight:600;color:#172B4D;margin-bottom:6px">
                Imbalance handling
            </div>
            <div style="font-size:12px;color:#7A869A;line-height:1.6">
                SMOTE oversampling ensures rare fraud cases are properly represented.
                Model trained with cross-validated XGBoost on 50 k transactions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tech stack ────────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Tech stack</div>', unsafe_allow_html=True)

    tech = [
        ("Python",                    "#EEF5FF", "#2D6FE8",  "Core language"),
        ("Scikit-learn",              "#FFF0E0", "#B36200",  "ML pipeline"),
        ("XGBoost",                   "#EDFAF3", "#007A4C",  "Gradient boosting"),
        ("Pandas / NumPy",            "#F5EEFF", "#6B3ACF",  "Data wrangling"),
        ("Streamlit",                 "#FFF0F0", "#CC2936",  "Dashboard UI"),
        ("Imbalanced-learn (SMOTE)",  "#E8F4FE", "#0073B6",  "Class balancing"),
        ("Plotly",                    "#FFF7E0", "#8A6000",  "Interactive charts"),
        ("Anthropic Claude API",      "#E6F0FF", "#0052CC",  "AI explanations"),
    ]

    cols = st.columns(4)
    for i, (name, bg, color, desc) in enumerate(tech):
        with cols[i % 4]:
            st.markdown(f"""
            <div style="background:#fff;border:0.5px solid #DFE1E6;border-radius:10px;
                        padding:12px;display:flex;align-items:center;gap:10px;margin-bottom:8px">
                <span style="background:{bg};color:{color};font-family:'IBM Plex Mono',monospace;
                             font-size:10px;font-weight:600;padding:4px 8px;border-radius:6px;
                             white-space:nowrap">{name}</span>
                <span style="font-size:11px;color:#7A869A">{desc}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Project structure ─────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Project structure</div>', unsafe_allow_html=True)

    st.code("""
fraudguard/
├── app.py                  ← Streamlit entrypoint
├── requirements.txt
├── data/
│   ├── generate_data.py    ← Synthetic dataset generator
│   └── fraud_data.csv      ← Generated training data
├── models/
│   ├── train.py            ← XGBoost + SMOTE training script
│   ├── xgb_fraud.joblib    ← Saved model
│   ├── label_encoder.joblib
│   └── model_meta.joblib   ← Feature importance + metrics
├── pages/
│   ├── overview.py         ← This page
│   ├── dashboard.py        ← Analytics dashboard
│   ├── scorer.py           ← AI-powered risk scorer
│   ├── model_insights.py   ← Model evaluation
│   └── txn_log.py          ← Transaction log + filter
└── utils/
    ├── styles.py            ← CSS + constants
    ├── predictor.py         ← Inference wrapper
    └── data_loader.py       ← Cached data loader
""", language="text")

    # ── Quick start ───────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Quick start</div>', unsafe_allow_html=True)

    st.code("""# 1. Clone & install
git clone https://github.com/your-username/fraud-detection.git
cd fraud-detection
pip install -r requirements.txt

# 2. Generate synthetic dataset
python data/generate_data.py

# 3. Train the XGBoost model
python models/train.py

# 4. Add your Anthropic API key to .env or Streamlit secrets
echo "ANTHROPIC_API_KEY=sk-ant-..." >> .env

# 5. Launch the app
streamlit run app.py
""", language="bash")

    # ── Color palette ─────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Brand palette</div>', unsafe_allow_html=True)

    palette = [
        ("#0052CC", "#fff",     "Royal Blue",  "Primary"),
        ("#F4F5F7", "#172B4D",  "Light Mist",  "Background"),
        ("#172B4D", "#fff",     "Navy Blue",   "Text"),
        ("#FFAB00", "#172B4D",  "Amber Gold",  "Call to action"),
        ("#7A869A", "#fff",     "Steel Grey",  "Neutral"),
    ]

    cols = st.columns(5)
    for i, (bg, fg, name, role) in enumerate(palette):
        with cols[i]:
            st.markdown(f"""
            <div style="background:{bg};border-radius:10px;padding:14px 12px;
                        border:0.5px solid #DFE1E6">
                <div style="font-family:'IBM Plex Mono',monospace;font-size:12px;
                            font-weight:600;color:{fg};margin-bottom:3px">{bg}</div>
                <div style="font-size:11px;color:{fg};opacity:0.7">{name}</div>
                <div style="font-size:10px;color:{fg};opacity:0.5;margin-top:2px">{role}</div>
            </div>
            """, unsafe_allow_html=True)
