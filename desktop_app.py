"""
Shehan Nadeesha | AI & Tech — Executive Studio Pro
High-performance Desktop Studio Interface powered by pywebview.
Features modern glassmorphism, spring physics animations, vector SVG iconography,
native Sinhala typography (Nirmala UI & Iskoola Pota), segmented copy utilities,
and complete local outputs vault management.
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
        """Deletes a file from the vault and returns refreshed list."""
        try:
            deleted = delete_vault_file(filename)
            files = list_vault_files()
            return {"success": deleted, "files": files}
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
<title>Shehan Nadeesha | Studio Pro</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Marked.js for markdown rendering with built-in fallback -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/11.1.1/marked.min.js"></script>

<style>
    /* ==========================================================================
       EXECUTIVE DESIGN SYSTEM (Glassmorphism, Precision Radii & Accent Glow)
       ========================================================================== */
    :root[data-theme="dark"] {
        --bg-base: #06080B;
        --bg-glass: rgba(14, 17, 24, 0.72);
        --bg-surface: rgba(20, 24, 34, 0.78);
        --bg-card: rgba(26, 32, 46, 0.65);
        --bg-card-hover: rgba(36, 44, 62, 0.82);
        --bg-input: rgba(10, 13, 18, 0.82);
        
        --border-subtle: rgba(255, 255, 255, 0.08);
        --border-hover: rgba(255, 255, 255, 0.16);
        --border-glass: rgba(255, 255, 255, 0.11);
        --border-focus: #0A84FF;
        
        --text-primary: #FFFFFF;
        --text-secondary: #94A3B8;
        --text-muted: #64748B;
        
        --accent-blue: #0A84FF;
        --accent-blue-glow: rgba(10, 132, 255, 0.28);
        --accent-green: #30D158;
        --accent-cyan: #64D2FF;
        --accent-amber: #FF9F0A;
        --accent-purple: #BF5AF2;
        --accent-red: #FF453A;
        
        --doc-bg: rgba(15, 18, 26, 0.88);
        --doc-heading: #FFFFFF;
        --doc-code-bg: rgba(8, 10, 15, 0.95);
        --doc-quote-bg: rgba(10, 132, 255, 0.08);
        
        --island-bg: rgba(20, 24, 34, 0.92);
        --shimmer-1: rgba(255, 255, 255, 0.04);
        --shimmer-2: rgba(255, 255, 255, 0.09);
        --shadow-elevation: 0 12px 36px rgba(0, 0, 0, 0.45);
    }

    :root[data-theme="light"] {
        --bg-base: #F8FAFC;
        --bg-glass: rgba(255, 255, 255, 0.78);
        --bg-surface: rgba(255, 255, 255, 0.88);
        --bg-card: rgba(255, 255, 255, 0.94);
        --bg-card-hover: #FFFFFF;
        --bg-input: rgba(241, 245, 249, 0.9);
        
        --border-subtle: rgba(0, 0, 0, 0.06);
        --border-hover: rgba(0, 0, 0, 0.12);
        --border-glass: rgba(0, 0, 0, 0.08);
        --border-focus: #007AFF;
        
        --text-primary: #0F172A;
        --text-secondary: #475569;
        --text-muted: #94A3B8;
        
        --accent-blue: #007AFF;
        --accent-blue-glow: rgba(0, 122, 255, 0.2);
        --accent-green: #34C759;
        --accent-cyan: #5AC8FA;
        --accent-amber: #FF9500;
        --accent-purple: #AF52DE;
        --accent-red: #FF3B30;
        
        --doc-bg: #FFFFFF;
        --doc-heading: #0F172A;
        --doc-code-bg: #F1F5F9;
        --doc-quote-bg: rgba(0, 122, 255, 0.06);
        
        --island-bg: rgba(255, 255, 255, 0.95);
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

    /* Ambient Depth Glow Blobs */
    body::before, body::after {
        content: '';
        position: fixed;
        width: 500px;
        height: 500px;
        border-radius: 50%;
        filter: blur(130px);
        pointer-events: none;
        z-index: 0;
        opacity: 0.3;
        transition: opacity 0.4s ease;
    }
    body::before {
        top: -120px;
        right: -90px;
        background: radial-gradient(circle, var(--accent-blue) 0%, transparent 70%);
    }
    body::after {
        bottom: -140px;
        left: -110px;
        background: radial-gradient(circle, var(--accent-purple) 0%, transparent 70%);
    }

    /* ==========================================================================
       SVG ICON STYLING
       ========================================================================== */
    .icon-svg {
        width: 15px;
        height: 15px;
        stroke: currentColor;
        stroke-width: 2.1;
        fill: none;
        stroke-linecap: round;
        stroke-linejoin: round;
        flex-shrink: 0;
        display: inline-block;
        vertical-align: middle;
    }

    .icon-svg-sm {
        width: 13px;
        height: 13px;
    }

    .icon-svg-lg {
        width: 18px;
        height: 18px;
    }

    /* ==========================================================================
       TOPBAR & TELEMETRY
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
        border-radius: 10px;
        background: linear-gradient(135deg, var(--accent-blue) 0%, var(--accent-purple) 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 13px;
        color: white;
        letter-spacing: -0.2px;
        box-shadow: 0 4px 14px var(--accent-blue-glow);
        transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .brand-avatar:hover {
        transform: scale(1.05);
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
        gap: 8px;
        background: var(--bg-card);
        backdrop-filter: blur(16px);
        border: 1px solid var(--border-subtle);
        padding: 6px 12px;
        border-radius: 9999px;
        font-size: 11.5px;
        color: var(--text-secondary);
        font-weight: 600;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--accent-green);
        box-shadow: 0 0 8px rgba(48, 209, 88, 0.6);
        animation: pulseDot 2.2s infinite ease-in-out;
    }
    @keyframes pulseDot {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.25); opacity: 0.7; }
    }

    /* Segmented Theme Switcher */
    .segmented-control {
        display: flex;
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 9999px;
        padding: 3px;
        gap: 2px;
    }

    .seg-btn {
        background: transparent;
        border: none;
        color: var(--text-secondary);
        padding: 5px 12px;
        border-radius: 9999px;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 11.5px;
        font-weight: 600;
        transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .seg-btn:hover {
        color: var(--text-primary);
    }
    .seg-btn.active {
        background: var(--accent-blue);
        color: #FFFFFF;
        box-shadow: 0 2px 8px var(--accent-blue-glow);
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
        background: var(--accent-blue);
        color: #FFFFFF;
        box-shadow: 0 4px 16px var(--accent-blue-glow);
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

    .content-area::-webkit-scrollbar,
    .doc-scroll-viewport::-webkit-scrollbar,
    .vault-list-container::-webkit-scrollbar {
        width: 6px;
    }
    .content-area::-webkit-scrollbar-thumb,
    .doc-scroll-viewport::-webkit-scrollbar-thumb,
    .vault-list-container::-webkit-scrollbar-thumb {
        background: rgba(148, 163, 184, 0.3);
        border-radius: 9999px;
    }

    .view-panel {
        display: none;
        max-width: 1080px;
        margin: 0 auto;
        animation: panelFadeIn 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    .view-panel.active {
        display: block;
    }

    @keyframes panelFadeIn {
        from {
            opacity: 0;
            transform: translateY(10px) scale(0.995);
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

    /* Metric Grid */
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
        border-radius: 16px;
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
        color: var(--accent-blue);
        margin-top: 5px;
        font-weight: 600;
    }

    /* Action Cards & Form Inputs */
    .action-card {
        background: var(--bg-surface);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid var(--border-glass);
        border-radius: 18px;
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
        border-color: var(--accent-blue);
        box-shadow: 0 0 0 3px var(--accent-blue-glow);
        background: var(--bg-card);
    }

    .primary-btn {
        background: linear-gradient(135deg, var(--accent-blue) 0%, #0056b3 100%);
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
        box-shadow: 0 4px 14px var(--accent-blue-glow);
    }
    .primary-btn:hover {
        filter: brightness(1.1);
        transform: translateY(-1px);
        box-shadow: 0 6px 18px var(--accent-blue-glow);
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
        border-radius: 16px;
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
        background: var(--accent-blue-glow);
        color: var(--accent-blue);
        border: 1px solid var(--accent-blue-glow);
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
        border-left: 3px solid var(--accent-cyan);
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
        gap: 7px;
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
        background: var(--accent-blue);
        color: white;
        border-color: transparent;
        box-shadow: 0 2px 8px var(--accent-blue-glow);
    }
    .action-pill.danger {
        color: var(--accent-red);
    }
    .action-pill.danger:hover {
        background: rgba(255, 69, 58, 0.15);
        border-color: var(--accent-red);
    }

    /* ==========================================================================
       ENHANCED DOCUMENT DECK
       ========================================================================== */
    .doc-deck {
        background: var(--doc-bg);
        backdrop-filter: blur(28px);
        -webkit-backdrop-filter: blur(28px);
        border: 1px solid var(--border-glass);
        border-radius: 18px;
        overflow: hidden;
        margin-top: 26px;
        box-shadow: var(--shadow-elevation);
        animation: panelFadeIn 0.3s cubic-bezier(0.16, 1, 0.3, 1);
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
        color: var(--accent-green);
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
        background: var(--accent-blue);
        color: white;
        box-shadow: 0 2px 8px var(--accent-blue-glow);
    }

    .doc-scroll-viewport {
        max-height: 600px;
        overflow-y: auto;
        padding: 32px 40px;
    }

    /* Reader Typography */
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
        color: var(--accent-blue);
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
        border-left: 3px solid var(--accent-blue);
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

    .script-cue-pill {
        display: inline-block;
        background: rgba(100, 210, 255, 0.12);
        border: 1px solid rgba(100, 210, 255, 0.28);
        color: var(--accent-cyan);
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
        color: var(--accent-amber);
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
        color: var(--accent-blue);
        display: flex;
        align-items: center;
        gap: 6px;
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
    .skeleton-loader {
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
       VAULT EXPLORER TABLE & ENHANCED TOOLBAR
       ========================================================================== */
    .vault-toolbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin-bottom: 16px;
        flex-wrap: wrap;
    }

    .vault-search-box {
        position: relative;
        flex: 1;
        min-width: 240px;
    }
    .vault-search-box .icon-svg {
        position: absolute;
        left: 14px;
        top: 50%;
        transform: translateY(-50%);
        color: var(--text-muted);
    }
    .vault-search-input {
        width: 100%;
        background: var(--bg-input);
        border: 1px solid var(--border-subtle);
        color: var(--text-primary);
        padding: 10px 14px 10px 38px;
        border-radius: 12px;
        font-size: 13px;
        outline: none;
        transition: all 0.2s ease;
    }
    .vault-search-input:focus {
        border-color: var(--accent-blue);
        box-shadow: 0 0 0 2px var(--accent-blue-glow);
    }

    .vault-filter-chips {
        display: flex;
        gap: 6px;
        flex-wrap: wrap;
    }
    .vault-chip {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        color: var(--text-secondary);
        padding: 6px 12px;
        border-radius: 9999px;
        font-size: 11.5px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.15s ease;
    }
    .vault-chip:hover {
        color: var(--text-primary);
    }
    .vault-chip.active {
        background: var(--accent-blue);
        color: white;
        border-color: transparent;
    }

    .vault-table {
        width: 100%;
        border-collapse: collapse;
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
        vertical-align: middle;
    }
    .vault-row {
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
                <h1>Shehan Nadeesha | Studio Pro</h1>
                <p>Autonomous Content & Strategy Engine</p>
            </div>
        </div>

        <div class="telemetry-cluster">
            <div class="segmented-control">
                <button class="seg-btn active" id="btnThemeDark" onclick="setTheme('dark')">
                    <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                    <span>Dark</span>
                </button>
                <button class="seg-btn" id="btnThemeLight" onclick="setTheme('light')">
                    <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                    <span>Light</span>
                </button>
            </div>

            <div class="telemetry-chip">
                <span class="status-dot"></span>
                <span id="telemetryModelText">Active: Gemini 2.5</span>
            </div>
            <div class="telemetry-chip">
                <span>Natural Spoken Sinhala</span>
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
                        <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="m16 12-4-4-4 4M12 16V8"/></svg>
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
                        <svg class="icon-svg" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="3"/><polygon points="10 8 16 12 10 16 10 8"/></svg>
                        <span>YouTube Masterclass</span>
                    </li>
                    <li class="nav-item" onclick="switchTab('series')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
                        <span>Multi-Part Series</span>
                    </li>
                </ul>

                <div class="nav-group-label" style="margin-top: 18px;">Storage</div>
                <ul class="nav-list">
                    <li class="nav-item" onclick="switchTab('vault')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
                        <span>Outputs Vault</span>
                    </li>
                </ul>
            </div>

            <div class="sidebar-footer">
                <button class="vault-btn" onclick="openVault()">
                    <span style="display: flex; align-items: center; gap: 8px;">
                        <svg class="icon-svg" viewBox="0 0 24 24"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
                        <span>Outputs Folder</span>
                    </span>
                    <span id="vaultBadge" style="color: var(--accent-blue); font-size: 11.5px; font-weight: 700;">0 files</span>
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
                            <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="m16 12-4-4-4 4M12 16V8"/></svg>
                            <span>Scout 5 Opportunities</span>
                        </button>
                    </div>
                </div>

                <div id="scoutResultsContainer" class="topics-grid">
                    <div style="text-align: center; padding: 48px 20px; color: var(--text-muted); border: 1.5px dashed var(--border-subtle); border-radius: 16px; font-size: 13.5px;">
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
                            <svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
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
                            <button class="action-pill" onclick="copySegment('short', 'hook')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                                <span>Copy Hook</span>
                            </button>
                            <button class="action-pill" onclick="copySegment('short', 'caption')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="5" y="2" width="14" height="20" rx="2"/><line x1="12" y1="18" x2="12.01" y2="18"/></svg>
                                <span>Copy Caption</span>
                            </button>
                            <button class="action-pill" onclick="copySegment('short', 'hashtags')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><line x1="4" y1="9" x2="20" y2="9"/><line x1="4" y1="15" x2="20" y2="15"/><line x1="10" y1="3" x2="8" y2="21"/><line x1="16" y1="3" x2="14" y2="21"/></svg>
                                <span>Copy Tags</span>
                            </button>
                            <button class="action-pill primary" onclick="copySegment('short', 'full')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                                <span>Copy All</span>
                            </button>
                            <button class="action-pill" onclick="exportMarkdown('short')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                                <span>Export</span>
                            </button>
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
                            <svg class="icon-svg" viewBox="0 0 24 24"><polygon points="10 8 16 12 10 16 10 8"/></svg>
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
                            <button class="action-pill" onclick="copySegment('youtube', 'midjourney')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="m14.31 8 5.74 9.94M9.69 8h11.48M7.38 12l5.74-9.94M9.69 16 3.95 6.06M14.31 16H2.83M16.62 12l-5.74 9.94"/></svg>
                                <span>Copy AI Prompt</span>
                            </button>
                            <button class="action-pill" onclick="copySegment('youtube', 'caption')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
                                <span>Copy Description</span>
                            </button>
                            <button class="action-pill" onclick="copySegment('youtube', 'hashtags')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><line x1="4" y1="9" x2="20" y2="9"/><line x1="4" y1="15" x2="20" y2="15"/><line x1="10" y1="3" x2="8" y2="21"/><line x1="16" y1="3" x2="14" y2="21"/></svg>
                                <span>Copy Tags</span>
                            </button>
                            <button class="action-pill primary" onclick="copySegment('youtube', 'full')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                                <span>Copy All</span>
                            </button>
                            <button class="action-pill" onclick="exportMarkdown('youtube')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                                <span>Export</span>
                            </button>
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
                            <svg class="icon-svg" viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/></svg>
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
                            <button class="action-pill" onclick="copySegment('series', 'caption')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="5" y="2" width="14" height="20" rx="2"/><line x1="12" y1="18" x2="12.01" y2="18"/></svg>
                                <span>Copy Caption</span>
                            </button>
                            <button class="action-pill" onclick="copySegment('series', 'hashtags')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><line x1="4" y1="9" x2="20" y2="9"/><line x1="4" y1="15" x2="20" y2="15"/></svg>
                                <span>Copy Tags</span>
                            </button>
                            <button class="action-pill primary" onclick="copySegment('series', 'full')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                                <span>Copy All</span>
                            </button>
                            <button class="action-pill" onclick="exportMarkdown('series')">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                                <span>Export</span>
                            </button>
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

            <!-- VIEW 5: OUTPUTS VAULT EXPLORER -->
            <section id="panel-vault" class="view-panel">
                <div class="panel-header">
                    <h2>Outputs Vault Explorer</h2>
                    <p>Review, search, read, export, and manage all saved content blueprints stored locally.</p>
                </div>

                <div class="action-card">
                    <div class="vault-toolbar">
                        <div class="vault-search-box">
                            <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
                            <input type="text" id="vaultSearchInput" class="vault-search-input" placeholder="Search blueprints by title, category, or keyword..." oninput="filterVault()">
                        </div>

                        <div class="vault-filter-chips">
                            <button class="vault-chip active" onclick="setVaultFilter('all')">All</button>
                            <button class="vault-chip" onclick="setVaultFilter('Short Form')">Shorts</button>
                            <button class="vault-chip" onclick="setVaultFilter('YouTube Masterclass')">YouTube</button>
                            <button class="vault-chip" onclick="setVaultFilter('Series Roadmap')">Series</button>
                            <button class="vault-chip" onclick="setVaultFilter('Viral Scout')">Scout</button>
                        </div>

                        <div style="display: flex; gap: 8px;">
                            <button class="action-pill" onclick="loadVaultHistory()">
                                <svg class="icon-svg" viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg>
                                <span>Refresh</span>
                            </button>
                            <button class="action-pill primary" onclick="openVault()">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                                <span>Open Folder</span>
                            </button>
                        </div>
                    </div>

                    <div style="overflow-x: auto;">
                        <table class="vault-table">
                            <thead>
                                <tr>
                                    <th>Category</th>
                                    <th>Blueprint Title</th>
                                    <th>Date Modified</th>
                                    <th>Size</th>
                                    <th style="text-align: right;">Actions</th>
                                </tr>
                            </thead>
                            <tbody id="vaultTableBody">
                                <tr>
                                    <td colspan="5" style="text-align: center; color: var(--text-muted); padding: 30px;">Loading vault files...</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- Dedicated Vault Reader Deck -->
                <div id="vaultDocDeck" class="doc-deck" style="display: none;">
                    <div class="doc-topbar">
                        <div class="doc-meta">
                            <span id="vaultDocCategoryBadge" class="doc-status-badge">Blueprint</span>
                            <span id="vaultDocFilename" style="font-size: 12.5px; font-weight: 700; color: var(--text-primary);">Document</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill primary" onclick="copyVaultCurrentText()">
                                <svg class="icon-svg" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                                <span>Copy Text</span>
                            </button>
                            <button class="action-pill" onclick="exportVaultCurrentFile()">
                                <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                                <span>Export</span>
                            </button>
                            <button class="action-pill danger" onclick="deleteVaultCurrentFile()">
                                <svg class="icon-svg" viewBox="0 0 24 24"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>
                                <span>Delete</span>
                            </button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnVaultRich" onclick="toggleDocView('vault', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnVaultRaw" onclick="toggleDocView('vault', 'raw')">Raw</button>
                            </div>
                            <button class="action-pill" style="padding: 5px 10px;" onclick="closeVaultReader()" title="Close Reader">
                                <svg class="icon-svg" viewBox="0 0 24 24"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
                            </button>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="vaultRichView" class="rich-document"></div>
                        <div id="vaultRawView" class="raw-document"></div>
                    </div>
                </div>
            </section>

        </main>
    </div>

    <!-- DYNAMIC ISLAND TOAST NOTIFICATION -->
    <div id="dynamicIsland" class="dynamic-island">
        <svg class="icon-svg" style="color: var(--accent-green);" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>
        <span id="islandMsg">Action Completed</span>
    </div>

<script>
    const docStore = {
        short: '',
        youtube: '',
        series: '',
        vault: ''
    };

    let vaultFilesCache = [];
    let currentVaultFilter = 'all';
    let currentLoadedVaultFilename = '';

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
        }, 2200);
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
        const rawEl = document.getElementById(`${section}RawView`);
        if (rawEl) rawEl.innerText = rawMarkdown;

        let parsedHtml = '';
        if (typeof marked !== 'undefined' && marked.parse) {
            parsedHtml = marked.parse(rawMarkdown);
        } else {
            parsedHtml = simpleMarkdownParse(rawMarkdown);
        }

        parsedHtml = parsedHtml.replace(/\[(\d+:\d+\s*-\s*\d+:\d+)\]/g, '<span class="script-timestamp-pill">[$1]</span>');
        parsedHtml = parsedHtml.replace(/\[(Visual|B-Roll|Screen Action|Graphic|Cue|Visual Cue|On-Screen Text):?\s*([^\]]+)\]/gi, '<span class="script-cue-pill">[$1: $2]</span>');

        const richEl = document.getElementById(`${section}RichView`);
        if (richEl) richEl.innerHTML = parsedHtml;

        populateQuickCopyHub(section, rawMarkdown);

        const wordCount = rawMarkdown.trim().split(/\s+/).length;
        const statsEl = document.getElementById(`${section}StatsPill`);
        if (statsEl) {
            statsEl.innerText = `${wordCount} Words • Estimated ${section === 'shorts' ? '50-60s' : section === 'youtube' ? '10-12m' : 'Series'}`;
        }

        const deckEl = document.getElementById(`${section}DocDeck`);
        if (deckEl) deckEl.style.display = 'block';
        toggleDocView(section, 'rich');
    }

    function populateQuickCopyHub(section, fullText) {
        const hub = document.getElementById(`${section}HubView`);
        if (!hub) return;

        hub.innerHTML = '';

        const hookMatch = fullText.match(/(?:Pattern Interrupt Hook|First 15 Seconds|Cold Open Hook|Hook)[^\n]*\n([\s\S]*?)(?=(?:Scene 2|The Value Promise|####|###|$))/i);
        if (hookMatch) {
            hub.appendChild(createCopyCard('Hook / Cold Open', hookMatch[1].trim()));
        }

        const captionMatch = fullText.match(/(?:Social Caption|Video Description|Instagram & TikTok Caption|Caption)[:\s]*([\s\S]*?)(?=(?:15 Targeted|12 Targeted|Hashtags|Tags|###|$))/i);
        if (captionMatch) {
            hub.appendChild(createCopyCard('Ready-to-Post Caption', captionMatch[1].trim()));
        }

        const tagsMatch = fullText.match(/(?:15 Targeted|12 Targeted|Hashtags|Tags)[:\s]*([\s\S]*?)(?=(?:###|$))/i);
        if (tagsMatch) {
            hub.appendChild(createCopyCard('Viral Hashtags / Tags', tagsMatch[1].trim()));
        }

        const mjMatch = fullText.match(/(?:Midjourney \/ Flux AI Prompt|Midjourney \/ Flux|Midjourney Prompt)[:\s]*([\s\S]*?)(?=(?:###|⏱️|$))/i);
        if (mjMatch) {
            hub.appendChild(createCopyCard('Thumbnail Prompt (Flux / Midjourney)', mjMatch[1].trim()));
        }
    }

    function createCopyCard(title, content) {
        const card = document.createElement('div');
        card.className = 'copy-card';
        card.innerHTML = `
            <div>
                <div class="copy-card-header">
                    <span class="copy-card-title">
                        <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                        <span>${title}</span>
                    </span>
                </div>
                <div class="copy-card-body">${escapeHtml(content)}</div>
            </div>
            <button class="action-pill primary" style="width: 100%; justify-content: center;" onclick="copyDirectText('${escapeForJs(content)}')">
                <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                <span>Copy Snippet</span>
            </button>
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
                showToast('Caption copied');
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
        showToast('Markdown file exported');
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
            <div class="skeleton-loader">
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
        btn.innerHTML = '<span style="display:flex; align-items:center; gap:8px;"><svg class="icon-svg" viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg><span>Scouting Trends...</span></span>';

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
                        ${t.hook ? `<div class="topic-hook-box"><strong>Hook Angle:</strong> ${escapeHtml(t.hook)}</div>` : ''}
                        <div class="topic-actions">
                            <button class="action-pill primary" onclick="sendToShorts('${escapeForJs(t.title)}')">
                                <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                                <span>Create Short</span>
                            </button>
                            <button class="action-pill" onclick="sendToYouTube('${escapeForJs(t.title)}')">
                                <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="3"/><polygon points="10 8 16 12 10 16 10 8"/></svg>
                                <span>YouTube Blueprint</span>
                            </button>
                            <button class="action-pill" onclick="sendToSeries('${escapeForJs(t.title)}')">
                                <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/></svg>
                                <span>Plan Series</span>
                            </button>
                        </div>
                    `;
                    container.appendChild(card);
                });
                showToast('Scouted 5 Viral Opportunities');
            } else {
                container.innerHTML = `<div class="rich-document" style="padding: 20px;">${res.raw || res.error}</div>`;
            }
        } catch (e) {
            container.innerHTML = `<div style="color: #FF453A; padding: 24px;">Generation Error: ${e}</div>`;
        } finally {
            btn.disabled = false;
            btn.innerHTML = `<svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="m16 12-4-4-4 4M12 16V8"/></svg><span>Scout 5 Opportunities</span>`;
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
        btn.innerHTML = '<span style="display:flex; align-items:center; gap:8px;"><svg class="icon-svg" viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg><span>Generating...</span></span>';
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
            btn.innerHTML = `<svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg><span>Generate Script</span>`;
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
        btn.innerHTML = '<span style="display:flex; align-items:center; gap:8px;"><svg class="icon-svg" viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg><span>Architecting Masterclass...</span></span>';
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
            btn.innerHTML = `<svg class="icon-svg" viewBox="0 0 24 24"><polygon points="10 8 16 12 10 16 10 8"/></svg><span>Architect YouTube Masterclass</span>`;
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
        btn.innerHTML = '<span style="display:flex; align-items:center; gap:8px;"><svg class="icon-svg" viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg><span>Planning Series...</span></span>';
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
            btn.innerHTML = `<svg class="icon-svg" viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/></svg><span>Architect Series</span>`;
            refreshVaultBadge();
        }
    }

    /* ==========================================================================
       VAULT MANAGEMENT & INTERACTIVE EXPLORER
       ========================================================================== */
    async function loadVaultHistory() {
        const tbody = document.getElementById('vaultTableBody');
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 24px;">Refreshing history...</td></tr>';

        try {
            const res = await pywebview.api.get_vault_history();
            if (res.success) {
                vaultFilesCache = res.files || [];
                renderVaultTable(vaultFilesCache);
                refreshVaultBadge();
            } else {
                tbody.innerHTML = `<tr><td colspan="5" style="color: #FF453A; padding: 20px;">Failed to load vault: ${res.error}</td></tr>`;
            }
        } catch(e) {
            tbody.innerHTML = `<tr><td colspan="5" style="color: #FF453A; padding: 20px;">Error loading vault: ${e}</td></tr>`;
        }
    }

    function setVaultFilter(category) {
        currentVaultFilter = category;
        document.querySelectorAll('.vault-chip').forEach(c => {
            if (category === 'all' && c.innerText.toLowerCase() === 'all') c.classList.add('active');
            else if (c.innerText.toLowerCase().includes(category.toLowerCase())) c.classList.add('active');
            else c.classList.remove('active');
        });
        filterVault();
    }

    function filterVault() {
        const query = document.getElementById('vaultSearchInput').value.toLowerCase().trim();
        let filtered = vaultFilesCache;

        if (currentVaultFilter !== 'all') {
            filtered = filtered.filter(f => f.category.toLowerCase().includes(currentVaultFilter.toLowerCase()));
        }

        if (query) {
            filtered = filtered.filter(f => 
                f.title.toLowerCase().includes(query) || 
                f.category.toLowerCase().includes(query) ||
                (f.excerpt && f.excerpt.toLowerCase().includes(query)) ||
                f.filename.toLowerCase().includes(query)
            );
        }

        renderVaultTable(filtered);
    }

    function renderVaultTable(files) {
        const tbody = document.getElementById('vaultTableBody');
        if (!files || files.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 34px;">No matching blueprints found.</td></tr>';
            return;
        }

        tbody.innerHTML = '';
        files.forEach(f => {
            const tr = document.createElement('tr');
            tr.className = 'vault-row';
            tr.innerHTML = `
                <td><span class="topic-category-badge" style="font-size: 10px;">${f.category}</span></td>
                <td>
                    <div style="font-weight: 700; color: var(--text-primary); margin-bottom: 3px;">${escapeHtml(f.title)}</div>
                    ${f.excerpt ? `<div style="font-size: 11.5px; color: var(--text-muted); line-height: 1.4;">${escapeHtml(f.excerpt)}</div>` : ''}
                </td>
                <td style="color: var(--text-secondary); font-size: 12px; white-space: nowrap;">${f.modified}</td>
                <td style="color: var(--text-muted); font-size: 11.5px; white-space: nowrap;">${f.size_kb} KB</td>
                <td style="text-align: right; white-space: nowrap;">
                    <button class="action-pill primary" style="padding: 5px 12px; font-size: 11px;" onclick="viewVaultItem('${escapeForJs(f.filename)}', '${escapeForJs(f.category)}')">
                        <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
                        <span>View</span>
                    </button>
                    <button class="action-pill danger" style="padding: 5px 10px; font-size: 11px;" onclick="deleteVaultFileDirect('${escapeForJs(f.filename)}')">
                        <svg class="icon-svg icon-svg-sm" viewBox="0 0 24 24"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>
                    </button>
                </td>
            `;
            tbody.appendChild(tr);
        });
    }

    async function viewVaultItem(filename, category) {
        try {
            const res = await pywebview.api.load_vault_file(filename);
            if (res.success) {
                currentLoadedVaultFilename = filename;
                document.getElementById('vaultDocFilename').innerText = filename;
                document.getElementById('vaultDocCategoryBadge').innerText = category;
                
                docStore['vault'] = res.content;
                renderDocument('vault', res.content);
                
                const deck = document.getElementById('vaultDocDeck');
                deck.style.display = 'block';
                deck.scrollIntoView({ behavior: 'smooth', block: 'start' });
                showToast(`Loaded ${filename}`);
            } else {
                showToast(`Failed: ${res.error}`);
            }
        } catch(e) {
            showToast('Failed to load file');
        }
    }

    function closeVaultReader() {
        document.getElementById('vaultDocDeck').style.display = 'none';
        docStore['vault'] = '';
        currentLoadedVaultFilename = '';
    }

    function copyVaultCurrentText() {
        const text = docStore['vault'];
        if (text) {
            navigator.clipboard.writeText(text);
            showToast('Document text copied');
        }
    }

    function exportVaultCurrentFile() {
        const text = docStore['vault'];
        if (!text) return;
        const blob = new Blob([text], { type: 'text/markdown;charset=utf-8' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = currentLoadedVaultFilename || `blueprint_${Date.now()}.md`;
        a.click();
        showToast('Exported file');
    }

    async function deleteVaultCurrentFile() {
        if (!currentLoadedVaultFilename) return;
        if (!confirm(`Are you sure you want to delete ${currentLoadedVaultFilename}?`)) return;

        const res = await pywebview.api.delete_vault_item(currentLoadedVaultFilename);
        if (res.success) {
            closeVaultReader();
            vaultFilesCache = res.files || [];
            filterVault();
            refreshVaultBadge();
            showToast('File deleted successfully');
        } else {
            showToast('Failed to delete file');
        }
    }

    async function deleteVaultFileDirect(filename) {
        if (!confirm(`Delete ${filename}?`)) return;
        const res = await pywebview.api.delete_vault_item(filename);
        if (res.success) {
            if (currentLoadedVaultFilename === filename) {
                closeVaultReader();
            }
            vaultFilesCache = res.files || [];
            filterVault();
            refreshVaultBadge();
            showToast('File deleted');
        } else {
            showToast('Delete failed');
        }
    }

    async function openVault() {
        await pywebview.api.open_vault();
        showToast('Outputs folder opened');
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
        title="Shehan Nadeesha | Studio Pro",
        html=HTML_CONTENT,
        js_api=api,
        width=1280,
        height=850,
        min_size=(1080, 720),
        background_color='#06080B',
    )
    webview.start(debug=False)

if __name__ == "__main__":
    launch_desktop()
