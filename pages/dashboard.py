"""
FraudGuard — Dashboard page
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from utils.data_loader import load_data, get_summary
from utils.styles import BRAND, AMBER, DANGER, SUCCESS, NAVY, STEEL, BG, WHITE, BORDER

PLOTLY_LAYOUT = dict(
    font_family="DM Sans",
    plot_bgcolor=WHITE,
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=0, r=0, t=30, b=0),
)


def render():
    st.markdown('<div class="section-header">Analytics dashboard</div>', unsafe_allow_html=True)

    df = load_data()
    summary = get_summary(df)

    # ── KPI row ───────────────────────────────────────────────────────────────
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total transactions", f"{summary['total']:,}")
    k2.metric("Fraud detected",     f"{summary['fraud_count']:,}", delta_color="inverse")
    k3.metric("Fraud rate",         f"{summary['fraud_rate']}%")
    k4.metric("Fraud $ value",      f"${summary['fraud_amount']:,.0f}")
    k5.metric("Avg fraud amount",   f"${summary['avg_fraud_amt']:,.0f}")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Fraud over time ───────────────────────────────────────────────────────
    daily = (
        df.groupby(["date", "is_fraud"])
          .size()
          .reset_index(name="count")
    )
    daily["type"] = daily["is_fraud"].map({0: "Legitimate", 1: "Fraudulent"})

    fig_line = px.line(
        daily, x="date", y="count", color="type",
        color_discrete_map={"Legitimate": BRAND, "Fraudulent": DANGER},
        title="Daily transactions — fraud vs legitimate",
    )
    fig_line.update_layout(**PLOTLY_LAYOUT, height=280)
    fig_line.update_traces(line_width=2)
    st.plotly_chart(fig_line, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 2: category + hourly ──────────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        cat_fraud = (
            df.groupby("category")["is_fraud"]
              .agg(["sum", "count"])
              .reset_index()
        )
        cat_fraud.columns = ["category", "fraud", "total"]
        cat_fraud["rate"] = (cat_fraud["fraud"] / cat_fraud["total"] * 100).round(2)
        cat_fraud = cat_fraud.sort_values("rate", ascending=True)

        fig_bar = go.Figure(go.Bar(
            x=cat_fraud["rate"],
            y=cat_fraud["category"],
            orientation="h",
            marker_color=BRAND,
            text=cat_fraud["rate"].map(lambda v: f"{v:.1f}%"),
            textposition="outside",
        ))
        fig_bar.update_layout(
            **PLOTLY_LAYOUT,
            title="Fraud rate by category (%)",
            height=350,
            xaxis=dict(showgrid=False, showticklabels=False),
            yaxis=dict(tickfont=dict(size=11)),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col2:
        hourly_fraud = (
            df[df["is_fraud"] == 1]
              .groupby("hour")
              .size()
              .reset_index(name="count")
        )
        all_hours = pd.DataFrame({"hour": range(24)})
        hourly_fraud = all_hours.merge(hourly_fraud, on="hour", how="left").fillna(0)

        fig_hourly = go.Figure(go.Bar(
            x=hourly_fraud["hour"],
            y=hourly_fraud["count"],
            marker_color=[
                DANGER if (h <= 4 or h >= 22) else BRAND
                for h in hourly_fraud["hour"]
            ],
        ))
        fig_hourly.update_layout(
            **PLOTLY_LAYOUT,
            title="Fraud volume by hour of day",
            height=350,
            xaxis=dict(tickmode="linear", tick0=0, dtick=2,
                       title="Hour", gridcolor=BG),
            yaxis=dict(gridcolor=BG, title="Fraud count"),
        )
        st.plotly_chart(fig_hourly, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 3: amount dist + donut ─────────────────────────────────────────────
    col3, col4 = st.columns(2)

    with col3:
        fraud_amounts = df[df["is_fraud"] == 1]["amount"].clip(upper=15000)
        legit_amounts = df[df["is_fraud"] == 0]["amount"].clip(upper=15000).sample(
            n=min(5000, len(df[df["is_fraud"] == 0])), random_state=42
        )
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(
            x=legit_amounts, name="Legitimate",
            marker_color=BRAND, opacity=0.6, nbinsx=50,
        ))
        fig_hist.add_trace(go.Histogram(
            x=fraud_amounts, name="Fraudulent",
            marker_color=DANGER, opacity=0.7, nbinsx=50,
        ))
        fig_hist.update_layout(
            **PLOTLY_LAYOUT,
            title="Transaction amount distribution",
            barmode="overlay",
            height=280,
            xaxis=dict(title="Amount (USD)", gridcolor=BG),
            yaxis=dict(title="Count", gridcolor=BG),
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col4:
        risk_counts = df["is_fraud"].value_counts()
        fig_donut = go.Figure(go.Pie(
            labels=["Legitimate", "Fraudulent"],
            values=[risk_counts.get(0, 0), risk_counts.get(1, 0)],
            hole=0.55,
            marker_colors=[BRAND, DANGER],
            textinfo="label+percent",
            textfont=dict(size=12),
        ))
        fig_donut.update_layout(
            **PLOTLY_LAYOUT,
            title="Legitimate vs fraudulent split",
            height=280,
            showlegend=False,
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 4: distance + velocity scatter ────────────────────────────────────
    st.markdown('<div class="section-header">Feature relationships</div>', unsafe_allow_html=True)

    sample = df.sample(n=min(3000, len(df)), random_state=42)
    fig_scatter = px.scatter(
        sample,
        x="distance_from_home",
        y="amount",
        color=sample["is_fraud"].map({0: "Legitimate", 1: "Fraudulent"}),
        color_discrete_map={"Legitimate": BRAND, "Fraudulent": DANGER},
        opacity=0.45,
        title="Distance from home vs transaction amount",
        labels={"x": "Distance (km)", "y": "Amount (USD)", "color": ""},
    )
    fig_scatter.update_layout(**PLOTLY_LAYOUT, height=280)
    fig_scatter.update_traces(marker_size=4)
    st.plotly_chart(fig_scatter, use_container_width=True)
