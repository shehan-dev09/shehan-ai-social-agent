import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("⚠️ GEMINI_API_KEY not found! Please check your .env file.")

genai.configure(api_key=GEMINI_API_KEY)

# Google explicitly recommended active models for new accounts
MODEL_FALLBACK_POOL = [
    "models/gemini-3.8-flash",
    "models/gemini-3.5-flash-lite"
]

def get_gemini_model_instance(model_name: str):
    """
    Creates and returns a GenerativeModel instance with proper model prefix.
    """
    return genai.GenerativeModel(
        model_name=model_name,
        generation_config={
            "temperature": 0.7,
            "top_p": 0.95,
            "max_output_tokens": 1500,
        }
    )