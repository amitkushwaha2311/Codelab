# ✨ Gemini AI Content & Marketing Studio

A high-performance, full-featured **GenAI Marketing & Content Studio** built with **Google Gemini (google-genai SDK)** and **Streamlit**.

Designed for marketing leaders, founders, copywriters, and content creators to generate high-ranking SEO articles, viral multi-channel social campaigns, high-converting ad frameworks, cold email outreach sequences, and multimodal vision-to-copy marketing assets.

---

## 🌟 Key Capabilities & Studios

| Feature Module | Capabilities |
| :--- | :--- |
| **📝 SEO Blog & Long-Form Articles** | Full SEO metadata headers (Title tags, Meta descriptions, Slugs, LSI keywords), structured H2/H3 body, Key Takeaway callouts, and Schema-ready FAQs. |
| **📱 Multi-Platform Social Suite** | Tailored copy generation for LinkedIn Thought Leadership, Twitter/X Threads (hook-to-CTA), Instagram captions + categorized hashtag suites, and YouTube scripts/descriptions. |
| **🎯 High-Converting Ad Studio** | Framework-driven copywriting: **AIDA** (Attention, Interest, Desire, Action), **PAS** (Problem, Agitate, Solution), and 3-column **TikTok / Reels Video Ad Scripts**. |
| **📧 Email & Newsletter Engine** | 3-Part Cold Email Outreach Sequences, Product Launch announcements, and Weekly Newsletter issues with high-open-rate subject line A/B testers. |
| **🖼️ Vision-to-Copy Multimodal** | Upload product imagery, packaging, or brand graphics. Gemini Vision inspects visual aesthetics and crafts complete e-commerce listings, Instagram drops, and ad headlines. |
| **🔍 Copy Refiner & SEO Polish** | Paste any draft text and audit/refine for punchiness, direct response urgency, narrative storytelling, or SEO keyword density. |

---

## 🚀 Quick Start Guide

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Your Gemini API Key (Optional)
Create a `.env` file from the provided `.env.example`:
```bash
cp .env.example .env
```
Add your Google AI Studio API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
> *Note: You can also enter or update your API key directly inside the Streamlit app sidebar at runtime, or use the interactive Demo Mode.*

### 3. Run the Streamlit Application
```bash
streamlit run app.py
```

---

## 📂 Project Architecture

```
codelab/
├── app.py              # Main Streamlit application with navigation, tabs, and UI cards
├── gemini_service.py   # Modern Google GenAI client, streaming handlers, vision & demo fallback
├── prompts.py          # Curated, conversion-focused prompt engineering templates
├── utils.py            # Custom CSS styling, reading time metrics, badges, and export helpers
├── test_app.py         # Automated unit test suite
├── requirements.txt    # Application dependencies
├── .env.example        # Environment variable template
└── README.md           # Documentation
```

---

## ⚙️ Model Support & Configuration
- **Supported Models**: `gemini-2.5-flash`, `gemini-2.5-pro`, `gemini-1.5-flash`, `gemini-1.5-pro`, `gemini-2.0-flash-exp`
- **Dynamic Hyperparameters**: Temperature creativity tuning, Max token length control, Brand Voice Tone customization, and Target Audience Persona presets.
- **Export Options**: 1-click Download as Markdown (`.md`), Plain Text (`.txt`), and JSON (`.json`).

---

## 🧪 Running Automated Tests
```bash
python test_app.py
```
