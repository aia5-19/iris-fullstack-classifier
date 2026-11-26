"""Theme for the Streamlit UI: photo background + readable glass card.

Pick a theme with the UI_THEME environment variable ("blossom" or "daisies").
"""
import base64
import os
from pathlib import Path

import streamlit as st

_ASSETS = Path(__file__).parent / "assets"

THEMES = {
    "blossom": {  # pink flowers on warm yellow
        "image": "blossom.jpg",
        "a1": "#d6568f", "a2": "#ee86ad", "title": "#9c2f68",
        "ink": "#3a2236", "soft": "#fff1f6", "line": "#f1c3d6",
        "shadow": "120, 40, 80", "card": "255, 251, 247",
    },
    "daisies": {  # white daisies
        "image": "daisies.jpg",
        "a1": "#e59a12", "a2": "#f3c13d", "title": "#2f6b3f",
        "ink": "#22301f", "soft": "#fffaeb", "line": "#efd9a0",
        "shadow": "20, 50, 25", "card": "255, 255, 252",
    },
}


def _bg(image: str) -> str:
    try:
        data = base64.b64encode((_ASSETS / image).read_bytes()).decode()
        return f"url('data:image/jpeg;base64,{data}')"
    except OSError:
        return "linear-gradient(135deg,#fff1f6,#ffe9b8)"


def apply_theme(name: str | None = None) -> None:
    t = THEMES.get(name or os.getenv("UI_THEME", "blossom"), THEMES["blossom"])
    st.markdown(
        f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Poppins:wght@400;500;600&display=swap');

:root {{
  --a1: {t['a1']}; --a2: {t['a2']}; --title: {t['title']};
  --ink: {t['ink']}; --soft: {t['soft']}; --line: {t['line']};
}}

html, body, [class*="css"] {{ font-family: 'Poppins', sans-serif; }}

/* Photo background */
[data-testid="stAppViewContainer"] {{
  background-image: {_bg(t['image'])};
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
}}
[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stAppDeployButton"], [data-testid="stToolbar"] {{ display: none; }}
#MainMenu, footer {{ visibility: hidden; }}

/* Card */
.block-container {{
  max-width: 720px;
  margin-top: 3rem;
  padding: 2.4rem 2.4rem 2rem;
  background: rgba({t['card']}, 0.9);
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  border: 1px solid rgba(255, 255, 255, 0.9);
  border-radius: 26px;
  box-shadow: 0 18px 50px rgba({t['shadow']}, 0.22);
}}

/* Text */
.block-container, .block-container p, .block-container li, .block-container span,
.block-container label, [data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"] p {{ color: var(--ink) !important; }}
h1, h2, h3 {{
  font-family: 'Playfair Display', serif !important;
  color: var(--title) !important;
  -webkit-text-fill-color: var(--title) !important;
}}

/* Form + inputs */
[data-testid="stForm"] {{
  background: var(--soft);
  border: 1px solid var(--line);
  border-radius: 20px;
}}
[data-baseweb="input"], [data-baseweb="base-input"],
[data-testid="stNumberInputContainer"] {{
  background: #ffffff !important;
  border-radius: 12px !important;
}}
[data-baseweb="input"] {{ border: 1.5px solid var(--line) !important; }}
[data-testid="stNumberInput"] input {{ color: var(--ink) !important; background: #ffffff !important; }}
[data-testid="stNumberInput"] button {{
  background: var(--soft) !important;
  color: var(--title) !important;
  border: none !important;
}}

/* Buttons */
[data-testid="stFormSubmitButton"] button, .stFormSubmitButton button, .stButton button {{
  background: linear-gradient(135deg, var(--a1), var(--a2)) !important;
  border: none !important;
  border-radius: 999px !important;
  padding: .6rem 2.2rem !important;
  box-shadow: 0 8px 20px rgba({t['shadow']}, .28);
  transition: transform .15s ease, box-shadow .15s ease;
}}
[data-testid="stFormSubmitButton"] button *, .stFormSubmitButton button *, .stButton button * {{
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
  font-weight: 600 !important;
}}
[data-testid="stFormSubmitButton"] button:hover, .stFormSubmitButton button:hover {{
  transform: translateY(-2px);
  box-shadow: 0 12px 26px rgba({t['shadow']}, .36);
}}

/* Prediction card */
.result-card {{
  display: flex; align-items: center; gap: 1.1rem;
  margin: 1.4rem 0 .6rem;
  padding: 1.1rem 1.4rem;
  background: linear-gradient(135deg, var(--soft), #ffffff);
  border: 1.5px solid var(--line);
  border-radius: 20px;
}}
.result-emoji {{ font-size: 2.6rem; line-height: 1; }}
.result-label {{ font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; color: var(--ink) !important; opacity: .7; }}
.result-name {{ font-family: 'Playfair Display', serif; font-size: 1.9rem; font-weight: 700; color: var(--title) !important; }}
.result-id {{ font-size: .85rem; color: var(--ink) !important; opacity: .7; }}

[data-testid="stDataFrame"] {{ border-radius: 14px; overflow: hidden; border: 1px solid var(--line); }}
</style>
""",
        unsafe_allow_html=True,
    )
