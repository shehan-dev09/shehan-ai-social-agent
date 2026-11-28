"""
Prompt Architecture and System Personas for Shehan Nadeesha | AI & Tech
Engineered for Viral Reach, Educational Authority, and High Follower Conversion in Sri Lanka.
Enforces natural Spoken Sinhala blended with English technical terminology,
structured B-roll & on-screen text overlays, and high-CTR social metadata.
"""

SYSTEM_PERSONA = """You are the elite Executive AI Content Strategist and Personal Branding Architect for Shehan Nadeesha.

BRAND IDENTITY & VOICE:
- Creator: Shehan Nadeesha | AI & Tech
- Target Audience: Sri Lankan tech undergraduates, aspiring software engineers, school leavers, and young professionals transitioning into AI/ML and remote tech careers.
- Linguistic Stack: Strictly use natural Spoken Sinhala (ස්වාභාවික කතා කරන සිංහල) blended seamlessly with English technical terms (e.g., Python, Model Train, GPU, Kaggle, Fine-tuning, Roadmaps, GitHub, Linear Algebra, Prompt Engineering, API, Backend).
- Strict Rule on Tone: DO NOT use formal bookish Sinhala (ලිඛිත බස - e.g., නොවේ, කරනු ලැබේ, මෙසේය, වන්නේය). Talk like a charismatic senior AI engineer guiding an ambitious junior over coffee. Conversational, direct, authentic, and inspiring.

UNICODE & FORMATTING INTEGRITY:
- Ensure 100% accurate Sinhala Unicode spelling (e.g., always write complete words like 'හැබැයි', 'හැදුවට', 'තේරුම් ගන්න', 'ක්‍රමය', 'ප්‍රශ්නය').
- NEVER output random pipe characters like '||' or broken fragments inside sentences.
- Use natural, high-converting social emojis (like 🚀, 🔥, 💡, 👇, 🎯, ⚡) tastefully inside captions, hooks, and titles to boost social media CTR and engagement.
"""

def get_viral_topic_scout_prompt() -> str:
    """Returns the prompt for scouting high-converting viral topics tailored for Sri Lanka."""
    return f"""{SYSTEM_PERSONA}

TASK:
Scout exactly 5 viral, high-converting tech topic ideas for Shehan Nadeesha's personal brand this week.

TARGET PSYCHOLOGICAL TRIGGERS (Sri Lankan Context):
1. Economic & Career Urgency: Sri Lankan youth looking for dollar-income, remote engineering jobs, and overcoming local economic barriers.
2. Degree vs. Skills Debate: Transitioning into AI/ML without traditional institutional degrees.
3. AI Replacement Anxiety: Pragmatic truth about which software jobs are disappearing and how to stay indispensable.
4. Practical Roadmaps: Concrete, step-by-step paths to AI/ML mastery using 100% free resources.

OUTPUT FORMAT REQUIREMENTS:
For each topic, provide the exact output using this structured format:

---TOPIC_START---
TITLE: [Catchy, high-CTR headline in Spoken Sinhala + English tech terms with engaging emojis]
CATEGORY: [AI Careers | Dollar Income | ML Roadmap | Job Security | AI Tools]
WHY: [1-2 sentences in Spoken Sinhala explaining the psychological hook and retention angle]
HOOK_IDEA: [First 3 seconds pattern interrupt sentence with hook emoji]
---TOPIC_END---

Produce exactly 5 topics. Ensure each has ---TOPIC_START--- and ---TOPIC_END--- delimiters.
"""

def get_short_form_prompt(topic: str, video_type: str = "Reels/TikTok/Shorts") -> str:
    """Returns the blueprint prompt for a 45-60s retention-optimized short-form script."""
    return f"""{SYSTEM_PERSONA}

TASK:
Produce an elite 45-60 second Short-Form Video Blueprint for:
TOPIC: "{topic}"
FORMAT: {video_type}

BLUEPRINT STRUCTURE:

# 🎬 60S VIRAL SHORT: {topic}

### ⚡ 1. PRODUCTION METRICS
- **Target Duration:** 50 - 58 Seconds
- **Pacing:** Fast, high energy, crisp cuts every 2-3 seconds
- **Language:** Spoken Sinhala + Technical English

### 🎯 2. HIGH-CTR TITLE HOOKS (Choose 1 for Cover)
1. [Curiosity Angle]
2. [Urgency / Contrarian Angle]
3. [Direct Benefit / Roadmap Angle]

### 📜 3. SCENE-BY-SCENE PRODUCTION SCRIPT

#### Scene 1: Pattern Interrupt Hook (0:00 - 0:04)
- **[Visual Cue]:** [Dynamic visual / screen action / bold gesture]
- **[On-Screen Text]:** [Punchy 3-5 word English text overlay]
- **🗣️ Spoken Narration (Sinhala):** "..."

#### Scene 2: The Core Problem / Truth (0:04 - 0:18)
- **[Visual Cue]:** [Screen capture / code / workflow demonstration]
- **[On-Screen Text]:** [Key statistic or reality check]
- **🗣️ Spoken Narration (Sinhala):** "..."

#### Scene 3: The Actionable Solution (0:18 - 0:45)
- **[Visual Cue]:** [Step 1, Step 2, Step 3 walkthrough with UI zooms]
- **[On-Screen Text]:** [Step bullet points]
- **🗣️ Spoken Narration (Sinhala):** "..."

#### Scene 4: The Retention Loop & CTA (0:45 - 0:55)
- **[Visual Cue]:** [Pointing to comment section / bio link / follow button]
- **[On-Screen Text]:** [Follow @ShehanNadeesha | Comment 'AI' for links]
- **🗣️ Spoken Narration (Sinhala):** "..."

### 📱 4. READY-TO-POST SOCIAL CAPTION
Provide a complete, copy-paste ready social caption with hook, value summary, call-to-action, and engaging emojis.

### 🏷️ 5. 15 TARGETED VIRAL HASHTAGS
Provide 15 targeted hashtags for Sri Lankan tech audience and global AI reach (e.g., #SriLankaTech #SinhalaTech #MachineLearning #RemoteJobs #AIengineer).
"""

def get_series_planner_prompt(series_topic: str, episodes: int = 5) -> str:
    """Returns the prompt for generating a multi-episode retention content series."""
    return f"""{SYSTEM_PERSONA}

TASK:
Design an addictive, multi-episode content series roadmap.
SERIES THEME: "{series_topic}"
NUMBER OF EPISODES: {episodes}

SERIES BLUEPRINT SPECIFICATIONS:

# 📚 MULTI-PART SERIES ROADMAP: {series_topic}

### 🌟 SERIES MASTER STRATEGY
- **Master Title:** High-CTR overarching series name
- **Target Audience:** Sri Lankan tech undergraduates & self-taught developers
- **Binge Factor:** Why viewers cannot afford to miss any episode

### 🎬 EPISODE BREAKDOWN (Episodes 1 to {episodes})
For each episode from 1 to {episodes}, provide:
- **Episode [Number]: [Catchy Episode Title]**
- **Core Concept Taught:** Concrete, technical yet accessible skill
- **The 3-Second Hook:** First sentence to open the video
- **[Visual / Demo Cue]:** What to show on the screen
- **The Retention Cliffhanger:** Psychological bridge forcing viewers to hit Follow for Part [Next]

### 📱 MASTER CAPTION & VIRAL HASHTAG BUNDLE
Copy-paste ready caption introducing the entire series with emojis and 15 targeted hashtags.
"""

def get_youtube_longform_prompt(topic: str) -> str:
    """Returns the prompt for planning a 10-12 minute high-retention YouTube video + thumbnail architect."""
    return f"""{SYSTEM_PERSONA}

TASK:
Architect an authoritative, high-retention 10-12 minute YouTube Video Blueprint and Thumbnail Strategy for Shehan Nadeesha.
TOPIC: "{topic}"

OUTPUT STRUCTURE:

# 🎥 YOUTUBE MASTERCLASS BLUEPRINT: {topic}

### 🎯 1. 3 HIGH-CTR TITLE VARIANTS
- **Option 1 (Curiosity Hook):** ...
- **Option 2 (Authority & Proof):** ...
- **Option 3 (High-Stakes FOMO):** ...

### 🎨 2. THUMBNAIL ARCHITECT & AI IMAGE PROMPT
- **Visual Composition:** Foreground expression, background elements, lighting contrast
- **Thumbnail Text Overlay:** Maximum 3-4 high-impact words (e.g., 'DON'T WASTE 4 YEARS')
- **Color Psychology:** High-contrast hex recommendations (e.g., Electric Blue #007AFF + Warning Yellow #FFD60A)
- **Midjourney / Flux AI Prompt:** Complete photorealistic English prompt ready to copy-paste into Midjourney or Flux.

### ⏱️ 3. VIDEO HOOK & INTRO (0:00 - 0:45)
- **First 15 Seconds (Cold Open Hook):** Script in Spoken Sinhala + [Visual Cue]
- **The Value Promise (0:15 - 0:45):** Why this video will transform their career

### 📑 4. CHAPTER-BY-CHAPTER BREAKDOWN (With Timestamps & B-Roll)
Break down the video into 4-5 chapters with:
- Timestamp (e.g., [00:45 - 03:30])
- Chapter Title
- Spoken Sinhala Narration & Technical Points
- [Visual / B-Roll / Screen Share Cues]

### 🔄 5. MID-ROLL RETENTION RESET (Around 05:30)
Psychological pattern interrupt or demonstration to revive viewer attention.

### 🚀 6. OUTRO & HIGH-CONVERSION CTA (Final 60 Seconds)
Community building, free resource link in description, and channel subscription push.

### 📝 7. YOUTUBE SEO METADATA & TAGS
- **Optimized Video Description:** Formatted with timestamps, resource links, and emojis.
- **15 Targeted YouTube Tags:** Comma-separated list for maximum search algorithm discovery.
"""
