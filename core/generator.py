import os
import sys
from datetime import datetime
from colorama import Fore, Style
from config.settings import ACTIVE_MODEL_POOL, get_model_by_name
from core.prompts import (
    get_short_form_prompt, 
    get_viral_topic_scout_prompt,
    get_series_planner_prompt
)

class ViralContentGenerator:
    def __init__(self):
        self.output_dir = "outputs"
        os.makedirs(self.output_dir, exist_ok=True)

    def scout_trending_topics(self) -> str:
        prompt = get_viral_topic_scout_prompt()
        return self._execute_resilient_generation(prompt, "Scouting High-Value Sri Lankan Topics")

    def generate_short_video_script(self, topic: str, video_type: str = "Viral Tip") -> str:
        prompt = get_short_form_prompt(topic=topic, video_type=video_type)
        return self._execute_resilient_generation(prompt, f"Deep-Dive Blueprint: '{topic}'")

    def generate_series_plan(self, series_topic: str, episodes: int = 5) -> str:
        prompt = get_series_planner_prompt(series_topic=series_topic, episodes=episodes)
        return self._execute_resilient_generation(prompt, f"{episodes}-Part Content Series: '{series_topic}'")

    def _execute_resilient_generation(self, prompt: str, task_name: str) -> str:
        """
        Dynamically cycles through available free models.
        If a model hits 429 (Quota exceeded), it auto-fails over to the next candidate.
        """
        last_error = None
        
        for model_name in ACTIVE_MODEL_POOL:
            try:
                print(Fore.CYAN + f"\n[*] Trying Engine: {model_name}...")
                model = get_model_by_name(model_name)
                
                # Direct reliable generation
                response = model.generate_content(prompt)
                
                if response.text:
                    print(Fore.GREEN + f"[✔] Success with {model_name}!\n")
                    print(Fore.WHITE + Style.BRIGHT + "=" * 65)
                    print(response.text)
                    print(Fore.WHITE + Style.BRIGHT + "=" * 65 + "\n")
                    return response.text
                    
            except Exception as e:
                last_error = e
                # Check for 429 quota or any other model failure
                print(Fore.YELLOW + f"[!] {model_name} hit limit/issue. Auto-switching to backup engine...")
                continue
                
        error_msg = f"❌ All fallback models exhausted. Last error: {last_error}"
        print(Fore.RED + error_msg)
        return error_msg

    def save_script_to_file(self, content: str, topic: str) -> str:
        return self._save_file(content, topic, "script")

    def save_series_to_file(self, content: str, topic: str) -> str:
        return self._save_file(content, topic, "series")

    def _save_file(self, content: str, topic: str, prefix: str) -> str:
        safe_topic = "".join(c for c in topic if c.isalnum() or c in (" ", "_", "-")).rstrip()
        safe_topic = safe_topic.replace(" ", "_").lower()[:30]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        filename = f"{prefix}_{safe_topic}_{timestamp}.md"
        file_path = os.path.join(self.output_dir, filename)
        
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
            
        return file_path