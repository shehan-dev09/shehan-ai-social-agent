import os
import sys
from datetime import datetime
from colorama import Fore, Style
from config.settings import MODEL_FALLBACK_POOL, get_gemini_model_instance
from core.prompts import get_short_form_prompt, get_viral_topic_scout_prompt

class ViralContentGenerator:
    """
    Enterprise-ready content generator with real-time stream processing,
    automated multi-model fallback, and viral topic scouting.
    """
    
    def __init__(self):
        self.output_dir = "outputs"
        os.makedirs(self.output_dir, exist_ok=True)

    def scout_trending_topics(self) -> str:
        """
        Scouts and suggests 5 highly viral topics tailored for the Sri Lankan audience.
        """
        prompt = get_viral_topic_scout_prompt()
        
        for model_name in MODEL_FALLBACK_POOL:
            try:
                model = get_gemini_model_instance(model_name)
                response = model.generate_content(prompt)
                if response.text:
                    return response.text
            except Exception:
                continue
                
        return "❌ Error: Could not scout topics. Please check your API key and connection."

    def generate_short_video_script_stream(self, topic: str, video_type: str = "Viral Tip") -> str:
        """
        Streams generated script tokens directly to stdout with fallback resiliency.
        """
        prompt = get_short_form_prompt(topic=topic, video_type=video_type)
        last_error = None
        
        for model_name in MODEL_FALLBACK_POOL:
            try:
                print(Fore.CYAN + f"\n[*] Connecting to engine: {model_name}...")
                model = get_gemini_model_instance(model_name)
                
                response = model.generate_content(prompt, stream=True)
                
                print(Fore.GREEN + f"[✔] Stream opened with {model_name}. Generating live:\n")
                print(Fore.WHITE + Style.BRIGHT + "=" * 60)
                
                full_content = []
                for chunk in response:
                    if chunk.text:
                        sys.stdout.write(chunk.text)
                        sys.stdout.flush()
                        full_content.append(chunk.text)
                        
                print(Fore.WHITE + Style.BRIGHT + "\n" + "=" * 60 + "\n")
                return "".join(full_content)
                
            except Exception as e:
                last_error = e
                print(Fore.YELLOW + f"\n[!] Model {model_name} encountered an issue: {e}")
                print(Fore.YELLOW + "[!] Failing over to next engine candidate...")
                continue
                
        return f"❌ Error: Generation failed across all models. Last issue: {str(last_error)}"

    def save_script_to_file(self, content: str, topic: str) -> str:
        """
        Saves the generated script as a Markdown file.
        """
        safe_topic = "".join(c for c in topic if c.isalnum() or c in (" ", "_", "-")).rstrip()
        safe_topic = safe_topic.replace(" ", "_").lower()[:30]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        filename = f"script_{safe_topic}_{timestamp}.md"
        file_path = os.path.join(self.output_dir, filename)
        
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
            
        return file_path