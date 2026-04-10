"""
FraudGuard — Synthetic dataset generator
Run once to create fraud_data.csv in this folder.
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

np.random.seed(42)
N = 50_000

categories = [
    "Groceries", "Electronics", "Travel & Airlines", "Online Retail",
    "Restaurant / Food", "Crypto / Digital Assets", "Wire Transfer",
    "ATM Withdrawal", "Gambling", "Healthcare", "Utilities", "Entertainment",
]

cat_fraud_rate = {
    "Groceries": 0.005,
    "Electronics": 0.04,
    "Travel & Airlines": 0.06,
    "Online Retail": 0.03,
    "Restaurant / Food": 0.004,
    "Crypto / Digital Assets": 0.15,
    "Wire Transfer": 0.18,
    "ATM Withdrawal": 0.10,
    "Gambling": 0.12,
    "Healthcare": 0.008,
    "Utilities": 0.003,
    "Entertainment": 0.02,
}

cat_arr = np.random.choice(categories, size=N, p=[
    0.20, 0.12, 0.08, 0.15, 0.10, 0.04, 0.03, 0.06, 0.04, 0.07, 0.06, 0.05,
])

# WITH THIS:
_hour_p = np.array([
    0.02, 0.015, 0.01, 0.01, 0.01, 0.015, 0.02, 0.04, 0.06, 0.07,
    0.07, 0.07,  0.06, 0.06, 0.06, 0.06,  0.06, 0.07, 0.07, 0.06,
    0.05, 0.04,  0.035, 0.025,
])
_hour_p = _hour_p / _hour_p.sum()   # normalise so it sums to exactly 1.0
hour = np.random.choice(range(24), size=N, p=_hour_p)

amount = np.where(
    np.isin(cat_arr, ["Wire Transfer", "Crypto / Digital Assets", "Travel & Airlines"]),
    np.random.lognormal(mean=7.5, sigma=1.0, size=N),
    np.random.lognormal(mean=4.5, sigma=1.2, size=N),
)
amount = np.clip(amount, 1, 50_000).round(2)

distance_from_home = np.random.exponential(scale=80, size=N).round(1)
txn_velocity_24h   = np.random.poisson(lam=3, size=N)
avg_txn_amount     = np.random.lognormal(mean=4.8, sigma=0.8, size=N).round(2)
is_weekend         = np.random.binomial(1, 0.28, size=N)
is_international   = np.random.binomial(1, 0.12, size=N)

base_fraud_prob = np.array([cat_fraud_rate[c] for c in cat_arr])
fraud_prob = base_fraud_prob.copy()
fraud_prob += (hour < 5) * 0.06
fraud_prob += (hour >= 22) * 0.03
fraud_prob += (amount > 5000) * 0.05
fraud_prob += (distance_from_home > 500) * 0.08
fraud_prob += (txn_velocity_24h > 6) * 0.07
fraud_prob += (is_international == 1) * 0.06
fraud_prob += (amount > avg_txn_amount * 4) * 0.06
fraud_prob = np.clip(fraud_prob, 0, 1)

is_fraud = np.random.binomial(1, fraud_prob)

df = pd.DataFrame({
    "transaction_id":   [f"TXN-{100000+i}" for i in range(N)],
    "amount":           amount,
    "category":         cat_arr,
    "hour":             hour,
    "distance_from_home": distance_from_home,
    "txn_velocity_24h": txn_velocity_24h,
    "avg_txn_amount":   avg_txn_amount,
    "is_weekend":       is_weekend,
    "is_international": is_international,
    "is_fraud":         is_fraud,
})

df.to_csv("fraud_data.csv", index=False)
print(f"Saved {N:,} rows | Fraud rate: {is_fraud.mean()*100:.2f}%")
