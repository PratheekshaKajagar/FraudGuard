"""
FraudGuard — Risk Scorer page (AI-powered via Claude API)
"""

import os
import streamlit as st
import anthropic
from groq import Groq
from utils.predictor import predict
from utils.styles import CATEGORIES, BRAND, DANGER, SUCCESS, AMBER, NAVY, STEEL, BORDER

from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_ai_explanation(inputs: dict, result: dict) -> str:
    """Call Claude API to explain the risk assessment."""
    if not GROQ_API_KEY:
        return (
            "⚠️ Anthropic API key not set. Add `ANTHROPIC_API_KEY` to your "
            "`.env` file or Streamlit secrets to enable AI explanations."
        )

    client = client = Groq(api_key=GROQ_API_KEY)

    factors_str = "\n".join(
        f"  - {k}: {v}% importance" for k, v in result["factors"].items()
    )
    prompt = f"""You are FraudGuard's AI analyst. A transaction was analyzed and returned the following result.

Transaction details:
  - Amount: ${inputs['amount']:,.2f}
  - Category: {inputs['category']}
  - Hour: {inputs['hour']:02d}:00
  - Distance from cardholder home: {inputs['distance_from_home']} km
  - Transactions in last 24h: {inputs['txn_velocity_24h']}
  - Cardholder avg transaction: ${inputs['avg_txn_amount']:,.2f}
  - Weekend transaction: {'Yes' if inputs['is_weekend'] else 'No'}
  - International: {'Yes' if inputs['is_international'] else 'No'}

Model result:
  - Fraud probability: {result['score']}%
  - Risk label: {result['label']}

Top contributing features (by model importance):
{factors_str}

Write a concise 3–4 sentence plain-English explanation of WHY this transaction received this risk score.
Point out the 2–3 most suspicious signals. End with a recommended action (approve / review / block).
Be direct and professional. Do not use bullet points."""

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.1-8b-instant"
    )

    return chat_completion.choices[0].message.content


def risk_color(label: str):
    return {"HIGH": DANGER, "MEDIUM": AMBER, "LOW": SUCCESS}.get(label, NAVY)


def render():
    st.markdown('<div class="section-header">AI-powered transaction risk scorer</div>', unsafe_allow_html=True)

    col_form, col_result = st.columns([1, 1], gap="large")

    # ── Input form ─────────────────────────────────────────────────────────────
    with col_form:
        st.markdown("**Transaction details**")

        amount = st.number_input(
            "Amount (USD)", min_value=1.0, max_value=100_000.0,
            value=2500.0, step=50.0, format="%.2f",
        )
        category = st.selectbox("Merchant category", CATEGORIES)

        c1, c2 = st.columns(2)
        hour = c1.number_input("Hour of day (0–23)", min_value=0, max_value=23, value=14)
        distance = c2.number_input("Distance from home (km)", min_value=0.0, value=120.0, step=10.0)

        c3, c4 = st.columns(2)
        velocity = c3.number_input("Transactions in last 24h", min_value=0, max_value=50, value=3)
        avg_amount = c4.number_input("Cardholder avg txn ($)", min_value=1.0, value=350.0, step=10.0)

        c5, c6 = st.columns(2)
        is_weekend = int(c5.checkbox("Weekend transaction"))
        is_intl    = int(c6.checkbox("International transaction"))

        analyze = st.button("Analyze transaction", use_container_width=True)

    # ── Results panel ───────────────────────────────────────────────────────────
    with col_result:
        if not analyze:
            st.markdown("""
            <div style="background:#F4F5F7;border-radius:12px;padding:2rem;
                        text-align:center;color:#7A869A;font-size:13px;min-height:300px;
                        display:flex;flex-direction:column;align-items:center;justify-content:center">
                <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                     stroke-width="1.5" style="margin-bottom:12px;opacity:0.35">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                </svg>
                <div>Fill in the form and click <strong>Analyze</strong><br>to get an AI-powered risk assessment.</div>
            </div>
            """, unsafe_allow_html=True)
            return

        inputs = dict(
            amount=amount, category=category, hour=hour,
            distance_from_home=distance, txn_velocity_24h=velocity,
            avg_txn_amount=avg_amount, is_weekend=is_weekend,
            is_international=is_intl,
        )

        with st.spinner("Running model…"):
            try:
                result = predict(**inputs)
            except Exception as e:
                st.error(f"Model not found. Run `python models/train.py` first.\n\n{e}")
                return

        score = result["score"]
        label = result["label"]
        color = risk_color(label)

        # Score display
        st.markdown(f"""
        <div style="background:#fff;border:0.5px solid {BORDER};border-radius:12px;
                    overflow:hidden;margin-bottom:12px">
            <div style="background:{color};padding:12px 16px;display:flex;
                        align-items:center;justify-content:space-between">
                <span style="font-size:11px;font-weight:600;color:#fff;
                             text-transform:uppercase;letter-spacing:0.06em">
                    Risk assessment
                </span>
                <span style="font-family:'IBM Plex Mono',monospace;font-size:11px;
                             color:rgba(255,255,255,0.7)">{label} RISK</span>
            </div>
            <div style="padding:16px;display:flex;align-items:center;gap:16px">
                <div style="text-align:center;min-width:80px">
                    <div style="font-family:'IBM Plex Mono',monospace;font-size:36px;
                                font-weight:600;color:{color};line-height:1">{score:.0f}</div>
                    <div style="font-size:11px;color:#7A869A;margin-top:2px">/ 100</div>
                </div>
                <div style="flex:1">
                    <div style="height:8px;background:#F4F5F7;border-radius:4px;overflow:hidden">
                        <div style="width:{score}%;height:100%;background:{color};
                                    border-radius:4px;transition:width 0.5s ease"></div>
                    </div>
                    <div style="display:flex;justify-content:space-between;
                                font-size:10px;color:#7A869A;margin-top:4px">
                        <span>Low (0–29)</span><span>Medium (30–64)</span><span>High (65+)</span>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Feature importance bars
        st.markdown(f"""
        <div style="background:#fff;border:0.5px solid {BORDER};border-radius:12px;
                    padding:14px 16px;margin-bottom:12px">
            <div style="font-size:11px;font-weight:600;color:#7A869A;
                        text-transform:uppercase;letter-spacing:0.06em;margin-bottom:12px">
                Contributing factors
            </div>
        """, unsafe_allow_html=True)

        for name, val in result["factors"].items():
            bar_color = BRAND if val < 25 else (AMBER if val < 40 else DANGER)
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px">
                <div style="width:130px;font-size:11.5px;color:{NAVY}">{name}</div>
                <div style="flex:1;height:5px;background:#F4F5F7;border-radius:3px;overflow:hidden">
                    <div style="width:{min(val*2.2, 100)}%;height:100%;
                                background:{bar_color};border-radius:3px"></div>
                </div>
                <div style="font-family:'IBM Plex Mono',monospace;font-size:11px;
                            color:{STEEL};width:34px;text-align:right">{val:.0f}%</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # AI explanation
        st.markdown("""
        <div style="font-size:10px;font-weight:600;color:#0052CC;
                    text-transform:uppercase;letter-spacing:0.06em;margin-bottom:6px">
         Analyst Explanation 
        </div>
        """, unsafe_allow_html=True)

        with st.spinner("Analyzing…"):
            explanation = get_ai_explanation(inputs, result)

        st.markdown(f"""
        <div class="ai-box">{explanation}</div>
        """, unsafe_allow_html=True)

        # Recommended action
        action_map = {
            "HIGH":   ("🔴 Block transaction",   DANGER,  "#FFEBE6"),
            "MEDIUM": ("🟡 Flag for review",     AMBER,   "#FFF7E0"),
            "LOW":    ("🟢 Approve transaction", SUCCESS, "#E3FCEF"),
        }
        action_text, action_color, action_bg = action_map[label]
        st.markdown(f"""
        <div style="margin-top:12px;padding:12px 16px;background:{action_bg};
                    border-radius:8px;font-size:13px;font-weight:600;color:{action_color}">
            Recommended action: {action_text}
        </div>
        """, unsafe_allow_html=True)