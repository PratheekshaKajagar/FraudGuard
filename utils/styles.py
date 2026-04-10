"""
FraudGuard — Shared styles and constants
"""

BRAND     = "#0052CC"
AMBER     = "#FFAB00"
NAVY      = "#172B4D"
STEEL     = "#7A869A"
BG        = "#F4F5F7"
DANGER    = "#DE350B"
SUCCESS   = "#00875A"
WHITE     = "#FFFFFF"
BORDER    = "#DFE1E6"

CATEGORIES = [
    "Groceries",
    "Electronics",
    "Travel & Airlines",
    "Online Retail",
    "Restaurant / Food",
    "Crypto / Digital Assets",
    "Wire Transfer",
    "ATM Withdrawal",
    "Gambling",
    "Healthcare",
    "Utilities",
    "Entertainment",
]

PAGE_CONFIG = dict(
    page_title="FraudGuard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=DM+Sans:wght@400;500;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
}}
h1, h2, h3 {{
    font-family: 'IBM Plex Mono', monospace;
    color: {NAVY};
}}

/* Sidebar */
[data-testid="stSidebar"] {{
    background: {NAVY} !important;
    min-width: 230px !important;
}}
[data-testid="stSidebar"] * {{
    color: rgba(255,255,255,0.85) !important;
}}
[data-testid="stSidebar"] .stRadio label {{
    font-size: 14px;
    padding: 6px 0;
    cursor: pointer;
}}
[data-testid="stSidebar"] hr {{
    border-color: rgba(255,255,255,0.12) !important;
}}

/* Metric cards */
[data-testid="stMetric"] {{
    background: {WHITE};
    border: 0.5px solid {BORDER};
    border-radius: 10px;
    padding: 14px 16px;
}}
[data-testid="stMetric"] label {{
    font-size: 11px !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: {STEEL} !important;
}}
[data-testid="stMetric"] [data-testid="stMetricValue"] {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 24px;
    color: {NAVY};
}}

/* Buttons */
.stButton > button {{
    background: {BRAND};
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    font-size: 14px;
    padding: 10px 20px;
    transition: background 0.15s;
}}
.stButton > button:hover {{
    background: #003E99;
    border: none;
    color: white;
}}

/* Inputs */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {{
    border-radius: 8px !important;
    border-color: {BORDER} !important;
    font-family: 'DM Sans', sans-serif;
}}

/* Dataframe */
.stDataFrame {{
    border-radius: 10px;
    overflow: hidden;
    border: 0.5px solid {BORDER};
}}

/* Remove top padding */
.block-container {{
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
}}

/* Risk badge */
.badge-high   {{ background:#FFEBE6; color:#BF2600; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:600; font-family:'IBM Plex Mono',monospace; }}
.badge-medium {{ background:#FFF7E0; color:#8A6000; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:600; font-family:'IBM Plex Mono',monospace; }}
.badge-low    {{ background:#E3FCEF; color:#006644; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:600; font-family:'IBM Plex Mono',monospace; }}

/* Section headers */
.section-header {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    color: {STEEL};
    text-transform: uppercase;
    letter-spacing: 0.1em;
    border-bottom: 0.5px solid {BORDER};
    padding-bottom: 8px;
    margin-bottom: 16px;
}}

/* AI box */
.ai-box {{
    background: #F8F9FA;
    border: 0.5px solid {BORDER};
    border-left: 3px solid {BRAND};
    border-radius: 0 8px 8px 0;
    padding: 16px;
    font-size: 13.5px;
    line-height: 1.7;
    color: {NAVY};
    margin-top: 12px;
}}
.ai-label {{
    font-size: 10px;
    font-weight: 600;
    color: {BRAND};
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 6px;
}}

/* Stat highlight */
.stat-box {{
    background: {WHITE};
    border: 0.5px solid {BORDER};
    border-top: 3px solid {BRAND};
    border-radius: 0 0 10px 10px;
    padding: 14px;
    text-align: center;
}}
.stat-box.danger  {{ border-top-color: {DANGER}; }}
.stat-box.success {{ border-top-color: {SUCCESS}; }}
.stat-box.amber   {{ border-top-color: {AMBER}; }}

/* Hero banner */
.hero-banner {{
    background: {BRAND};
    border-radius: 12px;
    padding: 28px 28px 24px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}}
.hero-title {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 28px;
    font-weight: 600;
    color: white;
    margin-bottom: 6px;
}}
.hero-title span {{ color: {AMBER}; }}
.hero-sub {{ font-size: 13px; color: rgba(255,255,255,0.65); max-width: 500px; line-height: 1.6; }}
.hero-badge {{
    display: inline-block;
    background: rgba(255,171,0,0.18);
    border: 1px solid rgba(255,171,0,0.35);
    border-radius: 100px;
    padding: 4px 12px;
    font-size: 10px;
    font-weight: 600;
    color: {AMBER};
    letter-spacing: 0.07em;
    text-transform: uppercase;
    margin-bottom: 10px;
}}
</style>
"""
