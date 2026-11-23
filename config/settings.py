import os
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("⚠️ GEMINI_API_KEY එක හම්බවුණේ නෑ! කරුණාකර .env file එක චෙක් කරන්න.")


genai.configure(api_key=GEMINI_API_KEY)


MODEL_NAME = "gemini-1.5-flash"

def get_gemini_model():
    return genai.GenerativeModel(
        model_name=MODEL_NAME,
        generation_config={
            "temperature": 0.7, 
            "top_p": 0.95,
            "max_output_tokens": 2048,
        }
    )