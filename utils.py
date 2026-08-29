"""
Helper utilities and CSS styling for the AI Content & Marketing Studio.
"""

import re
import json
import streamlit as st

# Pre-defined Tone Presets
TONE_PRESETS = [
    "🚀 High Energy & Inspiring",
    "💼 Professional & Authoritative",
    "☕ Conversational & Friendly",
    "🔥 Urgent & Persuasive (Direct Response)",
    "💡 Thought-Provoking & Analytical",
    "🎨 Creative & Witty",
    "🌿 Empathetic & Warm",
    "⚡ Bold & Disruptive",
    "Custom (Type your own)"
]

# Pre-defined Audience Personas
AUDIENCE_PRESETS = [
    "💼 B2B SaaS Decision Makers & CTOs",
    "🛍️ Direct-to-Consumer (D2C) Online Shoppers",
    "🚀 Startup Founders & Entrepreneurs",
    "📈 Growth Marketers & Agency Owners",
    "🎯 Gen Z / Social Media Enthusiasts",
    "🏡 Busy Parents & Homeowners",
    "💻 Tech Developers & Engineers",
    "🎓 Students & Young Professionals",
    "Custom (Type your own)"
]

# Available Gemini Models
GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-pro",
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-2.0-flash-exp"
]


def load_custom_css():
    """Inject modern, dark-mode glassmorphic CSS styling into Streamlit."""
    custom_css = """
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    /* Global Typography & Background */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    /* Main App Header Banner */
    .hero-banner {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(168, 85, 247, 0.18) 50%, rgba(236, 72, 153, 0.12) 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 2.2rem 2.2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        position: relative;
        overflow: hidden;
    }

    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(147, 51, 234, 0.3) 0%, rgba(0,0,0,0) 70%);
        border-radius: 50%;
        pointer-events: none;
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #60A5FA, #A78BFA, #F472B6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }

    .hero-subtitle {
        color: #94A3B8;
        font-size: 1.1rem;
        max-width: 800px;
        line-height: 1.5;
    }

    /* Badge Pills */
    .badge-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 0.82rem;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
        background: rgba(99, 102, 241, 0.2);
        color: #A5B4FC;
        border: 1px solid rgba(99, 102, 241, 0.35);
    }

    .badge-pill-green {
        background: rgba(16, 185, 129, 0.18);
        color: #6EE7B7;
        border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .badge-pill-purple {
        background: rgba(168, 85, 247, 0.18);
        color: #D8B4FE;
        border: 1px solid rgba(168, 85, 247, 0.35);
    }

    /* Output Card Container */
    .output-container {
        background: rgba(30, 41, 59, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 1.8rem;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3);
    }

    /* Metric Cards */
    .metric-card {
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
    }

    .metric-card .val {
        font-size: 1.6rem;
        font-weight: 700;
        color: #38BDF8;
    }

    .metric-card .lbl {
        font-size: 0.8rem;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* Primary Generate Button */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 50%, #EC4899 100%);
        color: white;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.8rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 14px 0 rgba(99, 102, 241, 0.39);
        width: 100%;
    }

    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px 0 rgba(139, 92, 246, 0.55);
        filter: brightness(1.1);
    }

    div.stButton > button:first-child:active {
        transform: translateY(1px);
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 23, 42, 0.4);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.06);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 18px;
        color: #94A3B8;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        background: rgba(99, 102, 241, 0.25) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(99, 102, 241, 0.4) !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.85);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)


def calculate_stats(text: str) -> dict:
    """Calculate word count, character count, and estimated reading time."""
    if not text:
        return {"words": 0, "chars": 0, "reading_time": "< 1 min", "estimated_tokens": 0}
    
    words = len(re.findall(r'\b\w+\b', text))
    chars = len(text)
    minutes = max(1, round(words / 225))
    tokens = int(words * 1.35)
    
    return {
        "words": words,
        "chars": chars,
        "reading_time": f"{minutes} min" if words >= 150 else "< 1 min",
        "estimated_tokens": tokens
    }


def render_metric_cards(stats: dict):
    """Render 4 responsive stats metrics in a single row."""
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="metric-card"><div class="val">{stats["words"]:,}</div><div class="lbl">Words</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><div class="val">{stats["chars"]:,}</div><div class="lbl">Characters</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card"><div class="val">{stats["reading_time"]}</div><div class="lbl">Read Time</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="metric-card"><div class="val">~{stats["estimated_tokens"]:,}</div><div class="lbl">Est. Tokens</div></div>', unsafe_allow_html=True)


def render_export_buttons(content: str, filename_prefix: str = "ai_marketing_content"):
    """Render export download buttons for Markdown, Plain Text, and JSON."""
    stats = calculate_stats(content)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.download_button(
            label="📥 Download Markdown (.md)",
            data=content,
            file_name=f"{filename_prefix}.md",
            mime="text/markdown",
            use_container_width=True
        )
    with col2:
        st.download_button(
            label="📄 Download Text (.txt)",
            data=content,
            file_name=f"{filename_prefix}.txt",
            mime="text/plain",
            use_container_width=True
        )
    with col3:
        json_export = json.dumps({
            "generated_content": content,
            "metadata": stats
        }, indent=2)
        st.download_button(
            label="📊 Download JSON (.json)",
            data=json_export,
            file_name=f"{filename_prefix}.json",
            mime="application/json",
            use_container_width=True
        )
