import requests
import sys
from datetime import datetime

# Terminal colors
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# API endpoints
BACKEND_URL = "http://localhost:8080/api/recipes"

def print_banner():
    print(f"""
{Colors.BOLD}{Colors.CYAN}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        🍳  RECIPE AI ASSISTANT - TERMINAL UI  🍳          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}
    """)

def print_menu():
    print(f"{Colors.YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.END}")
    print(f"{Colors.BOLD}Select Mode:{Colors.END}")
    print(f"  {Colors.GREEN}1.{Colors.END} 📚 RAG Mode (Recipe Search)")
    print(f"  {Colors.GREEN}2.{Colors.END} 🤖 Agent Mode (Smart Assistant with Tools)")
    print(f"  {Colors.GREEN}3.{Colors.END} ❌ Exit")
    print(f"{Colors.YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.END}")

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=3)
        if response.status_code == 200:
            print(f"{Colors.GREEN}✓ Backend connected{Colors.END}\n")
            return True
    except:
        pass
    
    print(f"{Colors.RED}✗ Backend not responding!{Colors.END}")
    print(f"{Colors.YELLOW}Make sure Java backend is running on http://localhost:8080{Colors.END}\n")
    return False

def print_examples(mode):
    """Show example questions"""
    if mode == 'rag':
        examples = [
            "What Italian recipes do you have?",
            "Show me dessert recipes",
            "I need a chicken recipe",
            "What can I cook with pasta?"
        ]
    else:
        examples = [
            "What chicken recipes do you have?",
            "Convert 2 cups to ml",
            "What is 25 * 48?",
            "List recipe categories"
        ]
    
    print(f"\n{Colors.CYAN}💡 Example questions:{Colors.END}")
    for i, example in enumerate(examples, 1):
        print(f"   {Colors.BLUE}{i}.{Colors.END} {example}")
    print()

def ask_rag(question):
    """Ask question in RAG mode"""
    try:
        response = requests.post(
            f"{BACKEND_URL}/ask",
            json={"question": question},
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('answer', 'No answer received')
        else:
            return f"Error: {response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def chat_agent(message):
    """Chat with agent"""
    try:
        response = requests.post(
            f"{BACKEND_URL}/agent",
            json={"message": message},
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('response', 'No response received')
        else:
            return f"Error: {response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def chat_loop(mode):
    """Main chat loop"""
    mode_name = "RAG Mode" if mode == 'rag' else "Agent Mode"
    mode_emoji = "📚" if mode == 'rag' else "🤖"
    
    print(f"\n{Colors.BOLD}{Colors.GREEN}═══ {mode_emoji} {mode_name} ═══{Colors.END}")
    print(f"{Colors.YELLOW}Type 'back' to return to menu, 'exit' to quit{Colors.END}")
    
    print_examples(mode)
    
    message_count = 0
    
    while True:
        # User input
        try:
            user_input = input(f"\n{Colors.BOLD}{Colors.BLUE}You:{Colors.END} ").strip()
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            sys.exit(0)
        
        if not user_input:
            continue
        
        if user_input.lower() == 'exit':
            print("\n👋 Goodbye!")
            sys.exit(0)
        
        if user_input.lower() == 'back':
            return
        
        # Show thinking indicator
        print(f"\n{Colors.CYAN}🤔 Thinking...{Colors.END}", end='', flush=True)
        
        # Get response
        if mode == 'rag':
            answer = ask_rag(user_input)
        else:
            answer = chat_agent(user_input)
        
        # Clear thinking indicator
        print('\r' + ' ' * 20 + '\r', end='')
        
        # Show response
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"{Colors.BOLD}{Colors.GREEN}Assistant [{timestamp}]:{Colors.END}")
        print(f"{Colors.CYAN}{answer}{Colors.END}")
        
        message_count += 1
        
        # Divider
        print(f"\n{Colors.YELLOW}{'─' * 60}{Colors.END}")

def main():
    """Main function"""
    print_banner()
    
    # Check backend
    if not check_backend():
        print(f"{Colors.RED}Please start the backend server first:{Colors.END}")
        print(f"  cd ~/Desktop/recipe-assistant-java")
        print(f"  mvn spring-boot:run")
        sys.exit(1)
    
    while True:
        print_menu()
        
        try:
            choice = input(f"\n{Colors.BOLD}Enter your choice (1-3):{Colors.END} ").strip()
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            sys.exit(0)
        
        if choice == '1':
            chat_loop('rag')
        elif choice == '2':
            chat_loop('agent')
        elif choice == '3':
            print(f"\n{Colors.GREEN}Thanks for using Recipe AI Assistant! 👋{Colors.END}\n")
            sys.exit(0)
        else:
            print(f"{Colors.RED}Invalid choice. Please enter 1, 2, or 3.{Colors.END}")

if __name__ == "__main__":
    main()
