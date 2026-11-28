import sys
import os
from colorama import init, Fore, Style
from core.generator import ViralContentGenerator, list_vault_files
from config.settings import OUTPUTS_DIR

init(autoreset=True)

def print_banner():
    print(Fore.CYAN + Style.BRIGHT + "=" * 68)
    print(Fore.GREEN + Style.BRIGHT + "   🚀 SHEHAN NADEESHA | AI & TECH - AUTONOMOUS CONTENT AGENT")
    print(Fore.YELLOW + "      Executive Multi-Engine Social Strategist (Gemini 2.5)")
    print(Fore.CYAN + Style.BRIGHT + "=" * 68 + "\n")

def main():
    print_banner()
    print(Fore.CYAN + "[*] Initializing AI Engine...")
    generator = ViralContentGenerator()
    print(Fore.GREEN + "[✔] AI Agent Ready!\n")
    
    while True:
        print(Fore.MAGENTA + Style.BRIGHT + "Choose Engine Mode:")
        print("1. 🎯 Auto-Scout 5 High-Value Topics for Sri Lanka")
        print("2. 📱 Generate 60s Viral Short Blueprint (Reels / TikTok / Shorts)")
        print("3. 🎥 Architect 10-12 Min YouTube Masterclass & Thumbnail Plan")
        print("4. 🎬 Multi-Part Content Series Planner (Binge Growth)")
        print("5. 📂 View Saved Blueprints in Outputs Vault")
        print("6. ❌ Exit")
        
        mode = input(Fore.YELLOW + "Select (1-6): ").strip()
        
        if mode == "6" or mode.lower() in ("exit", "quit", "q"):
            print(Fore.RED + "\nKeep building your brand, Shehan! 👋")
            sys.exit(0)
            
        # MODE 5: VIEW OUTPUTS VAULT
        if mode == "5":
            print(Fore.CYAN + "\n=== 📂 OUTPUTS VAULT ===")
            files = list_vault_files()
            if not files:
                print(Fore.YELLOW + "No blueprints found in outputs directory.\n")
            else:
                for idx, f in enumerate(files[:10], 1):
                    print(Fore.GREEN + f"{idx}. [{f['category']}] {f['title'][:55]} ({f['modified']})")
                print(Fore.WHITE + f"Total files: {len(files)} in {OUTPUTS_DIR}\n")
            print(Fore.CYAN + "-" * 68 + "\n")
            continue

        # MODE 4: CONTENT SERIES PLANNER
        if mode == "4":
            print(Fore.CYAN + "\n=== 🎬 CONTENT SERIES ARCHITECT ===")
            series_topic = input(Fore.YELLOW + "👉 Enter Series Theme: ").strip()
            if not series_topic:
                continue
                
            ep_input = input(Fore.YELLOW + "👉 Number of Episodes (3 to 7) [Default 5]: ").strip()
            episodes = int(ep_input) if ep_input.isdigit() and 3 <= int(ep_input) <= 7 else 5
            
            print(Fore.CYAN + f"[*] Architecting {episodes}-part episodic series for '{series_topic}'...")
            series_plan = generator.generate_series_plan(series_topic=series_topic, episodes=episodes)
            saved_path = generator.save_series_to_file(content=series_plan, topic=series_topic)
            print(Fore.YELLOW + f"[💾] Series Blueprint saved to: {saved_path}\n")
            print(Fore.CYAN + "-" * 68 + "\n")
            continue

        # MODE 3: YOUTUBE LONG-FORM MASTERCLASS
        if mode == "3":
            print(Fore.CYAN + "\n=== 🎥 YOUTUBE LONG-FORM MASTERCLASS ARCHITECT ===")
            yt_topic = input(Fore.YELLOW + "👉 Enter YouTube Concept / Roadmap: ").strip()
            if not yt_topic:
                continue
                
            print(Fore.CYAN + f"[*] Architecting complete 10-12 min masterclass & thumbnail strategy...")
            yt_plan = generator.generate_youtube_longform(topic=yt_topic)
            saved_path = generator.save_youtube_to_file(content=yt_plan, topic=yt_topic)
            print(Fore.YELLOW + f"[💾] YouTube Blueprint saved to: {saved_path}\n")
            print(Fore.CYAN + "-" * 68 + "\n")
            continue
            
        # MODE 1: SCOUT TOPICS
        if mode == "1":
            print(Fore.CYAN + "\n[*] Scouting 5 high-converting viral topics for Sri Lanka...")
            scouted = generator.scout_trending_topics()
            print(Fore.WHITE + "\n" + scouted + "\n")
            topic = input(Fore.YELLOW + "👉 Choose or copy a topic from above (or press Enter to skip): ").strip()
            if not topic:
                continue
        # MODE 2: CUSTOM TOPIC FOR SHORT
        elif mode == "2":
            topic = input(Fore.YELLOW + "\n👉 Enter Topic: ").strip()
            if not topic:
                continue
        else:
            print(Fore.RED + "Invalid choice!\n")
            continue
            
        print(Fore.MAGENTA + "\nSelect Content Style:")
        print("1. Practical AI Engineering Tool / Secret")
        print("2. AI/ML Career & Degree-Free Roadmap")
        print("3. High-Value Tech Motivation & Insights")
        print("4. Deep Dive Technical Breakdown")
        style_choice = input(Fore.YELLOW + "Select (1-4) [Default 1]: ").strip()
        
        style_map = {
            "1": "Practical AI Engineering Tool",
            "2": "AI/ML Career & Degree-Free Roadmap",
            "3": "High-Value Tech Motivation & Insights",
            "4": "Deep Dive Technical Breakdown"
        }
        video_type = style_map.get(style_choice, "Practical AI Engineering Tool")
        
        print(Fore.CYAN + f"[*] Generating 60s viral script for '{topic}' ({video_type})...")
        script = generator.generate_short_video_script(topic=topic, video_type=video_type)
        saved_path = generator.save_script_to_file(content=script, topic=topic)
        print(Fore.YELLOW + f"[💾] Blueprint saved to: {saved_path}\n")
        print(Fore.CYAN + "-" * 68 + "\n")

if __name__ == "__main__":
    main()
