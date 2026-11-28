import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("⚠️ GEMINI_API_KEY not found! Please check your .env file.")

genai.configure(api_key=GEMINI_API_KEY)

# Active models with massive free quotas (excluding the 20/day capped 3.8)
ACTIVE_MODEL_POOL = [
    "models/gemini-3.5-flash-lite",
    "models/gemini-3.5-flash",
    "models/gemini-flash-latest"
]

def get_model_by_name(model_name: str):
    """Returns configured generative model instance for a specific model."""
    return genai.GenerativeModel(
        model_name=model_name,
        generation_config={
            "temperature": 0.7,
            "top_p": 0.95,
            "max_output_tokens": 4096,
        }
    )