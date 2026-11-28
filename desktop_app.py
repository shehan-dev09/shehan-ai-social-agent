"""
Shehan Nadeesha | AI & Tech — Executive Studio Pro (iOS Edition)
Desktop Studio Interface powered by pywebview with iOS-inspired Frosted Glassmorphism,
fluid animations, native Sinhala typography (Nirmala UI & Iskoola Pota),
segmented copy utilities, and outputs history management.
"""

import os
import sys
import json
import re
import warnings

# Suppress deprecation warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import webview
from core.generator import (
    scout_viral_topics,
    generate_short_script,
    generate_series_plan,
    generate_youtube_longform,
    list_vault_files,
    read_vault_file,
    delete_vault_file
)
from config.settings import OUTPUTS_DIR, ACTIVE_MODEL_POOL


class StudioAPI:
    """Python bridge exposed to the JavaScript frontend."""

    def scout(self):
        """Scout 5 viral tech topics with robust regex parser."""
        try:
            raw_text = scout_viral_topics()
            
            topics = []
            pattern = r"---TOPIC_START---(.*?)---TOPIC_END---"
            matches = re.findall(pattern, raw_text, re.DOTALL)
            
            # Robust topic extractor supporting markdown asterisks
            for m in matches:
                title_match = re.search(r"(?:\*\*TITLE:\*\*|TITLE:)\s*(.*)", m, re.IGNORECASE)
                category_match = re.search(r"(?:\*\*CATEGORY:\*\*|CATEGORY:)\s*(.*)", m, re.IGNORECASE)
                why_match = re.search(r"(?:\*\*WHY:\*\*|WHY:)\s*(.*)", m, re.IGNORECASE)
                hook_match = re.search(r"(?:\*\*HOOK_IDEA:\*\*|HOOK_IDEA:)\s*(.*)", m, re.IGNORECASE)
                
                title = title_match.group(1).strip().strip("*").strip() if title_match else ""
                category = category_match.group(1).strip().strip("*").strip() if category_match else "AI & Tech"
                why = why_match.group(1).strip().strip("*").strip() if why_match else "High engagement potential in Sri Lanka."
                hook = hook_match.group(1).strip().strip("*").strip() if hook_match else ""
                
                if title:
                    topics.append({
                        "title": title,
                        "category": category,
                        "why": why,
                        "hook": hook
                    })
            
            # Fallback parser if LLM omitted delimiters
            if not topics:
                blocks = re.split(r"\n(?=\d+\.|\bTopic\b)", raw_text)
                for b in blocks:
                    if b.strip():
                        first_line = b.strip().split("\n")[0]
                        topics.append({
                            "title": first_line.lstrip("0123456789. -#*").strip(),
                            "category": "AI Opportunity",
                            "why": "High audience retention angle.",
                            "hook": ""
                        })
            
            return {
                "success": True,
                "topics": topics[:5],
                "raw": raw_text
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def generate_short(self, topic, video_type):
        """Generate 60s viral short script."""
        try:
            content = generate_short_script(topic, video_type)
            return {"success": True, "content": content}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def generate_series(self, topic, episodes):
        """Generate multi-part episodic series."""
        try:
            content = generate_series_plan(topic, int(episodes))
            return {"success": True, "content": content}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def generate_youtube(self, topic):
        """Generate complete 10-12 min YouTube blueprint and thumbnail prompt."""
        try:
            content = generate_youtube_longform(topic)
            return {"success": True, "content": content}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_vault_history(self):
        """Returns metadata list of all files in the outputs vault."""
        try:
            files = list_vault_files()
            return {"success": True, "files": files}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def load_vault_file(self, filename):
        """Reads and returns the content of a specific vault file."""
        try:
            content = read_vault_file(filename)
            return {"success": True, "content": content, "filename": filename}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def delete_vault_item(self, filename):
        """Deletes a file from the vault."""
        try:
            deleted = delete_vault_file(filename)
            return {"success": deleted}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def open_vault(self):
        """Opens the outputs directory in Windows File Explorer."""
        try:
            os.makedirs(OUTPUTS_DIR, exist_ok=True)
            os.startfile(OUTPUTS_DIR)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_system_telemetry(self):
        """Returns active model information and environment metrics."""
        vault_count = len([f for f in os.listdir(OUTPUTS_DIR) if f.endswith('.md')]) if os.path.exists(OUTPUTS_DIR) else 0
        return {
            "active_model": ACTIVE_MODEL_POOL[0].replace("models/", ""),
            "model_count": len(ACTIVE_MODEL_POOL),
            "vault_count": vault_count,
            "status": "Operational"
        }


HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Shehan Nadeesha | Studio Pro (iOS Edition)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Marked.js for markdown rendering with built-in fallback -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/11.1.1/marked.min.js"></script>

<style>
    /* ==========================================================================
       iOS DESIGN SYSTEM VARIABLES (Frosted Glass, Apple Squircles & Vibrant Glow)
       ========================================================================== */
    :root[data-theme="dark"] {
        --bg-base: #000000;
        --bg-glass: rgba(18, 20, 26, 0.68);
        --bg-surface: rgba(26, 30, 40, 0.75);
        --bg-card: rgba(32, 38, 52, 0.65);
        --bg-card-hover: rgba(45, 52, 70, 0.78);
        --bg-input: rgba(14, 17, 24, 0.75);
        
        --border-subtle: rgba(255, 255, 255, 0.08);
        --border-hover: rgba(255, 255, 255, 0.16);
        --border-glass: rgba(255, 255, 255, 0.12);
        --border-focus: #0A84FF;
        
        --text-primary: #FFFFFF;
        --text-secondary: #98989F;
        --text-muted: #636366;
        
        --apple-blue: #0A84FF;
        --apple-blue-glow: rgba(10, 132, 255, 0.28);
        --apple-green: #30D158;
        --apple-cyan: #64D2FF;
        --apple-amber: #FF9F0A;
        --apple-purple: #BF5AF2;
        --apple-pink: #FF375F;
        
        --doc-bg: rgba(18, 21, 28, 0.85);
        --doc-heading: #FFFFFF;
        --doc-code-bg: rgba(10, 12, 17, 0.95);
        --doc-quote-bg: rgba(10, 132, 255, 0.08);
        
        --island-bg: rgba(24, 28, 38, 0.88);
        --shimmer-1: rgba(255, 255, 255, 0.04);
        --shimmer-2: rgba(255, 255, 255, 0.09);
        --shadow-elevation: 0 12px 36px rgba(0, 0, 0, 0.45);
    }

    :root[data-theme="light"] {
        --bg-base: #F2F2F7;
        --bg-glass: rgba(255, 255, 255, 0.75);
        --bg-surface: rgba(255, 255, 255, 0.85);
        --bg-card: rgba(255, 255, 255, 0.92);
        --bg-card-hover: #FFFFFF;
        --bg-input: rgba(240, 242, 246, 0.85);
        
        --border-subtle: rgba(0, 0, 0, 0.06);
        --border-hover: rgba(0, 0, 0, 0.12);
        --border-glass: rgba(0, 0, 0, 0.08);
        --border-focus: #007AFF;
        
        --text-primary: #000000;
        --text-secondary: #6C6C70;
        --text-muted: #8E8E93;
        
        --apple-blue: #007AFF;
        --apple-blue-glow: rgba(0, 122, 255, 0.2);
        --apple-green: #34C759;
        --apple-cyan: #5AC8FA;
        --apple-amber: #FF9500;
        --apple-purple: #AF52DE;
        --apple-pink: #FF2D55;
        
        --doc-bg: #FFFFFF;
        --doc-heading: #000000;
        --doc-code-bg: #F5F5F7;
        --doc-quote-bg: rgba(0, 122, 255, 0.06);
        
        --island-bg: rgba(255, 255, 255, 0.92);
        --shimmer-1: rgba(0, 0, 0, 0.04);
        --shimmer-2: rgba(0, 0, 0, 0.08);
        --shadow-elevation: 0 10px 30px rgba(0, 0, 0, 0.08);
    }

    /* ==========================================================================
       GLOBAL RESET & TYPOGRAPHY
       ========================================================================== */
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        user-select: none;
        -webkit-user-select: none;
    }

    body {
        /* Windows Sinhala Rendering Stack: Nirmala UI & Iskoola Pota handle complex ligatures */
        font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Plus Jakarta Sans', 'Nirmala UI', 'Iskoola Pota', sans-serif;
        background-color: var(--bg-base);
        color: var(--text-primary);
        height: 100vh;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        transition: background-color 0.3s cubic-bezier(0.16, 1, 0.3, 1), color 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        text-rendering: optimizeLegibility;
        -webkit-font-smoothing: antialiased;
        position: relative;
    }

    /* Ambient Apple Aura Background Blobs */
    body::before, body::after {
        content: '';
        position: fixed;
        width: 480px;
        height: 480px;
        border-radius: 50%;
        filter: blur(120px);
        pointer-events: none;
        z-index: 0;
        opacity: 0.35;
        transition: opacity 0.4s ease;
    }
    body::before {
        top: -100px;
        right: -80px;
        background: radial-gradient(circle, var(--apple-blue) 0%, transparent 70%);
    }
    body::after {
        bottom: -120px;
        left: -100px;
        background: radial-gradient(circle, var(--apple-purple) 0%, transparent 70%);
    }

    /* ==========================================================================
       TOPBAR & DYNAMIC ISLAND
       ========================================================================== */
    .topbar {
        height: 56px;
        background: var(--bg-glass);
        backdrop-filter: blur(28px) saturate(190%);
        -webkit-backdrop-filter: blur(28px) saturate(190%);
        border-bottom: 1px solid var(--border-subtle);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 24px;
        flex-shrink: 0;
        z-index: 100;
        position: relative;
    }

    .brand-cluster {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-avatar {
        width: 32px;
        height: 32px;
        border-radius: 9px;
        background: linear-gradient(135deg, var(--apple-blue) 0%, var(--apple-purple) 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 13px;
        color: white;
        letter-spacing: -0.2px;
        box-shadow: 0 4px 12px var(--apple-blue-glow);
        transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .brand-avatar:hover {
        transform: scale(1.06);
    }

    .brand-info h1 {
        font-size: 13.5px;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: -0.3px;
    }

    .brand-info p {
        font-size: 11px;
        color: var(--text-secondary);
        font-weight: 500;
    }

    .telemetry-cluster {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .telemetry-chip {
        display: flex;
        align-items: center;
        gap: 7px;
        background: var(--bg-card);
        backdrop-filter: blur(16px);
        border: 1px solid var(--border-subtle);
        padding: 6px 12px;
        border-radius: 9999px;
        font-size: 11.5px;
        color: var(--text-secondary);
        font-weight: 600;
        font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--apple-green);
        box-shadow: 0 0 8px rgba(48, 209, 88, 0.6);
        animation: pulseDot 2.2s infinite ease-in-out;
    }
    @keyframes pulseDot {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.25); opacity: 0.7; }
    }

    /* iOS Segmented Theme Switcher */
    .ios-segmented {
        display: flex;
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 9999px;
        padding: 3px;
        gap: 2px;
    }

    .ios-seg-btn {
        background: transparent;
        border: none;
        color: var(--text-secondary);
        padding: 5px 11px;
        border-radius: 9999px;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 5px;
        font-size: 11.5px;
        font-weight: 600;
        transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .ios-seg-btn:hover {
        color: var(--text-primary);
    }
    .ios-seg-btn.active {
        background: var(--apple-blue);
        color: #FFFFFF;
        box-shadow: 0 2px 8px var(--apple-blue-glow);
    }

    .icon-svg {
        width: 14px;
        height: 14px;
        stroke: currentColor;
        stroke-width: 2.2;
        fill: none;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    /* ==========================================================================
       APP SHELL & SIDEBAR
       ========================================================================== */
    .app-shell {
        display: flex;
        flex: 1;
        height: calc(100vh - 56px);
        overflow: hidden;
        position: relative;
        z-index: 10;
    }

    .sidebar {
        width: 250px;
        background: var(--bg-glass);
        backdrop-filter: blur(28px) saturate(190%);
        -webkit-backdrop-filter: blur(28px) saturate(190%);
        border-right: 1px solid var(--border-subtle);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 18px 14px;
        flex-shrink: 0;
    }

    .nav-group-label {
        font-size: 10.5px;
        text-transform: uppercase;
        letter-spacing: 1.1px;
        color: var(--text-muted);
        font-weight: 700;
        padding: 10px 12px 6px 12px;
    }

    .nav-list {
        display: flex;
        flex-direction: column;
        gap: 4px;
        list-style: none;
    }

    .nav-item {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 10px 14px;
        border-radius: 12px;
        font-size: 13px;
        font-weight: 600;
        color: var(--text-secondary);
        cursor: pointer;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        border: 1px solid transparent;
    }
    .nav-item:hover {
        background: var(--bg-card-hover);
        color: var(--text-primary);
        transform: translateX(2px);
    }
    .nav-item:active {
        transform: scale(0.97);
    }
    .nav-item.active {
        background: var(--apple-blue);
        color: #FFFFFF;
        box-shadow: 0 4px 16px var(--apple-blue-glow);
    }
    .nav-item.active .icon-svg {
        stroke: #FFFFFF;
    }

    .sidebar-footer {
        border-top: 1px solid var(--border-subtle);
        padding-top: 14px;
    }

    .vault-btn {
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 10px 14px;
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        color: var(--text-primary);
        font-size: 12.5px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .vault-btn:hover {
        background: var(--bg-card-hover);
        border-color: var(--border-hover);
        transform: translateY(-1px);
    }
    .vault-btn:active {
        transform: scale(0.97);
    }

    /* ==========================================================================
       CONTENT AREA & PANELS
       ========================================================================== */
    .content-area {
        flex: 1;
        overflow-y: auto;
        padding: 28px 36px;
        position: relative;
    }

    /* Smooth iOS Scrollbars */
    .content-area::-webkit-scrollbar,
    .doc-scroll-viewport::-webkit-scrollbar {
        width: 6px;
    }
    .content-area::-webkit-scrollbar-thumb,
    .doc-scroll-viewport::-webkit-scrollbar-thumb {
        background: rgba(142, 142, 147, 0.3);
        border-radius: 9999px;
    }

    .view-panel {
        display: none;
        max-width: 1060px;
        margin: 0 auto;
        animation: iosPanelFade 0.32s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    .view-panel.active {
        display: block;
    }

    @keyframes iosPanelFade {
        from {
            opacity: 0;
            transform: translateY(12px) scale(0.995);
        }
        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    .panel-header {
        margin-bottom: 24px;
    }
    .panel-header h2 {
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: var(--text-primary);
        margin-bottom: 4px;
    }
    .panel-header p {
        font-size: 13.5px;
        color: var(--text-secondary);
        line-height: 1.5;
    }

    /* iOS Glass Cards & Metrics */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 14px;
        margin-bottom: 22px;
    }

    .metric-card {
        background: var(--bg-surface);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid var(--border-glass);
        border-radius: 18px;
        padding: 16px 20px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
        transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.25s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        border-color: var(--border-hover);
    }
    .metric-card .label {
        font-size: 11px;
        color: var(--text-muted);
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 6px;
    }
    .metric-card .val {
        font-size: 18px;
        font-weight: 800;
        color: var(--text-primary);
        letter-spacing: -0.3px;
    }
    .metric-card .sub {
        font-size: 11.5px;
        color: var(--apple-blue);
        margin-top: 5px;
        font-weight: 600;
    }

    /* iOS Interactive Action Cards */
    .action-card {
        background: var(--bg-surface);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid var(--border-glass);
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 24px;
        box-shadow: var(--shadow-elevation);
    }

    .input-row {
        display: flex;
        gap: 12px;
        margin-top: 14px;
    }

    .field-group {
        display: flex;
        flex-direction: column;
        gap: 8px;
        flex: 1;
    }

    .field-label {
        font-size: 11.5px;
        font-weight: 700;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }

    .text-input, .select-input {
        background: var(--bg-input);
        border: 1px solid var(--border-subtle);
        color: var(--text-primary);
        padding: 12px 16px;
        border-radius: 12px;
        font-size: 13.5px;
        font-family: inherit;
        outline: none;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        user-select: text;
        -webkit-user-select: text;
    }
    .text-input:focus, .select-input:focus {
        border-color: var(--apple-blue);
        box-shadow: 0 0 0 3px var(--apple-blue-glow);
        background: var(--bg-card);
    }

    /* iOS Bouncy Primary Buttons */
    .primary-btn {
        background: linear-gradient(135deg, var(--apple-blue) 0%, #0056b3 100%);
        border: 1px solid rgba(255, 255, 255, 0.15);
        color: white;
        font-weight: 700;
        font-size: 13.5px;
        padding: 0 22px;
        border-radius: 12px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 8px;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        height: 44px;
        margin-top: auto;
        white-space: nowrap;
        box-shadow: 0 4px 14px var(--apple-blue-glow);
    }
    .primary-btn:hover {
        filter: brightness(1.1);
        transform: translateY(-1px);
        box-shadow: 0 6px 18px var(--apple-blue-glow);
    }
    .primary-btn:active {
        transform: scale(0.965);
    }
    .primary-btn:disabled {
        opacity: 0.55;
        cursor: not-allowed;
        transform: none;
    }

    /* ==========================================================================
       TOPICS GRID (VIRAL SCOUT)
       ========================================================================== */
    .topics-grid {
        display: flex;
        flex-direction: column;
        gap: 14px;
    }

    .topic-card {
        background: var(--bg-surface);
        backdrop-filter: blur(20px);
        border: 1px solid var(--border-glass);
        border-radius: 18px;
        padding: 20px;
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
        box-shadow: 0 4px 16px rgba(0,0,0,0.06);
    }
    .topic-card:hover {
        border-color: var(--border-hover);
        background: var(--bg-card-hover);
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
    }

    .topic-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 10px;
    }

    .topic-category-badge {
        font-size: 10.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.9px;
        padding: 4px 10px;
        border-radius: 9999px;
        background: var(--apple-blue-glow);
        color: var(--apple-blue);
        border: 1px solid var(--apple-blue-glow);
    }

    .topic-title {
        font-size: 15.5px;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1.5;
        margin-top: 4px;
        user-select: text;
        -webkit-user-select: text;
    }

    .topic-why {
        font-size: 13px;
        color: var(--text-secondary);
        line-height: 1.6;
        margin: 10px 0 14px 0;
        user-select: text;
        -webkit-user-select: text;
    }

    .topic-hook-box {
        background: var(--bg-input);
        border-left: 3px solid var(--apple-cyan);
        padding: 10px 14px;
        border-radius: 0 10px 10px 0;
        font-size: 13px;
        color: var(--text-primary);
        margin-bottom: 16px;
        user-select: text;
        -webkit-user-select: text;
    }

    .topic-actions {
        display: flex;
        gap: 10px;
        border-top: 1px solid var(--border-subtle);
        padding-top: 14px;
    }

    .action-pill {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        color: var(--text-primary);
        font-size: 12px;
        font-weight: 600;
        padding: 7px 14px;
        border-radius: 9999px;
        cursor: pointer;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }
    .action-pill:hover {
        background: var(--bg-card-hover);
        border-color: var(--border-hover);
        transform: translateY(-1px);
    }
    .action-pill:active {
        transform: scale(0.96);
    }
    .action-pill.primary {
        background: var(--apple-blue);
        color: white;
        border-color: transparent;
        box-shadow: 0 2px 8px var(--apple-blue-glow);
    }

    /* ==========================================================================
       ENHANCED DOCUMENT DECK (READER, QUICK COPY, RAW)
       ========================================================================== */
    .doc-deck {
        background: var(--doc-bg);
        backdrop-filter: blur(28px);
        -webkit-backdrop-filter: blur(28px);
        border: 1px solid var(--border-glass);
        border-radius: 20px;
        overflow: hidden;
        margin-top: 26px;
        box-shadow: var(--shadow-elevation);
        animation: iosPanelFade 0.32s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .doc-topbar {
        background: var(--bg-surface);
        border-bottom: 1px solid var(--border-subtle);
        padding: 12px 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
    }

    .doc-meta {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .doc-status-badge {
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        padding: 4px 10px;
        border-radius: 9999px;
        background: rgba(48, 209, 88, 0.12);
        color: var(--apple-green);
        border: 1px solid rgba(48, 209, 88, 0.25);
    }

    .doc-actions-cluster {
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
    }

    .doc-view-toggle {
        display: flex;
        background: var(--bg-input);
        border: 1px solid var(--border-subtle);
        border-radius: 9999px;
        padding: 3px;
        gap: 2px;
    }

    .doc-toggle-btn {
        background: transparent;
        border: none;
        color: var(--text-secondary);
        padding: 5px 12px;
        border-radius: 9999px;
        cursor: pointer;
        font-size: 11.5px;
        font-weight: 600;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .doc-toggle-btn.active {
        background: var(--apple-blue);
        color: white;
        box-shadow: 0 2px 8px var(--apple-blue-glow);
    }

    .doc-scroll-viewport {
        max-height: 600px;
        overflow-y: auto;
        padding: 32px 40px;
    }

    /* iOS Reader Typography */
    .rich-document {
        max-width: 860px;
        margin: 0 auto;
        font-size: 15px;
        line-height: 1.85;
        color: var(--text-primary);
        user-select: text;
        -webkit-user-select: text;
    }

    .rich-document h1 {
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -0.4px;
        color: var(--doc-heading);
        margin: 10px 0 16px 0;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--border-subtle);
    }
    .rich-document h2 {
        font-size: 18px;
        font-weight: 700;
        color: var(--doc-heading);
        margin: 28px 0 12px 0;
    }
    .rich-document h3 {
        font-size: 14.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: var(--apple-blue);
        margin: 22px 0 8px 0;
    }
    .rich-document p {
        margin-bottom: 14px;
    }
    .rich-document strong {
        color: var(--doc-heading);
        font-weight: 700;
    }
    .rich-document ul, .rich-document ol {
        margin: 10px 0 16px 24px;
    }
    .rich-document li {
        margin-bottom: 8px;
        padding-left: 4px;
    }
    .rich-document blockquote {
        background: var(--doc-quote-bg);
        border-left: 3px solid var(--apple-blue);
        padding: 14px 20px;
        border-radius: 0 12px 12px 0;
        margin: 18px 0;
        color: var(--text-primary);
    }
    .rich-document pre {
        background: var(--doc-code-bg);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        padding: 16px;
        overflow-x: auto;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        margin: 16px 0;
        color: #93C5FD;
        line-height: 1.6;
    }

    /* iOS Styled Script Pills */
    .script-cue-pill {
        display: inline-block;
        background: rgba(100, 210, 255, 0.12);
        border: 1px solid rgba(100, 210, 255, 0.28);
        color: var(--apple-cyan);
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        margin: 0 4px;
    }
    .script-timestamp-pill {
        display: inline-block;
        background: rgba(255, 159, 10, 0.12);
        border: 1px solid rgba(255, 159, 10, 0.28);
        color: var(--apple-amber);
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 11.5px;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        margin-right: 6px;
    }

    /* Quick Copy Hub */
    .quick-copy-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 16px;
        margin-top: 10px;
    }
    .copy-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 14px;
        padding: 16px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .copy-card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 10px;
    }
    .copy-card-title {
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: var(--apple-blue);
    }
    .copy-card-body {
        font-size: 13px;
        color: var(--text-secondary);
        max-height: 120px;
        overflow-y: auto;
        line-height: 1.5;
        user-select: text;
        -webkit-user-select: text;
        margin-bottom: 12px;
    }

    .raw-document {
        display: none;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        line-height: 1.6;
        color: var(--text-secondary);
        white-space: pre-wrap;
        user-select: text;
        -webkit-user-select: text;
    }

    /* ==========================================================================
       ANIMATED SKELETON SHIMMER LOADER
       ========================================================================== */
    .ios-skeleton-loader {
        padding: 30px;
        display: flex;
        flex-direction: column;
        gap: 16px;
    }
    .shimmer-line {
        height: 16px;
        border-radius: 8px;
        background: linear-gradient(90deg, var(--shimmer-1) 0%, var(--shimmer-2) 50%, var(--shimmer-1) 100%);
        background-size: 200% 100%;
        animation: shimmer 1.8s infinite linear;
    }
    .shimmer-header { height: 28px; width: 60%; }
    .shimmer-long { width: 100%; }
    .shimmer-med { width: 80%; }
    .shimmer-short { width: 45%; }
    @keyframes shimmer {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }

    /* ==========================================================================
       VAULT HISTORY TABLE
       ========================================================================== */
    .vault-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px;
    }
    .vault-table th {
        text-align: left;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: var(--text-muted);
        padding: 12px 16px;
        border-bottom: 1px solid var(--border-subtle);
    }
    .vault-table td {
        padding: 14px 16px;
        border-bottom: 1px solid var(--border-subtle);
        font-size: 13px;
        color: var(--text-primary);
    }
    .vault-row {
        cursor: pointer;
        transition: background 0.18s ease;
    }
    .vault-row:hover {
        background: var(--bg-card-hover);
    }

    /* ==========================================================================
       DYNAMIC ISLAND TOAST
       ========================================================================== */
    .dynamic-island {
        position: fixed;
        top: 18px;
        left: 50%;
        transform: translateX(-50%) translateY(-60px) scale(0.9);
        background: var(--island-bg);
        backdrop-filter: blur(28px) saturate(190%);
        -webkit-backdrop-filter: blur(28px) saturate(190%);
        border: 1px solid var(--border-glass);
        color: var(--text-primary);
        padding: 8px 18px;
        border-radius: 9999px;
        font-size: 12.5px;
        font-weight: 600;
        box-shadow: 0 10px 28px rgba(0,0,0,0.35);
        display: flex;
        align-items: center;
        gap: 10px;
        z-index: 10000;
        opacity: 0;
        pointer-events: none;
        transition: all 0.38s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .dynamic-island.show {
        transform: translateX(-50%) translateY(0) scale(1);
        opacity: 1;
        pointer-events: auto;
    }
</style>
</head>
<body>

    <!-- TOPBAR -->
    <header class="topbar">
        <div class="brand-cluster">
            <div class="brand-avatar">SN</div>
            <div class="brand-info">
                <h1>Shehan Nadeesha | AI & Tech</h1>
                <p>Autonomous Content Agent Studio</p>
            </div>
        </div>

        <div class="telemetry-cluster">
            <div class="ios-segmented">
                <button class="ios-seg-btn active" id="btnThemeDark" onclick="setTheme('dark')">
                    <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                    <span>Dark</span>
                </button>
                <button class="ios-seg-btn" id="btnThemeLight" onclick="setTheme('light')">
                    <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                    <span>Light</span>
                </button>
            </div>

            <div class="telemetry-chip">
                <span class="status-dot"></span>
                <span id="telemetryModelText">Active: Gemini 2.5</span>
            </div>
            <div class="telemetry-chip">
                <span>🇱🇰 Spoken Sinhala</span>
            </div>
        </div>
    </header>

    <!-- APP SHELL -->
    <div class="app-shell">
        
        <!-- SIDEBAR -->
        <aside class="sidebar">
            <div>
                <div class="nav-group-label">Intelligence</div>
                <ul class="nav-list">
                    <li class="nav-item active" onclick="switchTab('scout')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
                        <span>Viral Trends Scout</span>
                    </li>
                </ul>

                <div class="nav-group-label" style="margin-top: 18px;">Engines</div>
                <ul class="nav-list">
                    <li class="nav-item" onclick="switchTab('shorts')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                        <span>60s Short Form</span>
                    </li>
                    <li class="nav-item" onclick="switchTab('youtube')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"/><line x1="7" y1="2" x2="7" y2="22"/><line x1="17" y1="2" x2="17" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/><line x1="2" y1="7" x2="7" y2="7"/><line x1="2" y1="17" x2="7" y2="17"/><line x1="17" y1="17" x2="22" y2="17"/><line x1="17" y1="7" x2="22" y2="7"/></svg>
                        <span>YouTube Long-Form</span>
                    </li>
                    <li class="nav-item" onclick="switchTab('series')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
                        <span>Multi-Part Series</span>
                    </li>
                </ul>

                <div class="nav-group-label" style="margin-top: 18px;">Storage</div>
                <ul class="nav-list">
                    <li class="nav-item" onclick="switchTab('vault')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path></svg>
                        <span>Outputs Vault</span>
                    </li>
                </ul>
            </div>

            <div class="sidebar-footer">
                <button class="vault-btn" onclick="openVault()">
                    <span>Explorer Folder</span>
                    <span id="vaultBadge" style="color: var(--apple-blue); font-size: 11.5px; font-weight: 700;">0 files</span>
                </button>
            </div>
        </aside>

        <!-- CONTENT AREA -->
        <main class="content-area">
            
            <!-- VIEW 1: VIRAL SCOUT -->
            <section id="panel-scout" class="view-panel active">
                <div class="panel-header">
                    <h2>Viral Trends Scout</h2>
                    <p>Scout high-engagement opportunities targeted at Sri Lankan youth psychology (Remote income, AI job displacement, degree alternatives).</p>
                </div>

                <div class="metric-grid">
                    <div class="metric-card">
                        <div class="label">Target Audience</div>
                        <div class="val">Sri Lanka (LK)</div>
                        <div class="sub">Undergrads & Tech Enthusiasts</div>
                    </div>
                    <div class="metric-card">
                        <div class="label">Audience Vectors</div>
                        <div class="val">4 Core Triggers</div>
                        <div class="sub">Income / Roadmaps / Anxiety</div>
                    </div>
                    <div class="metric-card">
                        <div class="label">Linguistic Engine</div>
                        <div class="val">Natural Spoken</div>
                        <div class="sub">Sinhala + Tech English</div>
                    </div>
                </div>

                <div class="action-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px;">
                        <div>
                            <strong style="font-size: 14.5px;">Real-Time Trend Exploration</strong>
                            <p style="font-size: 12.5px; color: var(--text-secondary); margin-top: 3px;">
                                Discovers 5 high-CTR topics engineered for maximum retention and follower conversion.
                            </p>
                        </div>
                        <button class="primary-btn" id="scoutBtn" onclick="runScout()">
                            <svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                            <span>Scout 5 Opportunities</span>
                        </button>
                    </div>
                </div>

                <div id="scoutResultsContainer" class="topics-grid">
                    <div style="text-align: center; padding: 48px 20px; color: var(--text-muted); border: 1.5px dashed var(--border-subtle); border-radius: 18px; font-size: 13.5px;">
                        Click "Scout 5 Opportunities" to analyze active angles and generate concepts.
                    </div>
                </div>
            </section>

            <!-- VIEW 2: 60s SHORTS -->
            <section id="panel-shorts" class="view-panel">
                <div class="panel-header">
                    <h2>60s Viral Short Form</h2>
                    <p>Generate 45-60s TikTok, Reels and YouTube Shorts scripts with retention hooks and visual cues.</p>
                </div>

                <div class="action-card">
                    <div class="field-group">
                        <label class="field-label">Topic or Premise</label>
                        <input type="text" id="shortTopicInput" class="text-input" placeholder="e.g. 2026 දී AI නිසා Software Engineering ඉවරද? ඇත්තම කතාව">
                    </div>
                    <div class="input-row">
                        <div class="field-group">
                            <label class="field-label">Target Format</label>
                            <select id="shortTypeInput" class="select-input">
                                <option value="Instagram Reels & TikTok">Instagram Reels & TikTok (Fast-Paced)</option>
                                <option value="YouTube Shorts">YouTube Shorts (Technical Depth)</option>
                                <option value="Facebook Video">Facebook Video (Broad Relatability)</option>
                            </select>
                        </div>
                        <button class="primary-btn" id="shortBtn" onclick="runShortScript()">
                            <span>Generate Script</span>
                        </button>
                    </div>
                </div>

                <!-- Document Deck for Shorts -->
                <div id="shortDocDeck" class="doc-deck" style="display: none;">
                    <div class="doc-topbar">
                        <div class="doc-meta">
                            <span class="doc-status-badge">Script Ready</span>
                            <span id="shortStatsPill" style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">60s Short Form</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill" onclick="copySegment('short', 'hook')">⚡ Copy Hook</button>
                            <button class="action-pill" onclick="copySegment('short', 'caption')">📱 Copy Caption</button>
                            <button class="action-pill" onclick="copySegment('short', 'hashtags')">🏷️ Copy Tags</button>
                            <button class="action-pill primary" onclick="copySegment('short', 'full')">📋 Copy All</button>
                            <button class="action-pill" onclick="exportMarkdown('short')">📥 Export</button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnShortRich" onclick="toggleDocView('short', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnShortHub" onclick="toggleDocView('short', 'hub')">Copy Hub</button>
                                <button class="doc-toggle-btn" id="btnShortRaw" onclick="toggleDocView('short', 'raw')">Raw</button>
                            </div>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="shortRichView" class="rich-document"></div>
                        <div id="shortHubView" class="quick-copy-grid" style="display: none;"></div>
                        <div id="shortRawView" class="raw-document"></div>
                    </div>
                </div>
            </section>

            <!-- VIEW 3: YOUTUBE LONG-FORM -->
            <section id="panel-youtube" class="view-panel">
                <div class="panel-header">
                    <h2>YouTube Long-Form Blueprint</h2>
                    <p>Produce 10-12 minute masterclasses with High-CTR thumbnail strategies, visual cues, and mid-roll retention resets.</p>
                </div>

                <div class="action-card">
                    <div class="field-group">
                        <label class="field-label">Video Concept / Roadmap Title</label>
                        <input type="text" id="youtubeTopicInput" class="text-input" placeholder="e.g. Complete AI/ML Roadmap for Sri Lankan Undergrads (Zero to Remote Job)">
                    </div>
                    <div class="input-row">
                        <button class="primary-btn" id="youtubeBtn" onclick="runYouTubePlanner()" style="width: 100%;">
                            <span>Architect YouTube Masterclass</span>
                        </button>
                    </div>
                </div>

                <!-- Document Deck for YouTube -->
                <div id="youtubeDocDeck" class="doc-deck" style="display: none;">
                    <div class="doc-topbar">
                        <div class="doc-meta">
                            <span class="doc-status-badge">Masterclass</span>
                            <span id="youtubeStatsPill" style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">Production Plan</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill" onclick="copySegment('youtube', 'midjourney')">🎨 Copy AI Prompt</button>
                            <button class="action-pill" onclick="copySegment('youtube', 'caption')">📝 Copy Description</button>
                            <button class="action-pill" onclick="copySegment('youtube', 'hashtags')">🏷️ Copy Tags</button>
                            <button class="action-pill primary" onclick="copySegment('youtube', 'full')">📋 Copy All</button>
                            <button class="action-pill" onclick="exportMarkdown('youtube')">📥 Export</button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnYoutubeRich" onclick="toggleDocView('youtube', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnYoutubeHub" onclick="toggleDocView('youtube', 'hub')">Copy Hub</button>
                                <button class="doc-toggle-btn" id="btnYoutubeRaw" onclick="toggleDocView('youtube', 'raw')">Raw</button>
                            </div>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="youtubeRichView" class="rich-document"></div>
                        <div id="youtubeHubView" class="quick-copy-grid" style="display: none;"></div>
                        <div id="youtubeRawView" class="raw-document"></div>
                    </div>
                </div>
            </section>

            <!-- VIEW 4: MULTI-PART SERIES -->
            <section id="panel-series" class="view-panel">
                <div class="panel-header">
                    <h2>Multi-Part Series Architect</h2>
                    <p>Episodic content series structured with psychological cliffhangers between parts for profile growth.</p>
                </div>

                <div class="action-card">
                    <div class="field-group">
                        <label class="field-label">Series Master Topic</label>
                        <input type="text" id="seriesTopicInput" class="text-input" placeholder="e.g. 5 Days to Learn Deep Learning Foundations Without a Degree">
                    </div>
                    <div class="input-row">
                        <div class="field-group">
                            <label class="field-label">Episode Count</label>
                            <select id="seriesEpisodesInput" class="select-input">
                                <option value="3">3 Episodes</option>
                                <option value="5" selected>5 Episodes</option>
                                <option value="7">7 Episodes</option>
                            </select>
                        </div>
                        <button class="primary-btn" id="seriesBtn" onclick="runSeriesPlanner()">
                            <span>Architect Series</span>
                        </button>
                    </div>
                </div>

                <!-- Document Deck for Series -->
                <div id="seriesDocDeck" class="doc-deck" style="display: none;">
                    <div class="doc-topbar">
                        <div class="doc-meta">
                            <span class="doc-status-badge">Episodic Series</span>
                            <span id="seriesStatsPill" style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">Content Roadmap</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill" onclick="copySegment('series', 'caption')">📱 Copy Caption</button>
                            <button class="action-pill" onclick="copySegment('series', 'hashtags')">🏷️ Copy Tags</button>
                            <button class="action-pill primary" onclick="copySegment('series', 'full')">📋 Copy All</button>
                            <button class="action-pill" onclick="exportMarkdown('series')">📥 Export</button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnSeriesRich" onclick="toggleDocView('series', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnSeriesRaw" onclick="toggleDocView('series', 'raw')">Raw</button>
                            </div>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="seriesRichView" class="rich-document"></div>
                        <div id="seriesRawView" class="raw-document"></div>
                    </div>
                </div>
            </section>

            <!-- VIEW 5: VAULT HISTORY EXPLORER -->
            <section id="panel-vault" class="view-panel">
                <div class="panel-header">
                    <h2>Outputs Vault Explorer</h2>
                    <p>Browse, review, and load previously generated blueprints saved on your local system.</p>
                </div>

                <div class="action-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-size: 13.5px; font-weight: 700;">Saved Blueprints</span>
                        <div style="display: flex; gap: 8px;">
                            <button class="action-pill" onclick="loadVaultHistory()">🔄 Refresh</button>
                            <button class="action-pill primary" onclick="openVault()">📂 Open in Explorer</button>
                        </div>
                    </div>
                    <div style="overflow-x: auto; margin-top: 14px;">
                        <table class="vault-table">
                            <thead>
                                <tr>
                                    <th>Type</th>
                                    <th>Title / Header</th>
                                    <th>Modified</th>
                                    <th>Size</th>
                                    <th>Action</th>
                                </tr>
                            </thead>
                            <tbody id="vaultTableBody">
                                <tr>
                                    <td colspan="5" style="text-align: center; color: var(--text-muted); padding: 30px;">Loading history...</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </section>

        </main>
    </div>

    <!-- DYNAMIC ISLAND TOAST NOTIFICATION -->
    <div id="dynamicIsland" class="dynamic-island">
        <svg class="icon-svg" style="color: var(--apple-green);" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>
        <span id="islandMsg">Action Completed</span>
    </div>

<script>
    const docStore = {
        short: '',
        youtube: '',
        series: ''
    };

    function setTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        document.getElementById('btnThemeDark').classList.toggle('active', theme === 'dark');
        document.getElementById('btnThemeLight').classList.toggle('active', theme === 'light');
        localStorage.setItem('studio_theme', theme);
    }

    function initTheme() {
        const saved = localStorage.getItem('studio_theme') || 'dark';
        setTheme(saved);
    }

    let toastTimer = null;
    function showToast(msg) {
        const island = document.getElementById('dynamicIsland');
        document.getElementById('islandMsg').innerText = msg;
        island.classList.add('show');
        if (toastTimer) clearTimeout(toastTimer);
        toastTimer = setTimeout(() => {
            island.classList.remove('show');
        }, 2400);
    }

    function switchTab(tabName) {
        document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
        document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));

        const targetPanel = document.getElementById(`panel-${tabName}`);
        if (targetPanel) targetPanel.classList.add('active');

        const navIndex = { 'scout': 0, 'shorts': 1, 'youtube': 2, 'series': 3, 'vault': 4 }[tabName];
        if (navIndex !== undefined) {
            document.querySelectorAll('.nav-item')[navIndex].classList.add('active');
        }

        if (tabName === 'vault') {
            loadVaultHistory();
        }
    }

    function toggleDocView(section, view) {
        const richEl = document.getElementById(`${section}RichView`);
        const rawEl = document.getElementById(`${section}RawView`);
        const hubEl = document.getElementById(`${section}HubView`);
        const btnRich = document.getElementById(`btn${capitalize(section)}Rich`);
        const btnRaw = document.getElementById(`btn${capitalize(section)}Raw`);
        const btnHub = document.getElementById(`btn${capitalize(section)}Hub`);

        if (richEl) richEl.style.display = 'none';
        if (rawEl) rawEl.style.display = 'none';
        if (hubEl) hubEl.style.display = 'none';
        if (btnRich) btnRich.classList.remove('active');
        if (btnRaw) btnRaw.classList.remove('active');
        if (btnHub) btnHub.classList.remove('active');

        if (view === 'rich') {
            if (richEl) richEl.style.display = 'block';
            if (btnRich) btnRich.classList.add('active');
        } else if (view === 'hub') {
            if (hubEl) hubEl.style.display = 'grid';
            if (btnHub) btnHub.classList.add('active');
        } else {
            if (rawEl) rawEl.style.display = 'block';
            if (btnRaw) btnRaw.classList.add('active');
        }
    }

    // Built-in Lightweight Markdown Parser Fallback
    function simpleMarkdownParse(md) {
        let html = md
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/^# (.*$)/gim, '<h1>$1</h1>')
            .replace(/^## (.*$)/gim, '<h2>$1</h2>')
            .replace(/^### (.*$)/gim, '<h3>$1</h3>')
            .replace(/^#### (.*$)/gim, '<h4>$1</h4>')
            .replace(/\*\*(.*?)\*\*/gim, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/gim, '<em>$1</em>')
            .replace(/^\s*\n\*/gm, '<ul>\n*')
            .replace(/^(\*.+)\s*\n([^\*])/gm, '$1\n</ul>\n\n$2')
            .replace(/^\* (.*)/gim, '<li>$1</li>')
            .replace(/^\> (.*$)/gim, '<blockquote>$1</blockquote>')
            .replace(/\n$/gim, '<br />');
        return html;
    }

    function renderDocument(section, rawMarkdown) {
        docStore[section] = rawMarkdown;
        document.getElementById(`${section}RawView`).innerText = rawMarkdown;

        let parsedHtml = '';
        if (typeof marked !== 'undefined' && marked.parse) {
            parsedHtml = marked.parse(rawMarkdown);
        } else {
            parsedHtml = simpleMarkdownParse(rawMarkdown);
        }

        // Highlight iOS Cues and Timestamps
        parsedHtml = parsedHtml.replace(/\[(\d+:\d+\s*-\s*\d+:\d+)\]/g, '<span class="script-timestamp-pill">[$1]</span>');
        parsedHtml = parsedHtml.replace(/\[(Visual|B-Roll|Screen Action|Graphic|Cue|Visual Cue|On-Screen Text):?\s*([^\]]+)\]/gi, '<span class="script-cue-pill">[$1: $2]</span>');

        document.getElementById(`${section}RichView`).innerHTML = parsedHtml;

        // Populate Quick Copy Hub if applicable
        populateQuickCopyHub(section, rawMarkdown);

        // Update stats
        const wordCount = rawMarkdown.trim().split(/\s+/).length;
        const statsEl = document.getElementById(`${section}StatsPill`);
        if (statsEl) {
            statsEl.innerText = `~${wordCount} Words • Estimated ${section === 'shorts' ? '50-60s' : section === 'youtube' ? '10-12m' : 'Series'}`;
        }

        document.getElementById(`${section}DocDeck`).style.display = 'block';
        toggleDocView(section, 'rich');
    }

    function populateQuickCopyHub(section, fullText) {
        const hub = document.getElementById(`${section}HubView`);
        if (!hub) return;

        hub.innerHTML = '';

        // Extract Hook
        const hookMatch = fullText.match(/(?:Pattern Interrupt Hook|First 15 Seconds|Cold Open Hook|Hook)[^\n]*\n([\s\S]*?)(?=(?:Scene 2|The Value Promise|####|###|$))/i);
        if (hookMatch) {
            hub.appendChild(createCopyCard('⚡ Hook / Cold Open', hookMatch[1].trim()));
        }

        // Extract Caption / Description
        const captionMatch = fullText.match(/(?:Social Caption|Video Description|Instagram & TikTok Caption|Caption)[:\s]*([\s\S]*?)(?=(?:15 Targeted|12 Targeted|Hashtags|Tags|###|$))/i);
        if (captionMatch) {
            hub.appendChild(createCopyCard('📱 Ready-to-Post Caption', captionMatch[1].trim()));
        }

        // Extract Hashtags / Tags
        const tagsMatch = fullText.match(/(?:15 Targeted|12 Targeted|Hashtags|Tags)[:\s]*([\s\S]*?)(?=(?:###|$))/i);
        if (tagsMatch) {
            hub.appendChild(createCopyCard('🏷️ Viral Hashtags / SEO Tags', tagsMatch[1].trim()));
        }

        // Extract Midjourney / Flux Prompt (For YouTube)
        const mjMatch = fullText.match(/(?:Midjourney \/ Flux AI Prompt|Midjourney \/ Flux|Midjourney Prompt)[:\s]*([\s\S]*?)(?=(?:###|⏱️|$))/i);
        if (mjMatch) {
            hub.appendChild(createCopyCard('🎨 Thumbnail AI Prompt (Flux / Midjourney)', mjMatch[1].trim()));
        }
    }

    function createCopyCard(title, content) {
        const card = document.createElement('div');
        card.className = 'copy-card';
        card.innerHTML = `
            <div>
                <div class="copy-card-header">
                    <span class="copy-card-title">${title}</span>
                </div>
                <div class="copy-card-body">${escapeHtml(content)}</div>
            </div>
            <button class="action-pill primary" style="width: 100%; justify-content: center;" onclick="copyDirectText('${escapeForJs(content)}')">Copy Snippet</button>
        `;
        return card;
    }

    function copyDirectText(text) {
        navigator.clipboard.writeText(text);
        showToast('Snippet copied to clipboard');
    }

    function copySegment(section, type) {
        const fullText = docStore[section];
        if (!fullText) return;

        if (type === 'full') {
            navigator.clipboard.writeText(fullText);
            showToast('Complete blueprint copied');
            return;
        }

        if (type === 'hook') {
            const hookMatch = fullText.match(/(?:Pattern Interrupt Hook|First 15 Seconds|Hook)[^\n]*\n([\s\S]*?)(?=(?:Scene 2|The Value Promise|####|###|$))/i);
            if (hookMatch) {
                navigator.clipboard.writeText(hookMatch[1].trim());
                showToast('Hook copied');
                return;
            }
        }

        if (type === 'caption') {
            const match = fullText.match(/(?:Social Caption|Video Description|Instagram & TikTok Caption|Caption)[:\s]*([\s\S]*?)(?=(?:15 Targeted|12 Targeted|Hashtags|Tags|###|$))/i);
            if (match && match[1].trim()) {
                navigator.clipboard.writeText(match[1].trim());
                showToast('Caption copied with emojis');
                return;
            }
        }

        if (type === 'hashtags') {
            const match = fullText.match(/(?:15 Targeted|12 Targeted|Hashtags|Tags)[:\s]*([\s\S]*?)(?=(?:###|$))/i);
            if (match && match[1].trim()) {
                navigator.clipboard.writeText(match[1].trim());
                showToast('Hashtags copied');
                return;
            }
            const tags = fullText.match(/#[A-Za-z0-9_]+/g);
            if (tags) {
                navigator.clipboard.writeText(tags.join(' '));
                showToast('Hashtags copied');
                return;
            }
        }

        if (type === 'midjourney') {
            const match = fullText.match(/(?:Midjourney \/ Flux AI Prompt|Midjourney \/ Flux|Midjourney Prompt)[:\s]*([\s\S]*?)(?=(?:###|⏱️|$))/i);
            if (match && match[1].trim()) {
                navigator.clipboard.writeText(match[1].trim());
                showToast('AI Image prompt copied');
                return;
            }
        }

        navigator.clipboard.writeText(fullText);
        showToast('Text copied');
    }

    function exportMarkdown(section) {
        const content = docStore[section];
        if (!content) return;
        const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `${section}_blueprint_${Date.now()}.md`;
        a.click();
        showToast('Markdown blueprint exported');
    }

    function capitalize(str) {
        return str.charAt(0).toUpperCase() + str.slice(1);
    }

    function escapeHtml(str) {
        return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    function escapeForJs(str) {
        return str.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/"/g, '\\"').replace(/\n/g, '\\n').replace(/\r/g, '');
    }

    function sendToShorts(topic) {
        document.getElementById('shortTopicInput').value = topic;
        switchTab('shorts');
        showToast('Topic sent to 60s Short Form');
    }

    function sendToYouTube(topic) {
        document.getElementById('youtubeTopicInput').value = topic;
        switchTab('youtube');
        showToast('Topic sent to YouTube Masterclass');
    }

    function sendToSeries(topic) {
        document.getElementById('seriesTopicInput').value = topic;
        switchTab('series');
        showToast('Topic sent to Series Architect');
    }

    function renderSkeleton() {
        return `
            <div class="ios-skeleton-loader">
                <div class="shimmer-line shimmer-header"></div>
                <div class="shimmer-line shimmer-long"></div>
                <div class="shimmer-line shimmer-med"></div>
                <div class="shimmer-line shimmer-short"></div>
                <div class="shimmer-line shimmer-long" style="margin-top: 14px;"></div>
                <div class="shimmer-line shimmer-med"></div>
            </div>
        `;
    }

    async function runScout() {
        const btn = document.getElementById('scoutBtn');
        const container = document.getElementById('scoutResultsContainer');
        btn.disabled = true;
        btn.innerHTML = '<span>Scouting Trends...</span>';

        container.innerHTML = renderSkeleton();

        try {
            const res = await pywebview.api.scout();
            if (res.success && res.topics && res.topics.length > 0) {
                container.innerHTML = '';
                res.topics.forEach(t => {
                    const card = document.createElement('div');
                    card.className = 'topic-card';
                    card.innerHTML = `
                        <div class="topic-header">
                            <span class="topic-category-badge">${t.category}</span>
                        </div>
                        <div class="topic-title">${escapeHtml(t.title)}</div>
                        <div class="topic-why">${escapeHtml(t.why)}</div>
                        ${t.hook ? `<div class="topic-hook-box"><strong>⚡ 3s Hook:</strong> ${escapeHtml(t.hook)}</div>` : ''}
                        <div class="topic-actions">
                            <button class="action-pill primary" onclick="sendToShorts('${escapeForJs(t.title)}')">Create Short</button>
                            <button class="action-pill" onclick="sendToYouTube('${escapeForJs(t.title)}')">YouTube Blueprint</button>
                            <button class="action-pill" onclick="sendToSeries('${escapeForJs(t.title)}')">Plan Series</button>
                        </div>
                    `;
                    container.appendChild(card);
                });
                showToast('Scouted 5 Viral Concepts');
            } else {
                container.innerHTML = `<div class="rich-document" style="padding: 20px;">${res.raw || res.error}</div>`;
            }
        } catch (e) {
            container.innerHTML = `<div style="color: #FF453A; padding: 24px;">Generation Error: ${e}</div>`;
        } finally {
            btn.disabled = false;
            btn.innerHTML = `<svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg><span>Scout 5 Opportunities</span>`;
            refreshVaultBadge();
        }
    }

    async function runShortScript() {
        const topic = document.getElementById('shortTopicInput').value.trim();
        const type = document.getElementById('shortTypeInput').value;
        if (!topic) { showToast('Please enter a topic'); return; }

        const btn = document.getElementById('shortBtn');
        const deck = document.getElementById('shortDocDeck');
        const richView = document.getElementById('shortRichView');

        btn.disabled = true;
        btn.innerHTML = '<span>Generating...</span>';
        deck.style.display = 'block';
        toggleDocView('short', 'rich');
        richView.innerHTML = renderSkeleton();

        try {
            const res = await pywebview.api.generate_short(topic, type);
            if (res.success) {
                renderDocument('short', res.content);
                showToast('Short script saved to outputs');
            } else {
                richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerHTML = '<span>Generate Script</span>';
            refreshVaultBadge();
        }
    }

    async function runYouTubePlanner() {
        const topic = document.getElementById('youtubeTopicInput').value.trim();
        if (!topic) { showToast('Please enter a YouTube topic'); return; }

        const btn = document.getElementById('youtubeBtn');
        const deck = document.getElementById('youtubeDocDeck');
        const richView = document.getElementById('youtubeRichView');

        btn.disabled = true;
        btn.innerHTML = '<span>Architecting Masterclass...</span>';
        deck.style.display = 'block';
        toggleDocView('youtube', 'rich');
        richView.innerHTML = renderSkeleton();

        try {
            const res = await pywebview.api.generate_youtube(topic);
            if (res.success) {
                renderDocument('youtube', res.content);
                showToast('YouTube blueprint saved');
            } else {
                richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerHTML = '<span>Architect YouTube Masterclass</span>';
            refreshVaultBadge();
        }
    }

    async function runSeriesPlanner() {
        const topic = document.getElementById('seriesTopicInput').value.trim();
        const episodes = document.getElementById('seriesEpisodesInput').value;
        if (!topic) { showToast('Please enter a series theme'); return; }

        const btn = document.getElementById('seriesBtn');
        const deck = document.getElementById('seriesDocDeck');
        const richView = document.getElementById('seriesRichView');

        btn.disabled = true;
        btn.innerHTML = '<span>Planning Series...</span>';
        deck.style.display = 'block';
        toggleDocView('series', 'rich');
        richView.innerHTML = renderSkeleton();

        try {
            const res = await pywebview.api.generate_series(topic, episodes);
            if (res.success) {
                renderDocument('series', res.content);
                showToast('Series roadmap saved');
            } else {
                richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #FF453A; padding: 20px;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerHTML = '<span>Architect Series</span>';
            refreshVaultBadge();
        }
    }

    async function loadVaultHistory() {
        const tbody = document.getElementById('vaultTableBody');
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 24px;">Refreshing history...</td></tr>';

        try {
            const res = await pywebview.api.get_vault_history();
            if (res.success && res.files && res.files.length > 0) {
                tbody.innerHTML = '';
                res.files.forEach(f => {
                    const tr = document.createElement('tr');
                    tr.className = 'vault-row';
                    tr.innerHTML = `
                        <td><span class="topic-category-badge" style="font-size: 9.5px;">${f.category}</span></td>
                        <td style="font-weight: 600; max-width: 380px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${escapeHtml(f.title)}</td>
                        <td style="color: var(--text-secondary); font-size: 11.5px;">${f.modified}</td>
                        <td style="color: var(--text-muted); font-size: 11px;">${f.size_kb} KB</td>
                        <td>
                            <button class="action-pill primary" style="padding: 4px 10px; font-size: 11px;" onclick="loadVaultItemIntoReader('${f.filename}', '${f.category}')">View</button>
                        </td>
                    `;
                    tbody.appendChild(tr);
                });
            } else {
                tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 30px;">No saved blueprints found in outputs vault.</td></tr>';
            }
        } catch(e) {
            tbody.innerHTML = `<tr><td colspan="5" style="color: #FF453A; padding: 20px;">Failed to load vault: ${e}</td></tr>`;
        }
    }

    async function loadVaultItemIntoReader(filename, category) {
        try {
            const res = await pywebview.api.load_vault_file(filename);
            if (res.success) {
                let targetSection = 'shorts';
                if (category.includes('YouTube')) targetSection = 'youtube';
                else if (category.includes('Series')) targetSection = 'series';

                switchTab(targetSection);
                renderDocument(targetSection === 'shorts' ? 'short' : targetSection, res.content);
                showToast(`Loaded ${filename}`);
            }
        } catch(e) {
            showToast('Failed to load file');
        }
    }

    async function openVault() {
        await pywebview.api.open_vault();
        showToast('Vault folder opened in Explorer');
    }

    async function refreshVaultBadge() {
        try {
            const data = await pywebview.api.get_system_telemetry();
            document.getElementById('vaultBadge').innerText = `${data.vault_count} files`;
            if (data.active_model) {
                document.getElementById('telemetryModelText').innerText = `Active: ${data.active_model}`;
            }
        } catch(e) {}
    }

    window.addEventListener('pywebviewready', () => {
        initTheme();
        refreshVaultBadge();
    });
</script>
</body>
</html>
"""

def launch_desktop():
    """Launches the executive desktop studio window."""
    api = StudioAPI()
    window = webview.create_window(
        title="Shehan Nadeesha | Studio Pro (iOS Edition)",
        html=HTML_CONTENT,
        js_api=api,
        width=1280,
        height=850,
        min_size=(1080, 720),
        background_color='#000000',
    )
    webview.start(debug=False)

if __name__ == "__main__":
    launch_desktop()
