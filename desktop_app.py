"""
Shehan Nadeesha | AI & Tech — Executive Studio Pro
Desktop Studio Interface powered by pywebview with Document Reader Experience.
Features bulletproof Windows native Sinhala typography (Nirmala UI & Iskoola Pota),
segmented copy utilities, and preserved social media emojis in content.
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
    generate_youtube_longform
)
from config.settings import OUTPUTS_DIR, ACTIVE_MODEL_POOL

class StudioAPI:
    """Python bridge exposed to the JavaScript frontend."""

    def scout(self):
        """Scout 5 viral tech topics with parsed structured JSON."""
        try:
            raw_text = scout_viral_topics()
            
            topics = []
            pattern = r"---TOPIC_START---(.*?)---TOPIC_END---"
            matches = re.findall(pattern, raw_text, re.DOTALL)
            
            for m in matches:
                title = re.search(r"TITLE:\s*(.*)", m)
                category = re.search(r"CATEGORY:\s*(.*)", m)
                why = re.search(r"WHY:\s*(.*)", m)
                hook = re.search(r"HOOK_IDEA:\s*(.*)", m)
                
                topics.append({
                    "title": title.group(1).strip() if title else "AI Breakthrough",
                    "category": category.group(1).strip() if category else "AI & Tech",
                    "why": why.group(1).strip() if why else "High engagement potential in Sri Lanka.",
                    "hook": hook.group(1).strip() if hook else ""
                })
            
            return {
                "success": True,
                "topics": topics,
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

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Shehan Nadeesha | Studio Pro</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Marked.js for markdown rendering -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/11.1.1/marked.min.js"></script>
<style>
    :root[data-theme="dark"] {
        --bg-base: #0B0D11;
        --bg-surface: #12151C;
        --bg-card: #181C26;
        --bg-card-hover: #1E2330;
        --border-subtle: rgba(255, 255, 255, 0.08);
        --border-hover: rgba(255, 255, 255, 0.16);
        --text-primary: #F3F4F6;
        --text-secondary: #A0AEC0;
        --text-muted: #718096;
        --accent-blue: #3B82F6;
        --accent-blue-glow: rgba(59, 130, 246, 0.25);
        --accent-emerald: #10B981;
        --accent-cyan: #06B6D4;
        --accent-amber: #F59E0B;
        --doc-bg: #131722;
        --doc-heading: #FFFFFF;
        --doc-code-bg: #0C0F17;
        --toast-bg: #1E293B;
    }

    :root[data-theme="light"] {
        --bg-base: #F8FAFC;
        --bg-surface: #FFFFFF;
        --bg-card: #F1F5F9;
        --bg-card-hover: #E2E8F0;
        --border-subtle: rgba(0, 0, 0, 0.08);
        --border-hover: rgba(0, 0, 0, 0.16);
        --text-primary: #0F172A;
        --text-secondary: #475569;
        --text-muted: #94A3B8;
        --accent-blue: #2563EB;
        --accent-blue-glow: rgba(37, 99, 235, 0.2);
        --accent-emerald: #059669;
        --accent-cyan: #0891B2;
        --accent-amber: #D97706;
        --doc-bg: #FFFFFF;
        --doc-heading: #0F172A;
        --doc-code-bg: #F1F5F9;
        --toast-bg: #0F172A;
    }

    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        user-select: none;
    }

    body {
        /* Windows Native Sinhala Rendering Stack: Nirmala UI and Iskoola Pota handle complex ligatures perfectly */
        font-family: 'Plus Jakarta Sans', 'Nirmala UI', 'Iskoola Pota', 'Segoe UI', sans-serif;
        background: var(--bg-base);
        color: var(--text-primary);
        height: 100vh;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        transition: background-color 0.2s ease, color 0.2s ease;
        text-rendering: optimizeLegibility;
        -webkit-font-smoothing: antialiased;
    }

    .topbar {
        height: 52px;
        background: var(--bg-surface);
        border-bottom: 1px solid var(--border-subtle);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 20px;
        flex-shrink: 0;
    }

    .brand-cluster {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-avatar {
        width: 30px;
        height: 30px;
        border-radius: 6px;
        background: var(--bg-card);
        border: 1px solid var(--border-hover);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 12px;
        color: var(--accent-blue);
        letter-spacing: 0.5px;
    }

    .brand-info h1 {
        font-size: 13px;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: -0.2px;
    }

    .brand-info p {
        font-size: 10.5px;
        color: var(--text-muted);
        font-weight: 500;
    }

    .telemetry-cluster {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .telemetry-chip {
        display: flex;
        align-items: center;
        gap: 7px;
        background: var(--bg-base);
        border: 1px solid var(--border-subtle);
        padding: 5px 10px;
        border-radius: 6px;
        font-size: 11px;
        color: var(--text-secondary);
        font-weight: 500;
        font-family: 'JetBrains Mono', monospace;
    }

    .status-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: var(--accent-emerald);
    }

    .theme-segmented {
        display: flex;
        background: var(--bg-base);
        border: 1px solid var(--border-subtle);
        border-radius: 6px;
        padding: 2px;
        gap: 2px;
    }

    .theme-btn {
        background: transparent;
        border: none;
        color: var(--text-muted);
        padding: 4px 8px;
        border-radius: 4px;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 5px;
        font-size: 11px;
        font-weight: 600;
        transition: all 0.15s ease;
    }

    .theme-btn:hover {
        color: var(--text-primary);
    }

    .theme-btn.active {
        background: var(--bg-surface);
        color: var(--text-primary);
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }

    .icon-svg {
        width: 14px;
        height: 14px;
        stroke: currentColor;
        stroke-width: 2;
        fill: none;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .app-shell {
        display: flex;
        flex: 1;
        height: calc(100vh - 52px);
        overflow: hidden;
    }

    .sidebar {
        width: 240px;
        background: var(--bg-surface);
        border-right: 1px solid var(--border-subtle);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 14px 10px;
        flex-shrink: 0;
    }

    .nav-group-label {
        font-size: 10px;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: var(--text-muted);
        font-weight: 700;
        padding: 8px 10px 6px 10px;
    }

    .nav-list {
        display: flex;
        flex-direction: column;
        gap: 2px;
        list-style: none;
    }

    .nav-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 10px;
        border-radius: 6px;
        font-size: 12.5px;
        font-weight: 600;
        color: var(--text-secondary);
        cursor: pointer;
        transition: all 0.15s ease;
        border: 1px solid transparent;
    }

    .nav-item:hover {
        background: var(--bg-card);
        color: var(--text-primary);
    }

    .nav-item.active {
        background: rgba(59, 130, 246, 0.1);
        color: var(--accent-blue);
        border-color: rgba(59, 130, 246, 0.25);
    }

    .sidebar-footer {
        border-top: 1px solid var(--border-subtle);
        padding-top: 10px;
    }

    .vault-btn {
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 8px 10px;
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 6px;
        color: var(--text-secondary);
        font-size: 11.5px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.15s ease;
    }

    .vault-btn:hover {
        background: var(--bg-card-hover);
        color: var(--text-primary);
        border-color: var(--border-hover);
    }

    .content-area {
        flex: 1;
        overflow-y: auto;
        padding: 24px 30px;
        background: var(--bg-base);
    }

    .view-panel {
        display: none;
        max-width: 1040px;
        margin: 0 auto;
    }

    .view-panel.active {
        display: block;
    }

    .panel-header {
        margin-bottom: 20px;
    }

    .panel-header h2 {
        font-size: 20px;
        font-weight: 700;
        letter-spacing: -0.4px;
        color: var(--text-primary);
        margin-bottom: 4px;
    }

    .panel-header p {
        font-size: 13px;
        color: var(--text-secondary);
    }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 20px;
    }

    .metric-card {
        background: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 8px;
        padding: 14px 16px;
    }

    .metric-card .label {
        font-size: 10.5px;
        color: var(--text-muted);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 4px;
    }

    .metric-card .val {
        font-size: 16px;
        font-weight: 700;
        color: var(--text-primary);
        font-family: 'JetBrains Mono', monospace;
    }

    .metric-card .sub {
        font-size: 11px;
        color: var(--accent-emerald);
        margin-top: 4px;
        font-weight: 500;
    }

    .action-card {
        background: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 8px;
        padding: 18px;
        margin-bottom: 20px;
    }

    .input-row {
        display: flex;
        gap: 10px;
        margin-top: 12px;
    }

    .field-group {
        display: flex;
        flex-direction: column;
        gap: 6px;
        flex: 1;
    }

    .field-label {
        font-size: 11.5px;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .text-input, .select-input {
        background: var(--bg-base);
        border: 1px solid var(--border-subtle);
        color: var(--text-primary);
        padding: 9px 12px;
        border-radius: 6px;
        font-size: 13px;
        font-family: inherit;
        outline: none;
        transition: border-color 0.15s ease;
        user-select: text;
    }

    .text-input:focus, .select-input:focus {
        border-color: var(--accent-blue);
        box-shadow: 0 0 0 2px var(--accent-blue-glow);
    }

    .primary-btn {
        background: var(--accent-blue);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: white;
        font-weight: 600;
        font-size: 13px;
        padding: 0 16px;
        border-radius: 6px;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 8px;
        transition: all 0.15s ease;
        height: 38px;
        margin-top: auto;
        white-space: nowrap;
    }

    .primary-btn:hover {
        opacity: 0.9;
    }

    .primary-btn:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }

    .topics-grid {
        display: flex;
        flex-direction: column;
        gap: 10px;
    }

    .topic-card {
        background: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 8px;
        padding: 16px 18px;
        transition: all 0.15s ease;
    }

    .topic-card:hover {
        border-color: var(--border-hover);
        background: var(--bg-card);
    }

    .topic-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 8px;
    }

    .topic-category-badge {
        font-size: 10px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        padding: 3px 8px;
        border-radius: 4px;
        background: rgba(59, 130, 246, 0.1);
        color: var(--accent-blue);
        border: 1px solid rgba(59, 130, 246, 0.2);
    }

    .topic-title {
        font-size: 14.5px;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1.45;
        margin-top: 4px;
        user-select: text;
    }

    .topic-why {
        font-size: 12.5px;
        color: var(--text-secondary);
        line-height: 1.55;
        margin-bottom: 12px;
        user-select: text;
    }

    .topic-hook-box {
        background: var(--bg-base);
        border-left: 2px solid var(--accent-cyan);
        padding: 8px 12px;
        border-radius: 0 4px 4px 0;
        font-size: 12.5px;
        color: var(--text-primary);
        margin-bottom: 12px;
        user-select: text;
    }

    .topic-actions {
        display: flex;
        gap: 8px;
        border-top: 1px solid var(--border-subtle);
        padding-top: 10px;
    }

    .action-pill {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        color: var(--text-primary);
        font-size: 11px;
        font-weight: 600;
        padding: 5px 10px;
        border-radius: 4px;
        cursor: pointer;
        transition: all 0.15s ease;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .action-pill:hover {
        background: var(--bg-card-hover);
        border-color: var(--border-hover);
    }

    .action-pill.primary {
        background: rgba(59, 130, 246, 0.12);
        color: var(--accent-blue);
        border-color: rgba(59, 130, 246, 0.3);
    }

    .doc-deck {
        background: var(--doc-bg);
        border: 1px solid var(--border-subtle);
        border-radius: 10px;
        overflow: hidden;
        margin-top: 22px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
    }

    .doc-topbar {
        background: var(--bg-surface);
        border-bottom: 1px solid var(--border-subtle);
        padding: 10px 18px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .doc-meta {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .doc-status-badge {
        font-size: 10.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        padding: 3px 8px;
        border-radius: 4px;
        background: rgba(16, 185, 129, 0.1);
        color: var(--accent-emerald);
        border: 1px solid rgba(16, 185, 129, 0.25);
    }

    .doc-actions-cluster {
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .doc-view-toggle {
        display: flex;
        background: var(--bg-base);
        border: 1px solid var(--border-subtle);
        border-radius: 6px;
        padding: 2px;
        gap: 2px;
    }

    .doc-toggle-btn {
        background: transparent;
        border: none;
        color: var(--text-muted);
        padding: 4px 8px;
        border-radius: 4px;
        cursor: pointer;
        font-size: 11px;
        font-weight: 600;
        transition: all 0.15s ease;
    }

    .doc-toggle-btn.active {
        background: var(--bg-surface);
        color: var(--text-primary);
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }

    .doc-scroll-viewport {
        max-height: 580px;
        overflow-y: auto;
        padding: 30px 36px;
    }

    .rich-document {
        max-width: 860px;
        margin: 0 auto;
        font-family: 'Plus Jakarta Sans', 'Nirmala UI', 'Iskoola Pota', 'Segoe UI', sans-serif;
        font-size: 14.5px;
        line-height: 1.85;
        color: var(--text-primary);
        user-select: text;
        text-rendering: optimizeLegibility;
    }

    .rich-document h1 {
        font-size: 22px;
        font-weight: 800;
        letter-spacing: -0.4px;
        color: var(--doc-heading);
        margin: 10px 0 16px 0;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--border-subtle);
    }

    .rich-document h2 {
        font-size: 16.5px;
        font-weight: 700;
        color: var(--doc-heading);
        margin: 28px 0 12px 0;
    }

    .rich-document h3 {
        font-size: 13.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: var(--accent-blue);
        margin: 22px 0 8px 0;
    }

    .rich-document p {
        margin-bottom: 14px;
        color: var(--text-primary);
    }

    .rich-document strong {
        color: var(--doc-heading);
        font-weight: 700;
    }

    .rich-document ul, .rich-document ol {
        margin: 10px 0 16px 22px;
    }

    .rich-document li {
        margin-bottom: 8px;
        color: var(--text-primary);
        padding-left: 4px;
    }

    .rich-document blockquote {
        background: rgba(59, 130, 246, 0.05);
        border-left: 3px solid var(--accent-blue);
        padding: 12px 18px;
        border-radius: 0 8px 8px 0;
        margin: 16px 0;
        color: var(--text-primary);
        font-style: normal;
    }

    .rich-document pre {
        background: var(--doc-code-bg);
        border: 1px solid var(--border-subtle);
        border-radius: 6px;
        padding: 14px;
        overflow-x: auto;
        font-family: 'JetBrains Mono', monospace;
        font-size: 12.5px;
        margin: 14px 0;
        color: #93C5FD;
        line-height: 1.5;
    }

    .script-cue-pill {
        display: inline-block;
        background: rgba(6, 182, 212, 0.1);
        border: 1px solid rgba(6, 182, 212, 0.25);
        color: var(--accent-cyan);
        padding: 1px 7px;
        border-radius: 4px;
        font-size: 11.5px;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        margin: 0 3px;
        vertical-align: baseline;
    }

    .script-timestamp-pill {
        display: inline-block;
        background: rgba(245, 158, 11, 0.1);
        border: 1px solid rgba(245, 158, 11, 0.25);
        color: var(--accent-amber);
        padding: 1px 7px;
        border-radius: 4px;
        font-size: 11px;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        margin-right: 6px;
    }

    .raw-document {
        display: none;
        font-family: 'JetBrains Mono', monospace;
        font-size: 12.5px;
        line-height: 1.6;
        color: var(--text-secondary);
        white-space: pre-wrap;
        user-select: text;
    }

    .toast {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background: var(--toast-bg);
        border: 1px solid var(--border-hover);
        color: white;
        padding: 8px 14px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 600;
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        display: none;
        align-items: center;
        gap: 8px;
        z-index: 1000;
    }
</style>
</head>
<body>

    <header class="topbar">
        <div class="brand-cluster">
            <div class="brand-avatar">SN</div>
            <div class="brand-info">
                <h1>Shehan Nadeesha | AI & Tech</h1>
                <p>Social Strategy & Automation Suite</p>
            </div>
        </div>

        <div class="telemetry-cluster">
            <div class="theme-segmented">
                <button class="theme-btn active" id="btnThemeDark" onclick="setTheme('dark')">
                    <svg class="icon-svg" viewBox="0 0 24 24"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                    <span>Dark</span>
                </button>
                <button class="theme-btn" id="btnThemeLight" onclick="setTheme('light')">
                    <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                    <span>Light</span>
                </button>
            </div>

            <div class="telemetry-chip">
                <span class="status-dot"></span>
                <span>Active Pool: 3 Models</span>
            </div>
            <div class="telemetry-chip">
                <span>Free Tier</span>
            </div>
        </div>
    </header>

    <div class="app-shell">
        
        <aside class="sidebar">
            <div>
                <div class="nav-group-label">Intelligence</div>
                <ul class="nav-list">
                    <li class="nav-item active" onclick="switchTab('scout')">
                        <svg class="icon-svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
                        <span>Viral Trends Scout</span>
                    </li>
                </ul>

                <div class="nav-group-label" style="margin-top: 16px;">Generation Engines</div>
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
            </div>

            <div class="sidebar-footer">
                <button class="vault-btn" onclick="openVault()">
                    <span>Outputs Directory</span>
                    <span id="vaultBadge" style="color: var(--text-muted); font-size: 11px;">0 files</span>
                </button>
            </div>
        </aside>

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
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <strong style="font-size: 13.5px;">Real-Time Trend Exploration</strong>
                            <p style="font-size: 12px; color: var(--text-secondary); margin-top: 2px;">
                                Generates 5 curated tech angles engineered for maximum retention.
                            </p>
                        </div>
                        <button class="primary-btn" id="scoutBtn" onclick="runScout()">
                            <span>Scout 5 Opportunities</span>
                        </button>
                    </div>
                </div>

                <div id="scoutResultsContainer" class="topics-grid">
                    <div style="text-align: center; padding: 40px 20px; color: var(--text-muted); border: 1px dashed var(--border-subtle); border-radius: 8px; font-size: 13px;">
                        Click "Scout 5 Opportunities" to analyze active angles.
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

                <!-- Document Deck for Shorts with Segmented Copy -->
                <div id="shortDocDeck" class="doc-deck" style="display: none;">
                    <div class="doc-topbar">
                        <div class="doc-meta">
                            <span class="doc-status-badge">Script Ready</span>
                            <span style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">60s Short Form</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill" onclick="copySegment('short', 'caption')">Copy Caption</button>
                            <button class="action-pill" onclick="copySegment('short', 'hashtags')">Copy Hashtags</button>
                            <button class="action-pill primary" onclick="copySegment('short', 'full')">Copy Full</button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnShortRich" onclick="toggleDocView('short', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnShortRaw" onclick="toggleDocView('short', 'raw')">Raw</button>
                            </div>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="shortRichView" class="rich-document"></div>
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
                            <span style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">Production Plan</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill primary" onclick="copySegment('youtube', 'full')">Copy Full Blueprint</button>
                            <div class="doc-view-toggle">
                                <button class="doc-toggle-btn active" id="btnYoutubeRich" onclick="toggleDocView('youtube', 'rich')">Reader</button>
                                <button class="doc-toggle-btn" id="btnYoutubeRaw" onclick="toggleDocView('youtube', 'raw')">Raw</button>
                            </div>
                        </div>
                    </div>
                    <div class="doc-scroll-viewport">
                        <div id="youtubeRichView" class="rich-document"></div>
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
                            <span style="font-size: 12px; font-weight: 600; color: var(--text-secondary);">Content Roadmap</span>
                        </div>
                        <div class="doc-actions-cluster">
                            <button class="action-pill primary" onclick="copySegment('series', 'full')">Copy Full Roadmap</button>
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

        </main>
    </div>

    <div id="toast" class="toast">
        <span id="toastMsg">Action completed</span>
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

    function showToast(msg) {
        const toast = document.getElementById('toast');
        document.getElementById('toastMsg').innerText = msg;
        toast.style.display = 'flex';
        setTimeout(() => { toast.style.display = 'none'; }, 2200);
    }

    function switchTab(tabName) {
        document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
        document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));

        const targetPanel = document.getElementById(`panel-${tabName}`);
        if (targetPanel) targetPanel.classList.add('active');

        const navIndex = { 'scout': 0, 'shorts': 1, 'youtube': 2, 'series': 3 }[tabName];
        if (navIndex !== undefined) {
            document.querySelectorAll('.nav-item')[navIndex].classList.add('active');
        }
    }

    function toggleDocView(section, view) {
        const richEl = document.getElementById(`${section}RichView`);
        const rawEl = document.getElementById(`${section}RawView`);
        const btnRich = document.getElementById(`btn${capitalize(section)}Rich`);
        const btnRaw = document.getElementById(`btn${capitalize(section)}Raw`);

        if (view === 'rich') {
            richEl.style.display = 'block';
            rawEl.style.display = 'none';
            btnRich.classList.add('active');
            btnRaw.classList.remove('active');
        } else {
            richEl.style.display = 'none';
            rawEl.style.display = 'block';
            btnRich.classList.remove('active');
            btnRaw.classList.add('active');
        }
    }

    function renderDocument(section, rawMarkdown) {
        docStore[section] = rawMarkdown;
        document.getElementById(`${section}RawView`).innerText = rawMarkdown;

        let parsedHtml = '';
        if (typeof marked !== 'undefined') {
            parsedHtml = marked.parse(rawMarkdown);
        } else {
            parsedHtml = `<pre>${rawMarkdown}</pre>`;
        }

        // Highlight cues and timestamps cleanly
        parsedHtml = parsedHtml.replace(/\\[(\\d+:\\d+\\s*-\\s*\\d+:\\d+)\\]/g, '<span class="script-timestamp-pill">[$1]</span>');
        parsedHtml = parsedHtml.replace(/\\[(Visual|B-Roll|Screen Action|Graphic|Cue):?\\s*([^\\]]+)\\]/gi, '<span class="script-cue-pill">[$1: $2]</span>');

        document.getElementById(`${section}RichView`).innerHTML = parsedHtml;
        document.getElementById(`${section}DocDeck`).style.display = 'block';
        toggleDocView(section, 'rich');
    }

    function copySegment(section, type) {
        const fullText = docStore[section];
        if (!fullText) return;

        if (type === 'full') {
            navigator.clipboard.writeText(fullText);
            showToast('Full blueprint copied to clipboard');
            return;
        }

        if (type === 'caption') {
            const match = fullText.match(/(?:Instagram & TikTok Caption|Caption)[:\s]*([\s\S]*?)(?=(?:12 Targeted Hashtags|Hashtags|###|$))/i);
            if (match && match[1].trim()) {
                navigator.clipboard.writeText(match[1].trim());
                showToast('Caption copied with emojis');
            } else {
                navigator.clipboard.writeText(fullText);
                showToast('Copied text');
            }
        }

        if (type === 'hashtags') {
            const match = fullText.match(/(?:12 Targeted Hashtags|Hashtags)[:\s]*([\s\S]*?)(?=(?:###|$))/i);
            if (match && match[1].trim()) {
                navigator.clipboard.writeText(match[1].trim());
                showToast('Hashtags copied to clipboard');
            } else {
                const tags = fullText.match(/#[A-Za-z0-9_]+/g);
                if (tags) {
                    navigator.clipboard.writeText(tags.join(' '));
                    showToast('Hashtags copied to clipboard');
                }
            }
        }
    }

    function capitalize(str) {
        return str.charAt(0).toUpperCase() + str.slice(1);
    }

    function sendToShorts(topic) {
        document.getElementById('shortTopicInput').value = topic;
        switchTab('shorts');
        showToast('Topic loaded into Short Form Studio');
    }

    function sendToYouTube(topic) {
        document.getElementById('youtubeTopicInput').value = topic;
        switchTab('youtube');
        showToast('Topic loaded into YouTube Architect');
    }

    function sendToSeries(topic) {
        document.getElementById('seriesTopicInput').value = topic;
        switchTab('series');
        showToast('Topic loaded into Series Architect');
    }

    async function runScout() {
        const btn = document.getElementById('scoutBtn');
        const container = document.getElementById('scoutResultsContainer');
        btn.disabled = true;
        btn.innerText = 'Scouting Trends...';

        container.innerHTML = `
            <div style="text-align: center; padding: 40px; color: var(--text-secondary); font-size: 13px;">
                Analyzing psychological triggers and querying model fallback pool...
            </div>
        `;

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
                        <div class="topic-title">${t.title}</div>
                        <div class="topic-why">${t.why}</div>
                        ${t.hook ? `<div class="topic-hook-box"><strong>Hook:</strong> ${t.hook}</div>` : ''}
                        <div class="topic-actions">
                            <button class="action-pill primary" onclick="sendToShorts('${escapeQuotes(t.title)}')">Create Short</button>
                            <button class="action-pill" onclick="sendToYouTube('${escapeQuotes(t.title)}')">YouTube Blueprint</button>
                            <button class="action-pill" onclick="sendToSeries('${escapeQuotes(t.title)}')">Plan Series</button>
                        </div>
                    `;
                    container.appendChild(card);
                });
                showToast('Scout completed: 5 topics discovered');
            } else {
                container.innerHTML = `<div class="rich-document">${res.raw || res.error}</div>`;
            }
        } catch (e) {
            container.innerHTML = `<div style="color: #EF4444; padding: 20px;">Error: ${e}</div>`;
        } finally {
            btn.disabled = false;
            btn.innerText = 'Scout 5 Opportunities';
            refreshVaultBadge();
        }
    }

    async function runShortScript() {
        const topic = document.getElementById('shortTopicInput').value.trim();
        const type = document.getElementById('shortTypeInput').value;
        if (!topic) { alert('Please enter a video topic.'); return; }

        const btn = document.getElementById('shortBtn');
        const deck = document.getElementById('shortDocDeck');
        const richView = document.getElementById('shortRichView');

        btn.disabled = true;
        btn.innerText = 'Generating...';
        deck.style.display = 'block';
        richView.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 40px 0;">Generating 60-second high-retention script with visual cues...</p>';

        try {
            const res = await pywebview.api.generate_short(topic, type);
            if (res.success) {
                renderDocument('short', res.content);
                showToast('Short script saved to outputs');
            } else {
                richView.innerHTML = `<p style="color: #EF4444;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #EF4444;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerText = 'Generate Script';
            refreshVaultBadge();
        }
    }

    async function runYouTubePlanner() {
        const topic = document.getElementById('youtubeTopicInput').value.trim();
        if (!topic) { alert('Please enter a YouTube topic.'); return; }

        const btn = document.getElementById('youtubeBtn');
        const deck = document.getElementById('youtubeDocDeck');
        const richView = document.getElementById('youtubeRichView');

        btn.disabled = true;
        btn.innerText = 'Architecting Masterclass...';
        deck.style.display = 'block';
        richView.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 40px 0;">Generating full 10-12m breakdown, thumbnail strategy, and chapter scripts...</p>';

        try {
            const res = await pywebview.api.generate_youtube(topic);
            if (res.success) {
                renderDocument('youtube', res.content);
                showToast('YouTube blueprint saved to outputs');
            } else {
                richView.innerHTML = `<p style="color: #EF4444;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #EF4444;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerText = 'Architect YouTube Masterclass';
            refreshVaultBadge();
        }
    }

    async function runSeriesPlanner() {
        const topic = document.getElementById('seriesTopicInput').value.trim();
        const episodes = document.getElementById('seriesEpisodesInput').value;
        if (!topic) { alert('Please enter a series theme.'); return; }

        const btn = document.getElementById('seriesBtn');
        const deck = document.getElementById('seriesDocDeck');
        const richView = document.getElementById('seriesRichView');

        btn.disabled = true;
        btn.innerText = 'Planning Series...';
        deck.style.display = 'block';
        richView.innerHTML = `<p style="color: var(--text-secondary); text-align: center; padding: 40px 0;">Structuring ${episodes}-part retention series...</p>`;

        try {
            const res = await pywebview.api.generate_series(topic, episodes);
            if (res.success) {
                renderDocument('series', res.content);
                showToast('Series roadmap saved to outputs');
            } else {
                richView.innerHTML = `<p style="color: #EF4444;">Error: ${res.error}</p>`;
            }
        } catch (e) {
            richView.innerHTML = `<p style="color: #EF4444;">Error: ${e}</p>`;
        } finally {
            btn.disabled = false;
            btn.innerText = 'Architect Series';
            refreshVaultBadge();
        }
    }

    async function openVault() {
        await pywebview.api.open_vault();
        showToast('Outputs directory opened');
    }

    async function refreshVaultBadge() {
        try {
            const data = await pywebview.api.get_system_telemetry();
            document.getElementById('vaultBadge').innerText = `${data.vault_count} files`;
        } catch(e) {}
    }

    function escapeQuotes(str) {
        return str.replace(/'/g, "\\'").replace(/"/g, '&quot;');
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
        width=1240,
        height=820,
        min_size=(1050, 700),
        background_color='#0B0D11',
    )
    webview.start(debug=False)

if __name__ == "__main__":
    launch_desktop()
