"""
FraudGuard — Prediction utilities
Loads the saved XGB model and provides a predict() function.
"""

import os
import numpy as np
import pandas as pd
import joblib

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(_BASE, "models", "xgb_fraud.joblib")
ENC_PATH   = os.path.join(_BASE, "models", "label_encoder.joblib")
META_PATH  = os.path.join(_BASE, "models", "model_meta.joblib")


def load_artifacts():
    model = joblib.load(MODEL_PATH)
    le    = joblib.load(ENC_PATH)
    meta  = joblib.load(META_PATH)
    return model, le, meta


def predict(amount: float, category: str, hour: int,
            distance_from_home: float, txn_velocity_24h: int,
            avg_txn_amount: float, is_weekend: int,
            is_international: int) -> dict:
    """
    Returns dict:
        score        : float  0-100 fraud probability
        label        : str    HIGH / MEDIUM / LOW
        proba        : float  raw probability
        factors      : dict   feature -> contribution score
    """
    model, le, meta = load_artifacts()

    known_cats = meta["categories"]
    if category not in known_cats:
        category = known_cats[0]

    cat_enc = le.transform([category])[0]
    amount_to_avg_ratio = amount / (avg_txn_amount + 1)
    is_late_night = int(hour <= 4 or hour >= 22)

    row = pd.DataFrame([{
        "amount":               amount,
        "category_enc":         cat_enc,
        "hour":                 hour,
        "distance_from_home":   distance_from_home,
        "txn_velocity_24h":     txn_velocity_24h,
        "avg_txn_amount":       avg_txn_amount,
        "is_weekend":           is_weekend,
        "is_international":     is_international,
        "amount_to_avg_ratio":  amount_to_avg_ratio,
        "is_late_night":        is_late_night,
    }])

    proba = float(model.predict_proba(row)[0, 1])
    score = round(proba * 100, 1)

    if score >= 65:
        label = "HIGH"
    elif score >= 30:
        label = "MEDIUM"
    else:
        label = "LOW"

    raw_importance = meta["feature_importance"]
    total = sum(raw_importance.values()) or 1
    factors = {
        "Transaction amount":    round(raw_importance.get("amount", 0) / total * 100, 1),
        "Merchant category":     round(raw_importance.get("category_enc", 0) / total * 100, 1),
        "Time of day":           round((raw_importance.get("hour", 0) + raw_importance.get("is_late_night", 0)) / total * 100, 1),
        "Distance from home":    round(raw_importance.get("distance_from_home", 0) / total * 100, 1),
        "Transaction velocity":  round(raw_importance.get("txn_velocity_24h", 0) / total * 100, 1),
        "Amount vs avg ratio":   round(raw_importance.get("amount_to_avg_ratio", 0) / total * 100, 1),
    }

    return {
        "score":   score,
        "label":   label,
        "proba":   proba,
        "factors": factors,
        "meta":    meta["metrics"],
    }
