import sys
from colorama import init, Fore, Style
from core.generator import ViralContentGenerator

init(autoreset=True)

def print_banner():
    print(Fore.CYAN + Style.BRIGHT + "=" * 65)
    print(Fore.GREEN + Style.BRIGHT + "   🚀 SHEHAN NADEESHA | AI & TECH - AUTONOMOUS CONTENT AGENT")
    print(Fore.YELLOW + "      Real-Time Streaming Engine (Gemini 3.8 Flash)")
    print(Fore.CYAN + Style.BRIGHT + "=" * 65 + "\n")

def main():
    print_banner()
    print(Fore.CYAN + "[*] Initializing AI Engine...")
    generator = ViralContentGenerator()
    print(Fore.GREEN + "[✔] AI Agent Ready!\n")
    
    while True:
        print(Fore.MAGENTA + Style.BRIGHT + "Choose Engine Mode:")
        print("1. 🎯 Auto-Scout 5 High-Value Topics for Sri Lanka")
        print("2. ✍️  Generate Single Deep-Dive Video Blueprint")
        print("3. 🎬 Multi-Part Content Series Planner (Binge Growth)")
        print("4. ❌ Exit")
        
        mode = input(Fore.YELLOW + "Select (1-4): ").strip()
        
        if mode == "4" or mode.lower() == "exit":
            print(Fore.RED + "\nKeep building your brand, Shehan! 👋")
            sys.exit(0)
            
        # MODE 3: CONTENT SERIES PLANNER
        if mode == "3":
            print(Fore.CYAN + "\n=== 🎬 CONTENT SERIES ARCHITECT ===")
            series_topic = input(Fore.YELLOW + "👉 Enter Series Theme: ").strip()
            if not series_topic:
                continue
                
            ep_input = input(Fore.YELLOW + "👉 Number of Episodes (3 to 5) [Default 5]: ").strip()
            episodes = int(ep_input) if ep_input.isdigit() and 3 <= int(ep_input) <= 5 else 5
            
            series_plan = generator.generate_series_plan(series_topic=series_topic, episodes=episodes)
            saved_path = generator.save_series_to_file(content=series_plan, topic=series_topic)
            print(Fore.YELLOW + f"[💾] Series Blueprint saved to: {saved_path}\n")
            print(Fore.CYAN + "-" * 65 + "\n")
            continue
            
        # MODE 1: SCOUT TOPICS
        if mode == "1":
            scouted = generator.scout_trending_topics()
            topic = input(Fore.YELLOW + "👉 Choose or copy a topic from above: ").strip()
            if not topic:
                continue
        # MODE 2: CUSTOM TOPIC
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
        style_choice = input(Fore.YELLOW + "Select (1-3) [Default 1]: ").strip()
        
        style_map = {
            "1": "Practical AI Engineering Tool",
            "2": "AI/ML Career & Degree-Free Roadmap",
            "3": "High-Value Tech Motivation & Insights"
        }
        video_type = style_map.get(style_choice, "Practical AI Engineering Tool")
        
        script = generator.generate_short_video_script(topic=topic, video_type=video_type)
        saved_path = generator.save_script_to_file(content=script, topic=topic)
        print(Fore.YELLOW + f"[💾] Blueprint saved to: {saved_path}\n")
        print(Fore.CYAN + "-" * 65 + "\n")

if __name__ == "__main__":
    main()