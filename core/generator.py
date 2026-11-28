"""
Central AI Generation Engine with Multi-Model Fallback Pool.
Features automated Unicode NFC normalization, ZWJ ligature protection, and broken glyph sanitizer.
Preserves social media emojis, B-roll cues, and provides omnichannel content architecture.
"""

import os
import re
import unicodedata
import warnings
from datetime import datetime
from typing import List, Dict, Any, Optional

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

# Configure Gemini API with REST transport for maximum speed on Windows
genai.configure(api_key=GEMINI_API_KEY, transport="rest")


def sanitize_sinhala_unicode(text: str) -> str:
    """
    Normalizes Sinhala Unicode to NFC while preserving critical Zero-Width Joiners (ZWJ)
    required for Sinhala complex ligatures (Rakaranshaya, Yanshaya, Bandhi Akuru).
    Removes random token artifacts like '||', fixes replacement characters,
    and preserves all social emojis and markdown structure.
    """
    if not text:
        return ""

    # 1. Unicode NFC normalization (composes base characters + vowel signs properly)
    normalized = unicodedata.normalize("NFC", text)

    # 2. Fix broken token glitch: remove stray double bars '||' inside Sinhala sentences
    cleaned = normalized.replace("||", "")

    # 3. Clean replacement characters and invisible broken surrogates
    cleaned = cleaned.replace("\ufffd", "")

    # 4. Clean excess multiple blank lines while keeping paragraph breaks
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)

    return cleaned.strip()


def generate_with_fallback(prompt: str) -> str:
    """
    Executes text generation across the fallback pool to prevent downtime.
    Cycles through configured models if rate limits, quota, or service errors occur.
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


def save_output(filename_prefix: str, content: str, topic: str = "") -> str:
    """Saves generated markdown content into the outputs folder with a timestamp and optional slug."""
    os.makedirs(OUTPUTS_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    slug = ""
    if topic:
        clean_topic = re.sub(r"[^\w\s-]", "", topic).strip().lower()
        slug = "_" + re.sub(r"[-\s]+", "_", clean_topic)[:30]
        
    filepath = os.path.join(OUTPUTS_DIR, f"{filename_prefix}{slug}_{timestamp}.md")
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
    save_output("short_script", content, topic)
    return content


generate_short_form_script = generate_short_script


def generate_series_plan(series_topic: str, episodes: int = 5) -> str:
    """Generates a multi-episode retention content series."""
    prompt = get_series_planner_prompt(series_topic, episodes)
    content = generate_with_fallback(prompt)
    save_output("series_plan", content, series_topic)
    return content


generate_content_series = generate_series_plan


def generate_youtube_longform(topic: str) -> str:
    """Generates a complete 10-12 minute YouTube video blueprint and thumbnail strategy."""
    prompt = get_youtube_longform_prompt(topic)
    content = generate_with_fallback(prompt)
    save_output("youtube_longform", content, topic)
    return content


def list_vault_files() -> List[Dict[str, Any]]:
    """Lists all files stored in the outputs vault with refined metadata and clean titles."""
    if not os.path.exists(OUTPUTS_DIR):
        return []
    
    files = []
    for fname in sorted(os.listdir(OUTPUTS_DIR), reverse=True):
        if fname.endswith(".md"):
            fpath = os.path.join(OUTPUTS_DIR, fname)
            stat = os.stat(fpath)
            
            # Determine category
            category = "Blueprint"
            if "viral_scout" in fname:
                category = "Viral Scout"
            elif "short_script" in fname:
                category = "Short Form"
            elif "youtube_longform" in fname:
                category = "YouTube Masterclass"
            elif "series_plan" in fname:
                category = "Series Roadmap"
                
            title = ""
            excerpt = ""
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    content = f.read()
                    
                    if category == "Viral Scout":
                        title_match = re.search(r"(?:\*\*TITLE:\*\*|TITLE:)\s*(.*)", content, re.IGNORECASE)
                        if title_match:
                            clean_t = title_match.group(1).strip().strip("*").strip()
                            title = f"Trends: {clean_t}"
                        else:
                            title = "5 Trending Tech Opportunities"
                    else:
                        for line in content.splitlines():
                            line_s = line.strip()
                            if line_s.startswith("#") and not title:
                                title = line_s.lstrip("#").strip()
                                break
                    
                    clean_excerpt = re.sub(r"[#*`>_-]", "", content).strip()
                    clean_excerpt = re.sub(r"\s+", " ", clean_excerpt)
                    excerpt = clean_excerpt[:130] + "..." if len(clean_excerpt) > 130 else clean_excerpt
            except Exception:
                title = fname
                
            files.append({
                "filename": fname,
                "category": category,
                "title": title or fname,
                "excerpt": excerpt,
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%b %d, %Y • %I:%M %p"),
                "size_kb": round(stat.st_size / 1024, 1)
            })
    return files


def read_vault_file(filename: str) -> str:
    """Reads the content of a vault file securely."""
    # Prevent directory traversal
    safe_filename = os.path.basename(filename)
    filepath = os.path.join(OUTPUTS_DIR, safe_filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {safe_filename} not found in vault.")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def delete_vault_file(filename: str) -> bool:
    """Deletes a file from the outputs vault."""
    safe_filename = os.path.basename(filename)
    filepath = os.path.join(OUTPUTS_DIR, safe_filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False


class ViralContentGenerator:
    """
    Object-oriented wrapper class for the Autonomous Content Engine.
    Provides complete backward compatibility with CLI (app.py) and external scripts.
    """

    def __init__(self, model_pool: Optional[List[str]] = None, temperature: float = DEFAULT_TEMPERATURE):
        self.model_pool = model_pool or ACTIVE_MODEL_POOL
        self.temperature = temperature

    def scout_trending_topics(self) -> str:
        """CLI-compatible method to scout trending topics."""
        return scout_viral_topics()

    def generate_short_video_script(self, topic: str, video_type: str = "Reels/TikTok/Shorts") -> str:
        """CLI-compatible method to generate short scripts."""
        return generate_short_script(topic=topic, video_type=video_type)

    def generate_series_plan(self, series_topic: str, episodes: int = 5) -> str:
        """CLI-compatible method to generate episodic series."""
        return generate_series_plan(series_topic=series_topic, episodes=episodes)

    def generate_youtube_longform(self, topic: str) -> str:
        """CLI-compatible method to generate YouTube longform blueprints."""
        return generate_youtube_longform(topic=topic)

    def save_script_to_file(self, content: str, topic: str = "") -> str:
        """CLI-compatible method to save a short script."""
        return save_output("short_script", content, topic)

    def save_series_to_file(self, content: str, topic: str = "") -> str:
        """CLI-compatible method to save a series roadmap."""
        return save_output("series_plan", content, topic)

    def save_youtube_to_file(self, content: str, topic: str = "") -> str:
        """CLI-compatible method to save a YouTube blueprint."""
        return save_output("youtube_longform", content, topic)
