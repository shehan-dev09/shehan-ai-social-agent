"""
Central AI Generation Engine with Multi-Model Fallback Pool.
Features automated Unicode NFC normalization and broken glyph sanitizer.
Preserves social media emojis in generated scripts and captions.
"""

import os
import re
import unicodedata
import warnings
from datetime import datetime

# Suppress library deprecation warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from config.settings import (
    GEMINI_API_KEY,
    ACTIVE_MODEL_POOL,
    DEFAULT_TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    OUTPUTS_DIR
)
from core.prompts import (
    get_viral_topic_scout_prompt,
    get_short_form_prompt,
    get_series_planner_prompt,
    get_youtube_longform_prompt
)

# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

def sanitize_sinhala_unicode(text: str) -> str:
    """
    Normalizes Sinhala Unicode to NFC to prevent broken conjuncts,
    removes random token artifacts like '||', and preserves all social emojis.
    """
    if not text:
        return ""
    
    # 1. Unicode NFC normalization (composes base characters + vowel signs properly)
    normalized = unicodedata.normalize("NFC", text)
    
    # 2. Fix broken token glitch: remove stray double bars '||' inside Sinhala sentences
    cleaned = normalized.replace("||", "")
    
    # 3. Clean replacement characters and invisible broken surrogates
    cleaned = cleaned.replace("\ufffd", "")
    
    # 4. Clean consecutive trailing whitespace while keeping line breaks intact
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    
    return cleaned.strip()

def generate_with_fallback(prompt: str) -> str:
    """
    Executes text generation across the fallback pool to prevent downtime.
    """
    last_error = None
    for model_name in ACTIVE_MODEL_POOL:
        try:
            model = genai.GenerativeModel(
                model_name=model_name,
                generation_config={
                    "temperature": DEFAULT_TEMPERATURE,
                    "max_output_tokens": MAX_OUTPUT_TOKENS,
                }
            )
            response = model.generate_content(prompt)
            if response and response.text:
                return sanitize_sinhala_unicode(response.text)
        except Exception as e:
            last_error = e
            continue

    raise RuntimeError(f"All models in fallback pool exhausted. Last error: {last_error}")

def save_output(filename_prefix: str, content: str) -> str:
    """Saves generated markdown content into the outputs folder with a timestamp."""
    os.makedirs(OUTPUTS_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(OUTPUTS_DIR, f"{filename_prefix}_{timestamp}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath

def scout_viral_topics() -> str:
    """Generates 5 viral topic concepts tailored for Sri Lanka."""
    prompt = get_viral_topic_scout_prompt()
    content = generate_with_fallback(prompt)
    save_output("viral_scout", content)
    return content

generate_viral_topics = scout_viral_topics

def generate_short_script(topic: str, video_type: str = "Reels/TikTok/Shorts") -> str:
    """Generates a high-retention 60-second short script."""
    prompt = get_short_form_prompt(topic, video_type)
    content = generate_with_fallback(prompt)
    save_output("short_script", content)
    return content

generate_short_form_script = generate_short_script

def generate_series_plan(series_topic: str, episodes: int = 5) -> str:
    """Generates a multi-episode retention content series."""
    prompt = get_series_planner_prompt(series_topic, episodes)
    content = generate_with_fallback(prompt)
    save_output("series_plan", content)
    return content

generate_content_series = generate_series_plan

def generate_youtube_longform(topic: str) -> str:
    """Generates a complete 10-12 minute YouTube video blueprint and thumbnail strategy."""
    prompt = get_youtube_longform_prompt(topic)
    content = generate_with_fallback(prompt)
    save_output("youtube_longform", content)
    return content
