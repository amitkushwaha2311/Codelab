"""
Automated unit test suite for AI Content & Marketing Studio.
"""

from PIL import Image
import prompts
from gemini_service import GeminiService
from utils import calculate_stats, TONE_PRESETS, AUDIENCE_PRESETS, GEMINI_MODELS

def test_imports_and_constants():
    print("Testing imports and presets...")
    assert len(TONE_PRESETS) > 0, "Tone presets should not be empty"
    assert len(AUDIENCE_PRESETS) > 0, "Audience presets should not be empty"
    assert len(GEMINI_MODELS) > 0, "Gemini models should not be empty"
    print("[PASS] Imports and presets verified.")

def test_stats_calculator():
    print("Testing stats calculation...")
    sample_text = "This is a quick test of the AI Content & Marketing Studio stats calculation module."
    stats = calculate_stats(sample_text)
    assert stats["words"] == 14, f"Expected 14 words, got {stats['words']}"
    assert stats["chars"] > 0, "Character count should be positive"
    assert stats["estimated_tokens"] > 0, "Estimated tokens should be positive"
    print(f"[PASS] Stats calculated accurately: {stats}")

def test_prompt_formatting():
    print("Testing prompt template formatting...")
    blog_prompt = prompts.BLOG_PROMPT_TEMPLATE.format(
        topic="AI Marketing",
        audience="Marketers",
        tone="Professional",
        keywords="ai, marketing",
        word_count=1000,
        include_faqs="Yes",
        include_takeaways="Yes",
        takeaway_section_instruction="- Key takeaways",
        faq_section_instruction="- FAQ section"
    )
    assert "AI Marketing" in blog_prompt
    assert "Marketers" in blog_prompt
    
    social_prompt = prompts.SOCIAL_MEDIA_TEMPLATES["LinkedIn"].format(
        topic="GenAI growth",
        audience="Founders",
        tone="Inspiring",
        goal="Lead gen",
        cta="Comment below"
    )
    assert "GenAI growth" in social_prompt
    
    ad_prompt = prompts.AD_COPY_TEMPLATES["AIDA Framework"].format(
        product="AI OS",
        audience="SaaS",
        benefit="Automate ads",
        tone="Bold",
        offer="50% off",
        pain_point="Wasted time"
    )
    assert "AI OS" in ad_prompt
    print("[PASS] All prompt templates formatted correctly.")

def test_gemini_service_demo_mode():
    print("Testing GeminiService in Demo / Mock fallback mode...")
    service = GeminiService(api_key="")
    assert not service.is_configured, "Service should identify as demo mode when API key is empty"
    
    chunks = list(service.generate_text_stream(prompt="Test prompt"))
    output = "".join(chunks)
    assert len(output) > 20, "Demo output stream should return content"
    print(f"[PASS] GeminiService stream test passed (generated {len(output)} chars in demo mode).")
    
    # Test multimodal demo stream
    dummy_img = Image.new("RGB", (100, 100), color="blue")
    vision_chunks = list(service.generate_multimodal_stream(image=dummy_img, prompt="Analyze image"))
    vision_output = "".join(vision_chunks)
    assert len(vision_output) > 20, "Vision demo stream should return content"
    print("[PASS] GeminiService multimodal stream test passed.")

if __name__ == "__main__":
    print("=== Running AI Content & Marketing Studio Test Suite ===")
    test_imports_and_constants()
    test_stats_calculator()
    test_prompt_formatting()
    test_gemini_service_demo_mode()
    print("ALL TESTS PASSED SUCCESSFULLY!")
