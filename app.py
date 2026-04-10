"""
FraudGuard — Main Streamlit entrypoint
"""

import streamlit as st
from utils.styles import CSS, PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)
st.markdown(CSS, unsafe_allow_html=True)

# ── Sidebar navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:16px 0 20px;border-bottom:0.5px solid rgba(255,255,255,0.12);margin-bottom:20px">
        <div style="font-family:'IBM Plex Mono',monospace;font-size:18px;font-weight:600;color:#fff;letter-spacing:-0.01em">
            Fraud<span style="color:#FFAB00">Guard</span>
        </div>
        <div style="font-size:11px;color:rgba(255,255,255,0.4);margin-top:2px">ML Fraud Detection</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["📊  Dashboard", "🔍  Risk Scorer", "📈  Model Insights", "📋  Transaction Log"],
        label_visibility="collapsed",
    )



    st.markdown("<hr style='margin:20px 0;border-color:rgba(255,255,255,0.1)'>", unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:11px;color:rgba(255,255,255,0.35);line-height:1.6">
        Model: XGBoost + SMOTE<br>
        Framework: Scikit-learn<br>
        UI: Streamlit<br><br>
        <span style="color:rgba(255,255,255,0.2)">v1.0.0</span>
    </div>
    """, unsafe_allow_html=True)

# ── Route pages ───────────────────────────────────────────────────────────────
# if page == "🏠  Overview":
#     from pages import overview
#     overview.render()
if page == "📊  Dashboard":
    from pages import dashboard
    dashboard.render()

elif page == "🔍  Risk Scorer":
    from pages import scorer
    scorer.render()

elif page == "📈  Model Insights":
    from pages import model_insights
    model_insights.render()

elif page == "📋  Transaction Log":
    from pages import txn_log
    txn_log.render()
