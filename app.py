import sys
from colorama import init, Fore, Style
from core.generator import ViralContentGenerator

# Initialize Colorama for cross-platform colored terminal outputs
init(autoreset=True)

def print_banner():
    """Prints a styled CLI banner for Shehan's agent."""
    print(Fore.CYAN + Style.BRIGHT + "=" * 60)
    print(Fore.GREEN + Style.BRIGHT + "  🚀 SHEHAN NADEESHA | AI & TECH - VIRAL AGENT")
    print(Fore.YELLOW + "  Automated Sinhala Social Media Script Engine")
    print(Fore.CYAN + Style.BRIGHT + "=" * 60 + "\n")

def main():
    print_banner()
    
    # Initialize Generator Engine
    print(Fore.CYAN + "[*] Initializing AI Engine...")
    generator = ViralContentGenerator()
    print(Fore.GREEN + "[✔] AI Agent Ready!\n")
    
    while True:
        print(Fore.WHITE + "Enter a content topic (or type 'exit' to quit):")
        topic = input(Fore.YELLOW + "👉 Topic: ").strip()
        
        if topic.lower() == 'exit':
            print(Fore.RED + "\nExiting agent. Keep creating awesome content, Shehan! 👋")
            sys.exit(0)
            
        if not topic:
            print(Fore.RED + "Please provide a valid topic.\n")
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
        
        # Display the result in terminal
        print(Fore.GREEN + "\n" + "=" * 50)
        print(Fore.WHITE + script)
        print(Fore.GREEN + "=" * 50 + "\n")
        
        # Save output to Markdown file
        saved_path = generator.save_script_to_file(content=script, topic=topic)
        print(Fore.YELLOW + f"[💾] Script saved successfully to: {saved_path}\n")
        print(Fore.CYAN + "-" * 60 + "\n")

if __name__ == "__main__":
    main()