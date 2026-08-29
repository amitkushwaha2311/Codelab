"""
AI Content & Marketing Studio
Powered by Google Gemini & Streamlit.
"""

import streamlit as st
from PIL import Image
import prompts
from gemini_service import GeminiService
from utils import (
    TONE_PRESETS,
    AUDIENCE_PRESETS,
    GEMINI_MODELS,
    load_custom_css,
    calculate_stats,
    render_metric_cards,
    render_export_buttons
)

# 1. Page Configuration
st.set_page_config(
    page_title="AI Content & Marketing Studio | Powered by Gemini",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject Custom CSS
load_custom_css()

# 3. Sidebar: Configuration & Brand Persona
with st.sidebar:
    st.markdown("### ⚙️ Engine Settings")
    
    # API Key Input
    api_key_input = st.text_input(
        "Gemini API Key",
        type="password",
        help="Enter your Google AI Studio API key. Leave blank to run in interactive Demo Mode.",
        placeholder="AIzaSy..."
    )
    
    # Status Indicator
    if api_key_input:
        st.markdown('<span class="badge-pill badge-pill-green">🟢 Live Gemini API Connected</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="badge-pill">🟡 Interactive Demo Mode</span>', unsafe_allow_html=True)
        st.caption("Get a free API key at [aistudio.google.com](https://aistudio.google.com/app/apikey)")

    st.markdown("---")
    st.markdown("### 🤖 Model & Hyperparameters")
    
    selected_model = st.selectbox("Gemini Model", GEMINI_MODELS, index=0)
    
    temperature = st.slider(
        "Creativity (Temperature)",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.05,
        help="Higher values make output more creative and diverse; lower values make it more focused and deterministic."
    )
    
    max_tokens = st.slider(
        "Max Output Tokens",
        min_value=512,
        max_value=8192,
        value=4096,
        step=256
    )

    st.markdown("---")
    st.markdown("### 🎭 Global Brand Persona")
    
    # Tone Selection
    tone_choice = st.selectbox("Brand Tone / Voice", TONE_PRESETS, index=0)
    if "Custom" in tone_choice:
        brand_tone = st.text_input("Specify Custom Tone", value="Bold, witty, and deeply empathetic")
    else:
        brand_tone = tone_choice

    # Audience Selection
    audience_choice = st.selectbox("Target Audience", AUDIENCE_PRESETS, index=0)
    if "Custom" in audience_choice:
        target_audience = st.text_input("Specify Custom Audience", value="Tech-savvy founders and CMOs")
    else:
        target_audience = audience_choice

    st.markdown("---")
    if st.button("🧹 Clear Output Cache"):
        for key in list(st.session_state.keys()):
            if key.startswith("output_"):
                del st.session_state[key]
        st.success("Output cache cleared!")
        st.rerun()

# 4. Initialize Gemini Service
gemini_service = GeminiService(api_key=api_key_input)

# 5. Main Hero Banner
st.markdown("""
<div class="hero-banner">
    <div class="hero-title">✨ Gemini AI Content & Marketing Studio</div>
    <div class="hero-subtitle">
        Accelerate your marketing pipeline with cutting-edge Google Gemini intelligence. Generate high-ranking SEO articles, viral multi-channel social campaigns, high-converting ad frameworks, cold email sequences, and multimodal vision marketing assets in seconds.
    </div>
    <div style="margin-top: 1rem;">
        <span class="badge-pill">⚡ Gemini 2.5 / 1.5 Powered</span>
        <span class="badge-pill badge-pill-purple">📝 SEO & Blog Engine</span>
        <span class="badge-pill">📱 Social Media Suite</span>
        <span class="badge-pill badge-pill-green">🎯 Ad Frameworks (AIDA/PAS)</span>
        <span class="badge-pill">🖼️ Vision-to-Copy Multimodal</span>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. Main Feature Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📝 SEO Blog & Articles",
    "📱 Social Media Suite",
    "🎯 Ad Copy & Campaigns",
    "📧 Email & Newsletters",
    "🖼️ Vision-to-Copy Studio",
    "🔍 Copy Refiner & SEO Audit"
])


# ==========================================
# TAB 1: SEO Blog & Long-Form Articles
# ==========================================
with tab1:
    st.subheader("📝 SEO Long-Form Article & Blog Generator")
    st.caption("Craft ranking-ready, highly engaging blog posts with comprehensive SEO metadata, structured headings, and FAQs.")
    
    col_in1, col_in2 = st.columns([2, 1])
    with col_in1:
        blog_topic = st.text_input(
            "Article Topic / Title Idea *",
            value="How Generative AI is Transforming E-Commerce in 2026",
            placeholder="e.g. 10 Essential Productivity Hacks for Remote Engineering Teams"
        )
        blog_keywords = st.text_input(
            "Target SEO Keywords (comma separated)",
            value="generative AI, ecommerce personalization, AI shopping assistant, retail automation",
            placeholder="e.g. productivity hacks, remote work tips, engineering workflow"
        )
    with col_in2:
        blog_word_count = st.slider("Target Word Count", min_value=500, max_value=3000, value=1200, step=100)
        include_faqs = st.checkbox("Include Schema-Ready FAQs Section", value=True)
        include_takeaways = st.checkbox("Include Key Takeaways Box", value=True)

    if st.button("🚀 Generate SEO Article", key="btn_blog"):
        if not blog_topic.strip():
            st.warning("Please enter an article topic to proceed.")
        else:
            takeaway_instruction = "- **Key Takeaways Box**: 4-5 bullet points highlighting the most important insights." if include_takeaways else ""
            faq_instruction = "- **Frequently Asked Questions (FAQs)**: 3-4 commonly asked questions with clear, concise answers." if include_faqs else ""
            
            prompt = prompts.BLOG_PROMPT_TEMPLATE.format(
                topic=blog_topic,
                audience=target_audience,
                tone=brand_tone,
                keywords=blog_keywords,
                word_count=blog_word_count,
                include_faqs="Yes" if include_faqs else "No",
                include_takeaways="Yes" if include_takeaways else "No",
                takeaway_section_instruction=takeaway_instruction,
                faq_section_instruction=faq_instruction
            )
            
            st.markdown("### 📄 Generated Article Output")
            output_box = st.empty()
            full_response = ""
            
            with st.spinner("Gemini is crafting your high-ranking SEO article..."):
                for chunk in gemini_service.generate_text_stream(
                    prompt=prompt,
                    system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                    model_name=selected_model,
                    temperature=temperature,
                    max_output_tokens=max_tokens
                ):
                    full_response += chunk
                    output_box.markdown(full_response + "▌")
                output_box.markdown(full_response)
                st.session_state["output_blog"] = full_response

    if "output_blog" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_blog"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_blog"], filename_prefix="seo_blog_article")


# ==========================================
# TAB 2: Social Media Multi-Channel Suite
# ==========================================
with tab2:
    st.subheader("📱 Multi-Platform Social Media Studio")
    st.caption("Generate platform-optimized social content engineered for high reach, clicks, and engagement.")
    
    col_s1, col_s2 = st.columns([1, 2])
    with col_s1:
        social_platform = st.selectbox(
            "Select Social Platform",
            ["LinkedIn", "Twitter / X Thread", "Instagram / Threads", "YouTube Video Package"],
            index=0
        )
        social_goal = st.text_input(
            "Core Message / Goal",
            value="Showcase 3 actionable tips on building AI apps with Gemini",
            placeholder="e.g. Announce our Series A funding round"
        )
        social_cta = st.text_input(
            "Call to Action (CTA)",
            value="Comment 'GEMINI' to get our free starter kit & workflow guide",
            placeholder="e.g. Link in bio to join the waitlist"
        )
    with col_s2:
        social_topic = st.text_area(
            "Topic / Insight / Context *",
            value="Why traditional marketing playbooks are obsolete in the age of generative AI, and how small teams are outperforming large agencies using autonomous AI workflows.",
            height=130
        )

    if st.button(f"🚀 Generate {social_platform} Post", key="btn_social"):
        if not social_topic.strip():
            st.warning("Please provide a topic or context.")
        else:
            template = prompts.SOCIAL_MEDIA_TEMPLATES[social_platform]
            prompt = template.format(
                topic=social_topic,
                audience=target_audience,
                tone=brand_tone,
                goal=social_goal,
                cta=social_cta
            )
            
            st.markdown(f"### 📱 Generated {social_platform} Content")
            output_box = st.empty()
            full_response = ""
            
            with st.spinner(f"Generating optimized {social_platform} post with Gemini..."):
                for chunk in gemini_service.generate_text_stream(
                    prompt=prompt,
                    system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                    model_name=selected_model,
                    temperature=temperature,
                    max_output_tokens=max_tokens
                ):
                    full_response += chunk
                    output_box.markdown(full_response + "▌")
                output_box.markdown(full_response)
                st.session_state["output_social"] = full_response

    if "output_social" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_social"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_social"], filename_prefix=f"social_{social_platform.lower().replace(' ', '_')}")


# ==========================================
# TAB 3: Ad Copy & Campaigns
# ==========================================
with tab3:
    st.subheader("🎯 High-Converting Ad Copy & Campaign Studio")
    st.caption("Leverage proven psychological frameworks (AIDA, PAS, BAB) to craft high-ROI ad campaigns across Meta, Google, and TikTok.")
    
    col_ad1, col_ad2 = st.columns([1, 2])
    with col_ad1:
        ad_framework = st.selectbox(
            "Ad Copywriting Framework",
            ["AIDA Framework", "PAS Framework", "TikTok / Reels Video Ad Script"],
            index=0
        )
        ad_product = st.text_input(
            "Product / Service Name *",
            value="OmniFlow AI - Automated Marketing OS",
            placeholder="e.g. Aura Smart Sleep Ring"
        )
        ad_offer = st.text_input(
            "Special Offer / Guarantee",
            value="Get 50% off first 3 months + 14-day risk-free trial",
            placeholder="e.g. Free shipping + 30-day money-back guarantee"
        )
    with col_ad2:
        ad_benefit = st.text_area(
            "Core Benefit & Unique Selling Proposition (USP)",
            value="Automate 80% of your marketing workflow from SEO blog posts to ad variations with a single click, saving 15+ hours weekly.",
            height=85
        )
        ad_pain_point = st.text_input(
            "Key Customer Pain Point / Frustration",
            value="Wasting hours on manual copywriting and struggling to produce consistent, high-converting ad variants.",
            placeholder="e.g. Overwhelmed by endless content demands"
        )

    if st.button(f"🚀 Generate {ad_framework} Copy", key="btn_ad"):
        if not ad_product.strip():
            st.warning("Please provide a product/service name.")
        else:
            template = prompts.AD_COPY_TEMPLATES[ad_framework]
            prompt = template.format(
                product=ad_product,
                audience=target_audience,
                benefit=ad_benefit,
                pain_point=ad_pain_point,
                tone=brand_tone,
                offer=ad_offer
            )
            
            st.markdown(f"### 🎯 Generated Ad Campaign ({ad_framework})")
            output_box = st.empty()
            full_response = ""
            
            with st.spinner(f"Engineering {ad_framework} copy with Gemini..."):
                for chunk in gemini_service.generate_text_stream(
                    prompt=prompt,
                    system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                    model_name=selected_model,
                    temperature=temperature,
                    max_output_tokens=max_tokens
                ):
                    full_response += chunk
                    output_box.markdown(full_response + "▌")
                output_box.markdown(full_response)
                st.session_state["output_ad"] = full_response

    if "output_ad" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_ad"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_ad"], filename_prefix=f"ad_copy_{ad_framework.lower()[:4]}")


# ==========================================
# TAB 4: Email Marketing & Newsletters
# ==========================================
with tab4:
    st.subheader("📧 Email Marketing & Newsletter Engine")
    st.caption("Write high-open-rate cold outreach sequences, viral newsletters, and product launch drip emails.")
    
    col_e1, col_e2 = st.columns([1, 2])
    with col_e1:
        email_type = st.selectbox(
            "Email Sequence Type",
            ["Cold Outreach Sequence", "Product Launch & Announcement", "Weekly Newsletter Issue"],
            index=0
        )
        email_product = st.text_input(
            "Product / Service / Newsletter Name",
            value="GrowthPulse AI Marketing Suite",
            placeholder="e.g. FinTech Weekly Digest"
        )
        email_offer = st.text_input(
            "Offer / CTA / Value Hook",
            value="15-minute live audit to uncover 3 quick conversion wins for your brand",
            placeholder="e.g. Exclusive early-access beta invite"
        )
    with col_e2:
        email_topic = st.text_area(
            "Main Topic / Transformation / Value Proposition",
            value="Helping B2B SaaS teams scale organic customer acquisition by 300% without hiring an expensive agency.",
            height=130
        )

    if st.button(f"🚀 Generate {email_type}", key="btn_email"):
        if not email_topic.strip():
            st.warning("Please provide a topic or value proposition.")
        else:
            template = prompts.EMAIL_MARKETING_TEMPLATES[email_type]
            prompt = template.format(
                audience=target_audience,
                product=email_product,
                offer=email_offer,
                benefit=email_topic,
                topic=email_topic,
                tone=brand_tone
            )
            
            st.markdown(f"### 📧 Generated Email Package ({email_type})")
            output_box = st.empty()
            full_response = ""
            
            with st.spinner(f"Writing {email_type} with Gemini..."):
                for chunk in gemini_service.generate_text_stream(
                    prompt=prompt,
                    system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                    model_name=selected_model,
                    temperature=temperature,
                    max_output_tokens=max_tokens
                ):
                    full_response += chunk
                    output_box.markdown(full_response + "▌")
                output_box.markdown(full_response)
                st.session_state["output_email"] = full_response

    if "output_email" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_email"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_email"], filename_prefix="email_campaign")


# ==========================================
# TAB 5: Vision-to-Copy Multimodal Studio
# ==========================================
with tab5:
    st.subheader("🖼️ Vision-to-Copy Multimodal Studio")
    st.caption("Upload product images, brand collateral, or flyers. Gemini Vision analyzes the visual aesthetic and crafts complete promotional copy.")
    
    col_v1, col_v2 = st.columns([1, 1])
    with col_v1:
        uploaded_image_file = st.file_uploader(
            "Upload Product / Brand Image (PNG, JPG, WEBP)",
            type=["png", "jpg", "jpeg", "webp"]
        )
        extra_notes = st.text_area(
            "Additional Product Notes or Target Features (Optional)",
            value="Targeting urban professionals who value minimalist design and sustainable materials.",
            height=100
        )
        btn_vision = st.button("🚀 Analyze & Generate Marketing Kit", key="btn_vision")

    with col_v2:
        if uploaded_image_file is not None:
            image = Image.open(uploaded_image_file)
            st.image(image, caption="Uploaded Visual Asset", use_container_width=True)
        else:
            st.info("💡 Upload an image on the left to see visual preview and generate multimodal marketing copy.")

    if btn_vision:
        if uploaded_image_file is None:
            st.warning("Please upload an image first to run multimodal analysis.")
        else:
            prompt = prompts.VISION_TO_COPY_PROMPT.format(
                tone=brand_tone,
                audience=target_audience,
                extra_notes=extra_notes
            )
            
            st.markdown("### 🖼️ Multimodal Vision Analysis & Marketing Kit")
            output_box = st.empty()
            full_response = ""
            
            with st.spinner("Gemini Multimodal Vision is analyzing your visual asset..."):
                for chunk in gemini_service.generate_multimodal_stream(
                    image=image,
                    prompt=prompt,
                    system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                    model_name=selected_model,
                    temperature=temperature
                ):
                    full_response += chunk
                    output_box.markdown(full_response + "▌")
                output_box.markdown(full_response)
                st.session_state["output_vision"] = full_response

    if "output_vision" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_vision"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_vision"], filename_prefix="multimodal_marketing_kit")


# ==========================================
# TAB 6: Copy Refiner & SEO Audit
# ==========================================
with tab6:
    st.subheader("🔍 Copy Refiner & Content Polish Studio")
    st.caption("Paste any existing draft to elevate engagement, improve readability score, inject urgency, or optimize keyword density.")
    
    col_r1, col_r2 = st.columns([1, 1])
    with col_r1:
        draft_text = st.text_area(
            "Paste Original Copy / Draft Text *",
            value="We build software that helps companies write content faster. It uses AI to generate text for social media and emails. Many teams use it and like the results. Try it today to save time.",
            height=180
        )
        refine_goal = st.selectbox(
            "Refinement Goal",
            [
                "Make it punchier, bolder, and high-converting (Direct Response)",
                "Optimize for SEO keyword placement & search intent",
                "Convert into an engaging storytelling / narrative tone",
                "Make concise & eliminate corporate jargon",
                "Inject urgency, scarcity, and emotional hooks"
            ],
            index=0
        )
        btn_refine = st.button("🚀 Polish & Refine Copy", key="btn_refine")

    with col_r2:
        if "output_refine" in st.session_state:
            st.markdown("### ✨ Polished & Refined Result")
            st.markdown(st.session_state["output_refine"])
        else:
            st.info("💡 Click 'Polish & Refine Copy' to see the transformed version with senior copy audit commentary.")

    if btn_refine:
        if not draft_text.strip():
            st.warning("Please paste some text to refine.")
        else:
            prompt = prompts.REFINER_PROMPT.format(
                original_text=draft_text,
                refine_goal=refine_goal,
                audience=target_audience,
                tone=brand_tone
            )
            
            with col_r2:
                st.markdown("### ✨ Polished & Refined Result")
                output_box = st.empty()
                full_response = ""
                
                with st.spinner("Polishing and optimizing your copy..."):
                    for chunk in gemini_service.generate_text_stream(
                        prompt=prompt,
                        system_instruction=prompts.SYSTEM_INSTRUCTION_BASE,
                        model_name=selected_model,
                        temperature=temperature,
                        max_output_tokens=max_tokens
                    ):
                        full_response += chunk
                        output_box.markdown(full_response + "▌")
                    output_box.markdown(full_response)
                    st.session_state["output_refine"] = full_response

    if "output_refine" in st.session_state:
        st.markdown("---")
        stats = calculate_stats(st.session_state["output_refine"])
        render_metric_cards(stats)
        st.markdown("<br>", unsafe_allow_html=True)
        render_export_buttons(st.session_state["output_refine"], filename_prefix="refined_copy")


# 7. Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748B; font-size: 0.85rem; padding: 1.5rem 0;">
    Built with <strong>Google Gemini GenAI</strong> & <strong>Streamlit</strong> &bull; Fast, Multimodal, Production-Grade Content Engineering
</div>
""", unsafe_allow_html=True)
