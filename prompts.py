"""
Curated Prompt Templates and System Instructions for AI Content & Marketing Studio.
Expertly engineered for high-conversion marketing, SEO rankings, and engaging social content.
"""

SYSTEM_INSTRUCTION_BASE = """You are an elite, world-class Marketing Strategist, Copywriter, and Content Architect.
Your goal is to produce engaging, persuasive, high-converting, and SEO-optimized content that resonates deeply with target audiences.
Follow all user specifications regarding tone, audience persona, keywords, and format strictly.
Use clean Markdown formatting, structured headers, bullet points, callout blocks, and punchy copywriting principles (AIDA, PAS, storytelling).
Avoid generic corporate fluff; always provide actionable value, compelling hooks, and clear calls to action.
"""

BLOG_PROMPT_TEMPLATE = """Generate a comprehensive, publication-ready, SEO-optimized blog article based on the following specifications:

**Topic / Title Idea:** {topic}
**Target Audience:** {audience}
**Brand Tone / Style:** {tone}
**Primary Focus Keywords:** {keywords}
**Target Word Count:** {word_count} words
**Include FAQs:** {include_faqs}
**Include Key Takeaways Callout:** {include_takeaways}

Please format the article with the following complete structure:

1. **SEO Metadata Header**:
   - **Recommended Title Tag** (under 60 chars, compelling)
   - **Meta Description** (150-160 chars, includes primary keyword and strong CTA)
   - **Recommended URL Slug**
   - **Secondary & LSI Keywords**
   - **Estimated Reading Time**

2. **Article Content**:
   - Catchy **H1 Title**
   - **Introduction**: Compelling hook, problem framing, and promise of value
   {takeaway_section_instruction}
   - **Main Body**: In-depth sections with **H2** and **H3** subheadings, bullet points, real-world examples, and data-backed insights
   - **Actionable Steps / Best Practices**
   {faq_section_instruction}
   - **Conclusion & Call-to-Action (CTA)**: Inspiring wrap-up with a clear next step for readers.

Ensure natural keyword placement without keyword stuffing.
"""

SOCIAL_MEDIA_TEMPLATES = {
    "LinkedIn": """Create a high-performing LinkedIn thought leadership post based on:
**Topic / Insight:** {topic}
**Target Audience:** {audience}
**Tone:** {tone}
**Key Takeaway / Goal:** {goal}
**Call to Action:** {cta}

Requirements:
- **Scroll-Stopping Hook**: First 2 lines must grab attention before the "see more" fold.
- **Scannable Formatting**: Use short sentences, single-line breaks, and bullet points.
- **Relatable Story / Data / Insight**: Provide actionable value or an authentic perspective.
- **Engagement Question / CTA**: Ask an open-ended question to spark comments.
- **Hashtags**: 3 to 5 relevant, high-traffic LinkedIn hashtags at the bottom.
""",

    "Twitter / X Thread": """Create an engaging, viral-ready Twitter / X Thread (5 to 8 tweets) on:
**Topic:** {topic}
**Target Audience:** {audience}
**Tone:** {tone}
**Core Message:** {goal}
**Call to Action:** {cta}

Format as:
Tweet 1 (The Hook): A bold statement, surprising stat, or counter-intuitive insight with high curiosity. End with 🧵👇
Tweet 2-N (The Meat): Clear, punchy breakdowns. One idea per tweet. Use bullet points and emoji formatting.
Final Tweet (The CTA): Summary takeaway + clear call to action (Retweet, reply, link, or follow).
""",

    "Instagram / Threads": """Craft an engaging Instagram & Threads post caption for:
**Topic / Visual Concept:** {topic}
**Target Audience:** {audience}
**Tone:** {tone}
**Key Message:** {goal}
**Call to Action:** {cta}

Requirements:
- **Hook**: Punchy opening line.
- **Story / Body**: Value-packed, conversational text with tasteful emoji placement.
- **Clear CTA**: e.g., "Save this for later", "Share with a friend", "Drop a comment below".
- **Hashtag Suite**:
  - 3 Industry/Niche Hashtags
  - 3 Broad Reach Hashtags
  - 2 Community/Topic Hashtags
""",

    "YouTube Video Package": """Generate a complete YouTube Video Concept & Script Package for:
**Video Topic:** {topic}
**Target Audience:** {audience}
**Tone:** {tone}
**Goal:** {goal}

Provide:
1. **3 High-CTR Video Titles** (incorporating curiosity gaps, power words, and SEO keywords)
2. **Thumbnail Concept Ideas** (Visual description + Bold text overlay suggestion)
3. **The 30-Second Hook Script** (Hook -> Problem -> Retention promise)
4. **Video Structure & Timestamps** (Intro, Point 1, Point 2, Point 3, Climax/Summary, Outro)
5. **Full SEO Video Description** (Optimized 200 words with timestamp placeholders and hashtags)
"""
}

AD_COPY_TEMPLATES = {
    "AIDA Framework": """Write high-converting ad copy using the **AIDA Framework (Attention, Interest, Desire, Action)**:
**Product / Service:** {product}
**Target Audience:** {audience}
**Core Benefit / USP:** {benefit}
**Tone:** {tone}
**Offer / CTA:** {offer}

Generate:
- **Attention (The Hook)**: 3 headline options that stop the scroll.
- **Interest**: Fascinating facts, relatable struggle, or compelling context.
- **Desire**: Vivid description of the transformation, emotional payoff, and features.
- **Action**: Direct, urgent Call to Action with the offer.
- **3 Micro-Ad Variations** (Short-form variations for Facebook/Instagram ads).
""",

    "PAS Framework": """Write persuasive ad copy using the **PAS Framework (Problem, Agitate, Solution)**:
**Product / Service:** {product}
**Target Audience:** {audience}
**Pain Point:** {pain_point}
**Solution Provided:** {benefit}
**Tone:** {tone}
**Offer / CTA:** {offer}

Generate:
- **Problem**: Pinpoint the exact frustration the customer is facing.
- **Agitate**: Intensify the cost of inaction and emotional friction.
- **Solution**: Introduce the product as the ultimate relief and transformation.
- **Call to Action**: Irresistible next step.
- **Google Search Ad Assets**: 5 Headlines (under 30 chars each) + 2 Descriptions (under 90 chars each).
""",

    "TikTok / Reels Video Ad Script": """Create a dynamic 30-45 second TikTok / Instagram Reels Video Ad Script:
**Product / Service:** {product}
**Target Audience:** {audience}
**Main Hook / Angle:** {benefit}
**Tone:** {tone}
**Offer / CTA:** {offer}

Structure in a 3-column table:
| Time (Seconds) | Visual Scene & Action | Audio / Voiceover Script | On-Screen Text Overlay |
Include 3 alternative opening visual hooks (first 3 seconds).
"""
}

EMAIL_MARKETING_TEMPLATES = {
    "Cold Outreach Sequence": """Create a 3-part Cold Email Outreach Sequence:
**Target Prospect / Role:** {audience}
**Our Product / Service:** {product}
**Value Proposition / Offer:** {offer}
**Tone:** {tone}

For each email (Email 1: Initial Hook, Email 2: Social Proof / Value Add, Email 3: Quick Breakup / Direct Ask), provide:
- **3 Subject Line Options** (Short, curiosity-driven, personalized)
- **Email Body** (Under 120 words, conversational, clear low-friction CTA)
""",

    "Product Launch & Announcement": """Draft a high-impact Product Launch Announcement Email:
**Product Name & Description:** {product}
**Target Audience:** {audience}
**Key Features & Transformation:** {benefit}
**Launch Offer / Bonus:** {offer}
**Tone:** {tone}

Provide:
- **5 High-Open-Rate Subject Lines** (Urgency, Curiosity, Benefit)
- **Preheader Text** (Snippet preview)
- **Complete Email Body**:
  - Exciting greeting & announcement
  - The "Why We Built This" story
  - Core Benefits & Feature Highlights
  - Special Launch Pricing & Guarantee
  - Prominent Call to Action button text
  - P.S. note driving urgency
""",

    "Weekly Newsletter Issue": """Write an engaging, value-packed Weekly Newsletter Issue:
**Newsletter Theme / Topic:** {topic}
**Target Subscribers:** {audience}
**Main Insight / Lesson:** {benefit}
**Featured Resource / Product:** {product}
**Tone:** {tone}

Structure:
- **Subject Lines & Preheader**
- **Personal Opener / Industry Commentary**
- **Deep-Dive Section (The Core Insight)**
- **Actionable Takeaways / Quick Tips (3 Bullet points)**
- **Curated Links / Tools / Resources of the Week**
- **Sign-off and Subscriber Question of the Week**
"""
}

VISION_TO_COPY_PROMPT = """Analyze the provided product/brand image thoroughly and generate a complete omnichannel marketing kit.

**Brand Tone:** {tone}
**Target Audience:** {audience}
**Additional Details provided by user:** {extra_notes}

Perform the following:
1. **Visual Image Analysis**:
   - Identify the product/subject, materials, colors, aesthetic style, and vibe.
   - Extract key selling points and visual hooks.

2. **E-Commerce Product Listing Copy**:
   - Catchy Product Title
   - Engaging 2-paragraph Product Story
   - 4-5 Bulleted Key Benefits & Features
   - Specifications / Sizing callouts (based on visual clues)

3. **High-Converting Social Media Launch (Instagram/Pinterest)**:
   - Visual-centric caption with emoji accents
   - 10 targeted lifestyle and product hashtags

4. **Meta / Google Ad Variations**:
   - 3 punchy ad headlines (under 30 characters)
   - 2 ad descriptions (under 90 characters)
   - Suggested visual hook for a video ad
"""

REFINER_PROMPT = """Act as a Senior Copy Chief and SEO Auditor. Review and polish the following draft text according to the requested improvements.

**Original Text:**
{original_text}

**Improvement Goal:** {refine_goal} (e.g., Make it punchier, Improve SEO keyword density, Convert to storytelling tone, Make concise, Add urgency)
**Target Audience:** {audience}
**Brand Tone:** {tone}

Provide:
1. **Refined & Polished Version** (Full output ready to copy)
2. **Key Improvements Made** (Bulleted summary of changes and why they boost performance)
3. **Readability & Engagement Score** (Estimated out of 100 with commentary)
"""
