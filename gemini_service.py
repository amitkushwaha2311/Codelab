"""
Gemini Service Module for Google GenAI integration.
Uses official modern google-genai SDK (v1/v2) with robust fallback mechanisms.
Supports streaming, multimodal vision, temperature/parameter tuning, and demo fallback mode.
"""

import os
import time
import warnings
from typing import Generator, Optional
from PIL import Image
from dotenv import load_dotenv

# Suppress deprecation warnings
warnings.filterwarnings("ignore", category=FutureWarning)

load_dotenv()

# Priority 1: Modern google-genai SDK
GENAI_MODERN_AVAILABLE = False
try:
    from google import genai
    from google.genai import types
    GENAI_MODERN_AVAILABLE = True
except Exception:
    genai = None
    types = None

# Priority 2: Fallback google.generativeai
GENAI_LEGACY_AVAILABLE = False
if not GENAI_MODERN_AVAILABLE:
    try:
        import google.generativeai as legacy_genai
        GENAI_LEGACY_AVAILABLE = True
    except Exception:
        legacy_genai = None


class GeminiService:
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the Gemini client with API Key from parameter or environment."""
        self.api_key = (api_key or os.getenv("GEMINI_API_KEY", "")).strip()
        self.is_configured = bool(self.api_key and len(self.api_key) > 5)
        self.client = None
        
        if self.is_configured:
            if GENAI_MODERN_AVAILABLE:
                try:
                    self.client = genai.Client(api_key=self.api_key)
                except Exception as e:
                    print(f"Error initializing modern genai.Client: {e}")
                    self.client = None
            elif GENAI_LEGACY_AVAILABLE:
                try:
                    legacy_genai.configure(api_key=self.api_key)
                except Exception as e:
                    print(f"Error initializing legacy_genai: {e}")

    def generate_text_stream(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        model_name: str = "gemini-2.5-flash",
        temperature: float = 0.7,
        top_p: float = 0.95,
        top_k: int = 40,
        max_output_tokens: int = 4096
    ) -> Generator[str, None, None]:
        """Stream text output from Gemini model or simulate output in demo mode."""
        if not self.is_configured:
            # High-quality simulated streaming for interactive demo mode
            sample_response = self._get_mock_response(prompt)
            for word in sample_response.split(" "):
                yield word + " "
                time.sleep(0.015)
            return

        try:
            if self.client and GENAI_MODERN_AVAILABLE:
                # Modern SDK call
                config = types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=temperature,
                    top_p=top_p,
                    top_k=top_k,
                    max_output_tokens=max_output_tokens
                )
                response = self.client.models.generate_content_stream(
                    model=model_name,
                    contents=prompt,
                    config=config
                )
                for chunk in response:
                    if chunk.text:
                        yield chunk.text
            elif GENAI_LEGACY_AVAILABLE:
                # Legacy SDK fallback
                valid_model = model_name if not model_name.startswith("gemini-2.5") else "gemini-1.5-flash"
                generation_config = legacy_genai.types.GenerationConfig(
                    temperature=temperature,
                    top_p=top_p,
                    top_k=top_k,
                    max_output_tokens=max_output_tokens,
                )
                model = legacy_genai.GenerativeModel(
                    model_name=valid_model,
                    system_instruction=system_instruction,
                    generation_config=generation_config
                )
                response = model.generate_content(prompt, stream=True)
                for chunk in response:
                    if chunk.text:
                        yield chunk.text
            else:
                yield "⚠️ Gemini SDK is not available in the current environment."
        except Exception as e:
            yield f"\n\n❌ **API Error Encountered:** {str(e)}\n\n*Please verify your Gemini API Key in the sidebar.*"

    def generate_multimodal_stream(
        self,
        image: Image.Image,
        prompt: str,
        system_instruction: Optional[str] = None,
        model_name: str = "gemini-2.5-flash",
        temperature: float = 0.7
    ) -> Generator[str, None, None]:
        """Stream multimodal image analysis output from Gemini."""
        if not self.is_configured:
            sample_response = (
                "## 🎨 Visual Image Analysis & Marketing Kit (Demo Mode)\n\n"
                "**1. Visual Breakdown:**\n"
                "- **Subject:** Modern brand asset with clean composition and vibrant lighting.\n"
                "- **Color Palette:** Rich purples, deep indigos, and electric pink accents.\n"
                "- **Aesthetic Vibe:** Futuristic, high-tech, premium minimalism.\n\n"
                "**2. E-Commerce Product Listing Copy:**\n"
                "### Next-Gen Precision Engineering\n"
                "Experience the convergence of unmatched craft and cutting-edge design. Built for those who demand excellence in every detail.\n\n"
                "**Key Highlights:**\n"
                "- ⚡ Ergonomic ultra-sleek form factor\n"
                "- 🛡️ Premium aerospace-grade materials\n"
                "- 🌟 Engineered for high-performance productivity\n\n"
                "**3. Social Media Launch (Instagram/Threads):**\n"
                "✨ Redefining modern standards. Built to elevate how you create, perform, and inspire.\n"
                "Tap the link in bio to explore the launch drop.\n\n"
                "#Innovation #ProductDesign #TechLifestyle #NextLevel #DesignMatters #PremiumTech\n\n"
                "*(Note: Enter a valid Gemini API Key in the sidebar to run live vision analysis on your uploaded images)*"
            )
            for word in sample_response.split(" "):
                yield word + " "
                time.sleep(0.015)
            return

        try:
            if self.client and GENAI_MODERN_AVAILABLE:
                config = types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=temperature
                )
                response = self.client.models.generate_content_stream(
                    model=model_name,
                    contents=[prompt, image],
                    config=config
                )
                for chunk in response:
                    if chunk.text:
                        yield chunk.text
            elif GENAI_LEGACY_AVAILABLE:
                vision_model_name = "gemini-1.5-flash"
                model = legacy_genai.GenerativeModel(
                    model_name=vision_model_name,
                    system_instruction=system_instruction
                )
                response = model.generate_content([prompt, image], stream=True)
                for chunk in response:
                    if chunk.text:
                        yield chunk.text
        except Exception as e:
            yield f"\n\n❌ **Multimodal Vision Error:** {str(e)}\n\n*Please verify your Gemini API Key.*"

    def _get_mock_response(self, prompt: str) -> str:
        """Provide a polished mock response when in Demo Mode."""
        return (
            "## 🚀 Generated Content Preview (Demo Mode)\n\n"
            "> **💡 Tip:** To generate real-time AI responses using live Google Gemini models, enter your Gemini API Key in the sidebar!\n\n"
            "### 🌟 Executive Overview & Key Insights\n"
            "In today's fast-evolving digital ecosystem, creating high-impact, audience-first content requires a perfect blend of data-driven strategy and emotional storytelling. "
            "Whether you are looking to drive organic search traffic, scale conversion rates on paid ads, or build authentic engagement on social media, clarity and consistency are your greatest competitive advantages.\n\n"
            "### 🎯 Strategic Pillars\n"
            "1. **Audience-Centric Messaging:** Address exact pain points with empathy and proven solutions.\n"
            "2. **Hook-First Copywriting:** Capture the first 3 seconds of attention across every digital touchpoint.\n"
            "3. **Clear Call to Action:** Guide prospects toward a single, high-value conversion step.\n\n"
            "### 📈 Actionable Next Steps\n"
            "- Conduct rapid A/B testing on headlines and creative angles.\n"
            "- Optimize long-tail keyword placement across headers (H2/H3).\n"
            "- Repurpose long-form assets into bite-sized social threads and short-form video scripts.\n\n"
            "---\n*Generated with Google Gemini & Streamlit Studio*"
        )
