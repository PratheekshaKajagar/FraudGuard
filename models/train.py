"""
FraudGuard — Model trainer
Run: python models/train.py
Saves model + encoder + feature list to models/
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    classification_report, roc_auc_score,
    confusion_matrix, f1_score, precision_score, recall_score,
)
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE

DATA_PATH  = os.path.join(os.path.dirname(__file__), "..", "data", "fraud_data.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "xgb_fraud.joblib")
ENC_PATH   = os.path.join(os.path.dirname(__file__), "label_encoder.joblib")
META_PATH  = os.path.join(os.path.dirname(__file__), "model_meta.joblib")

FEATURES = [
    "amount", "category_enc", "hour",
    "distance_from_home", "txn_velocity_24h",
    "avg_txn_amount", "is_weekend", "is_international",
    "amount_to_avg_ratio", "is_late_night",
]
TARGET = "is_fraud"


def train():
    print("Loading data …")
    df = pd.read_csv(DATA_PATH)

    le = LabelEncoder()
    df["category_enc"] = le.fit_transform(df["category"])
    df["amount_to_avg_ratio"] = (df["amount"] / (df["avg_txn_amount"] + 1)).round(4)
    df["is_late_night"] = (df["hour"].between(0, 4) | (df["hour"] >= 22)).astype(int)

    X = df[FEATURES]
    y = df[TARGET]

    print(f"  Rows: {len(df):,}  |  Fraud rate: {y.mean()*100:.2f}%")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Applying SMOTE …")
    sm = SMOTE(random_state=42)
    X_res, y_res = sm.fit_resample(X_train, y_train)
    print(f"  After SMOTE: {len(X_res):,} samples")

    print("Training XGBoost …")
    model = XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        scale_pos_weight=1,
        use_label_encoder=False,
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_res, y_res, eval_set=[(X_test, y_test)], verbose=50)

    y_pred  = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    auc = roc_auc_score(y_test, y_proba)
    f1  = f1_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec  = recall_score(y_test, y_pred)

    print(f"\n  ROC-AUC  : {auc:.4f}")
    print(f"  F1 Score : {f1:.4f}")
    print(f"  Precision: {prec:.4f}")
    print(f"  Recall   : {rec:.4f}")
    print("\n", classification_report(y_test, y_pred))

    importance = dict(zip(FEATURES, model.feature_importances_.tolist()))

    meta = {
        "features":     FEATURES,
        "categories":   list(le.classes_),
        "metrics": {
            "roc_auc":   round(auc, 4),
            "f1":        round(f1, 4),
            "precision": round(prec, 4),
            "recall":    round(rec, 4),
        },
        "feature_importance": importance,
    }

    joblib.dump(model, MODEL_PATH)
    joblib.dump(le,    ENC_PATH)
    joblib.dump(meta,  META_PATH)
    print(f"\nSaved model  → {MODEL_PATH}")
    print(f"Saved encoder → {ENC_PATH}")
    print(f"Saved meta   → {META_PATH}")


if __name__ == "__main__":
    train()
