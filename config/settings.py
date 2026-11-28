"""
Configuration module for Shehan Nadeesha's Social Agent Studio.
Loads environment variables and sets up multi-model fallback pool.
"""

import os
import warnings
from dotenv import load_dotenv

# Suppress deprecation warnings
warnings.filterwarnings("ignore", category=FutureWarning)

load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
GOOGLE_API_KEY = GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set. Please set it in your .env file.")

# Active Model Pool for Fallback Architecture
# Prioritizes high-speed, available models with fallback to large reasoning models
ACTIVE_MODEL_POOL = [
    "models/gemini-flash-lite-latest",
    "models/gemini-3.8-flash",
    "models/gemini-flash-latest",
    "models/gemini-pro-latest",
    "models/gemma-4-26b-a4b-it"
]

# Generation Settings
DEFAULT_TEMPERATURE = 0.7
MAX_OUTPUT_TOKENS = 4096

# Storage Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUTS_DIR, exist_ok=True)
