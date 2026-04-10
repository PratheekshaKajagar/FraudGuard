"""
FraudGuard — Model Insights page
"""

import os
import streamlit as st
import plotly.graph_objects as go
import numpy as np
import joblib
from utils.styles import BRAND, AMBER, DANGER, SUCCESS, NAVY, STEEL, BG, WHITE, BORDER

_BASE      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META_PATH  = os.path.join(_BASE, "models", "model_meta.joblib")

PLOTLY_LAYOUT = dict(
    font_family="DM Sans",
    plot_bgcolor=WHITE,
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=0, r=0, t=36, b=0),
)


def render():
    st.markdown('<div class="section-header">Model insights</div>', unsafe_allow_html=True)

    if not os.path.exists(META_PATH):
        st.warning("Model not trained yet. Run `python models/train.py` first.")
        return

    meta = joblib.load(META_PATH)
    metrics = meta["metrics"]
    importance = meta["feature_importance"]

    # ── Metrics row ────────────────────────────────────────────────────────────
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("ROC-AUC",  f"{metrics['roc_auc']:.4f}")
    m2.metric("F1 Score", f"{metrics['f1']:.4f}")
    m3.metric("Precision",f"{metrics['precision']:.4f}")
    m4.metric("Recall",   f"{metrics['recall']:.4f}")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Feature importance ─────────────────────────────────────────────────────
    col1, col2 = st.columns([1.2, 1])

    with col1:
        sorted_imp = sorted(importance.items(), key=lambda x: x[1])
        labels = [k.replace("_", " ").title() for k, _ in sorted_imp]
        values = [v for _, v in sorted_imp]
        total = sum(values)
        pct    = [round(v / total * 100, 1) for v in values]

        fig = go.Figure(go.Bar(
            x=pct,
            y=labels,
            orientation="h",
            marker_color=BRAND,
            text=[f"{p:.1f}%" for p in pct],
            textposition="outside",
        ))
        fig.update_layout(
            **PLOTLY_LAYOUT,
            title="Feature importance (%)",
            height=380,
            xaxis=dict(showgrid=False, showticklabels=False),
            yaxis=dict(tickfont=dict(size=11)),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("**Model configuration**")
        config = {
            "Algorithm":        "XGBoost (XGBClassifier)",
            "Estimators":       "300",
            "Max depth":        "6",
            "Learning rate":    "0.05",
            "Subsample":        "0.8",
            "Col sample":       "0.8",
            "Imbalance fix":    "SMOTE",
            "Train / test":     "80% / 20%",
            "Eval metric":      "Log-loss",
        }
        for k, v in config.items():
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;padding:7px 0;
                        border-bottom:0.5px solid {BORDER};font-size:12.5px">
                <span style="color:{STEEL}">{k}</span>
                <span style="font-family:'IBM Plex Mono',monospace;color:{NAVY};
                             font-size:12px">{v}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Gauge-style metric visualisation ──────────────────────────────────────
    st.markdown('<div class="section-header">Performance overview</div>', unsafe_allow_html=True)

    gauge_cols = st.columns(4)
    gauge_data = [
        ("ROC-AUC",  metrics["roc_auc"],   BRAND),
        ("F1 Score", metrics["f1"],         SUCCESS),
        ("Precision",metrics["precision"],  AMBER),
        ("Recall",   metrics["recall"],     DANGER),
    ]

    for i, (name, val, color) in enumerate(gauge_data):
        with gauge_cols[i]:
            fig_g = go.Figure(go.Indicator(
                mode="gauge+number",
                value=round(val * 100, 1),
                title={"text": name, "font": {"size": 13, "family": "DM Sans"}},
                number={"suffix": "%", "font": {"size": 22, "family": "IBM Plex Mono"}},
                gauge={
                    "axis":  {"range": [0, 100], "tickfont": {"size": 9}},
                    "bar":   {"color": color, "thickness": 0.6},
                    "bgcolor": BG,
                    "borderwidth": 0,
                    "steps": [{"range": [0, 100], "color": BG}],
                    "threshold": {
                        "line": {"color": "black", "width": 2},
                        "thickness": 0.8,
                        "value": val * 100,
                    },
                },
            ))
            fig_g.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=30, b=10),
                height=180,
                font_family="DM Sans",
            )
            st.plotly_chart(fig_g, use_container_width=True)

    # ── Pipeline diagram ───────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">ML pipeline</div>', unsafe_allow_html=True)

    steps = [
        ("Raw data",      "50k transactions",   BRAND),
        ("Feature eng.",  "10 features",        "#185FA5"),
        ("SMOTE",         "Class balancing",    AMBER),
        ("Train/Test",    "80 / 20 split",      STEEL),
        ("XGBoost",       "300 estimators",     SUCCESS),
        ("Evaluate",      "AUC · F1 · Prec",    DANGER),
        ("Save model",    ".joblib artefacts",  NAVY),
    ]

    cols = st.columns(len(steps))
    for i, (title, sub, color) in enumerate(steps):
        with cols[i]:
            st.markdown(f"""
            <div style="text-align:center">
                <div style="background:{color};color:#fff;border-radius:8px;
                            padding:10px 6px;font-size:12px;font-weight:600;
                            font-family:'DM Sans',sans-serif;margin-bottom:5px">
                    {title}
                </div>
                <div style="font-size:10px;color:{STEEL};line-height:1.4">{sub}</div>
                {"<div style='font-size:16px;text-align:center;color:#DFE1E6;margin-top:2px'>→</div>" if i < len(steps)-1 else ""}
            </div>
            """, unsafe_allow_html=True)
