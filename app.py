import sys
from colorama import init, Fore, Style
from core.generator import ViralContentGenerator

init(autoreset=True)

def print_banner():
    print(Fore.CYAN + Style.BRIGHT + "=" * 65)
    print(Fore.GREEN + Style.BRIGHT + "   🚀 SHEHAN NADEESHA | AI & TECH - AUTONOMOUS VIRAL AGENT")
    print(Fore.YELLOW + "      Sri Lankan Social Media Growth & Script Engine")
    print(Fore.CYAN + Style.BRIGHT + "=" * 65 + "\n")

def main():
    print_banner()
    print(Fore.CYAN + "[*] Initializing AI Engine...")
    generator = ViralContentGenerator()
    print(Fore.GREEN + "[✔] AI Agent Ready!\n")
    
    while True:
        print(Fore.MAGENTA + Style.BRIGHT + "Choose Mode:")
        print("1. 🎯 Auto-Scout 5 Viral Topics for Sri Lanka (AI Recommends)")
        print("2. ✍️  Enter My Own Custom Topic")
        print("3. ❌ Exit")
        
        mode = input(Fore.YELLOW + "Select (1-3): ").strip()
        
        if mode == "3" or mode.lower() == "exit":
            print(Fore.RED + "\nKeep building your brand, Shehan! See you soon. 👋")
            sys.exit(0)
            
        topic = ""
        video_type = "Viral Tip"
        
        if mode == "1":
            print(Fore.CYAN + "\n[*] Scouting high-retention viral topics for Sri Lankan audience...")
            scouted_ideas = generator.scout_trending_topics()
            print(Fore.GREEN + "\n" + "=" * 60)
            print(Fore.WHITE + scouted_ideas)
            print(Fore.GREEN + "=" * 60 + "\n")
            
            topic = input(Fore.YELLOW + "👉 Copy/paste your chosen topic (or type a custom one from above): ").strip()
            if not topic:
                continue
                
        elif mode == "2":
            topic = input(Fore.YELLOW + "\n👉 Enter your Topic: ").strip()
            if not topic:
                continue
        else:
            print(Fore.RED + "Invalid choice! Please select 1, 2, or 3.\n")
            continue
            
        print(Fore.MAGENTA + "\nSelect Content Style:")
        print("1. Viral AI Tool / Secret")
        print("2. AI/ML Engineering Career / Roadmap")
        print("3. Tech Motivation / Coding Advice")
        style_choice = input(Fore.YELLOW + "Select (1-3) [Default 1]: ").strip()
        
        style_map = {
            "1": "Viral AI Tool / Secret",
            "2": "AI/ML Engineering Roadmap",
            "3": "Tech Motivation & Advice"
        }
        video_type = style_map.get(style_choice, "Viral AI Tool / Secret")
        
        print(Fore.CYAN + f"\n[*] Generating high-retention Sinhala script for: '{topic}'...")
        script = generator.generate_short_video_script_stream(topic=topic, video_type=video_type)
        
        saved_path = generator.save_script_to_file(content=script, topic=topic)
        print(Fore.YELLOW + f"[💾] Script saved successfully to: {saved_path}\n")
        print(Fore.CYAN + "-" * 65 + "\n")

if __name__ == "__main__":
    main()