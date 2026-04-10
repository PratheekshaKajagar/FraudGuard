"""
FraudGuard — Data loader
Loads and caches the dataset for dashboard use.
"""

import os
import numpy as np
import pandas as pd
import streamlit as st

_BASE      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH  = os.path.join(_BASE, "data", "fraud_data.csv")


@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    if not os.path.exists(DATA_PATH):
        st.error("Dataset not found. Run `python data/generate_data.py` first.")
        st.stop()
    df = pd.read_csv(DATA_PATH)
    df["timestamp"] = pd.date_range(
        start="2024-01-01", periods=len(df), freq="10min"
    )
    df["date"] = df["timestamp"].dt.date
    df["month"] = df["timestamp"].dt.to_period("M").astype(str)
    df["amount_to_avg_ratio"] = (df["amount"] / (df["avg_txn_amount"] + 1)).round(3)
    df["risk_label"] = pd.cut(
        df["amount"],
        bins=[0, 500, 3000, float("inf")],
        labels=["Low", "Medium", "High"],
    )
    return df


def get_summary(df: pd.DataFrame) -> dict:
    fraud = df[df["is_fraud"] == 1]
    return {
        "total":         len(df),
        "fraud_count":   len(fraud),
        "fraud_rate":    round(len(fraud) / len(df) * 100, 2),
        "fraud_amount":  round(fraud["amount"].sum(), 2),
        "avg_fraud_amt": round(fraud["amount"].mean(), 2),
        "top_category":  fraud["category"].value_counts().idxmax(),
    }
