"""
FraudGuard — Transaction Log page
"""

import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from utils.styles import DANGER, SUCCESS, AMBER, NAVY, STEEL, BORDER, BRAND


def render():
    st.markdown('<div class="section-header">Transaction log</div>', unsafe_allow_html=True)

    df = load_data()

    # ── Filters ────────────────────────────────────────────────────────────────
    st.markdown("**Filters**")
    fc1, fc2, fc3, fc4 = st.columns(4)

    with fc1:
        fraud_filter = st.selectbox(
            "Status", ["All", "Fraudulent only", "Legitimate only"]
        )
    with fc2:
        cat_options = ["All"] + sorted(df["category"].unique().tolist())
        cat_filter  = st.selectbox("Category", cat_options)
    with fc3:
        min_amt, max_amt = st.slider(
            "Amount range (USD)",
            min_value=0, max_value=50_000,
            value=(0, 50_000), step=100,
        )
    with fc4:
        hour_range = st.slider("Hour range", 0, 23, (0, 23))

    # Apply filters
    filtered = df.copy()
    if fraud_filter == "Fraudulent only":
        filtered = filtered[filtered["is_fraud"] == 1]
    elif fraud_filter == "Legitimate only":
        filtered = filtered[filtered["is_fraud"] == 0]

    if cat_filter != "All":
        filtered = filtered[filtered["category"] == cat_filter]

    filtered = filtered[
        (filtered["amount"] >= min_amt) &
        (filtered["amount"] <= max_amt) &
        (filtered["hour"] >= hour_range[0]) &
        (filtered["hour"] <= hour_range[1])
    ]

    st.markdown(f"""
    <div style="font-size:12px;color:{STEEL};margin:8px 0 16px">
        Showing <strong style="color:{NAVY}">{len(filtered):,}</strong> of {len(df):,} transactions
    </div>
    """, unsafe_allow_html=True)

    # ── Table ──────────────────────────────────────────────────────────────────
    display = filtered[[
        "transaction_id", "amount", "category", "hour",
        "distance_from_home", "txn_velocity_24h",
        "is_weekend", "is_international", "is_fraud",
    ]].rename(columns={
        "transaction_id":     "TXN ID",
        "amount":             "Amount ($)",
        "category":           "Category",
        "hour":               "Hour",
        "distance_from_home": "Distance (km)",
        "txn_velocity_24h":   "Velocity 24h",
        "is_weekend":         "Weekend",
        "is_international":   "Intl",
        "is_fraud":           "Fraud",
    }).head(500)

    display["Amount ($)"] = display["Amount ($)"].map(lambda v: f"${v:,.2f}")
    display["Weekend"]    = display["Weekend"].map({0: "No", 1: "Yes"})
    display["Intl"]       = display["Intl"].map({0: "No", 1: "Yes"})
    display["Fraud"]      = display["Fraud"].map({0: "✅ Legit", 1: "🚨 Fraud"})

    def highlight_fraud(row):
        if "Fraud" in row.values:
            return ["background-color: #FFEBE6; color: #BF2600"] * len(row)
        return [""] * len(row)

    styled = (
        display.style
               .apply(lambda row: ["background-color:#FFEBE6;color:#BF2600"
                                   if row["Fraud"] == "🚨 Fraud" else ""
                                   for _ in row], axis=1)
               .set_properties(**{"font-size": "12px"})
               .format({"Distance (km)": "{:.1f}", "Velocity 24h": "{:.0f}"})
    )

    st.dataframe(styled, use_container_width=True, height=460)

    st.markdown(f"""
    <div style="font-size:11px;color:{STEEL};margin-top:6px">
        Displaying first 500 rows of filtered results.
    </div>
    """, unsafe_allow_html=True)

    # ── Download ───────────────────────────────────────────────────────────────
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download filtered data as CSV",
        data=csv,
        file_name="fraudguard_filtered.csv",
        mime="text/csv",
    )
