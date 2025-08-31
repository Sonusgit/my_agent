"""
Quick Start Script for Local AI Agent (SIMPLIFIED WORKING VERSION)
File Name: run.py

Agent ko start karne ke liye - Guaranteed working
"""

import subprocess
import sys
import os
import time
import platform
from pathlib import Path
import webbrowser

def print_message(message, status="INFO"):
    """Status messages print karta hai"""
    icons = {"INFO": "ℹ️", "SUCCESS": "✅", "ERROR": "❌", "WARNING": "⚠️", "PROGRESS": "🔄"}
    print(f"{icons.get(status, 'ℹ️')} {message}")

def check_venv():
    """Virtual environment check karta hai"""
    # Check if in virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print_message("Virtual environment active ✓", "SUCCESS")
        return True
    
    # Check if venv exists
    if Path("ai_agent_env").exists():
        print_message("Virtual environment found but not active!", "WARNING")
        
        system_os = platform.system().lower()
        print("Activate karo:")
        if "windows" in system_os:
            print("   ai_agent_env\\Scripts\\activate")
        else:
            print("   source ai_agent_env/bin/activate")
        print("   python run.py")
        return False
    
    print_message("Virtual environment not found. Run: python setup.py", "ERROR")
    return False

def check_dependencies():
    """Essential dependencies check karta hai"""
    print_message("Checking dependencies...", "PROGRESS")
    
    required = ['ollama', 'streamlit']
    missing = []
    
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print_message(f"Missing: {', '.join(missing)}", "ERROR")
        print("Run: pip install ollama streamlit")
        return False
    
    print_message("Dependencies available ✓", "SUCCESS")
    return True

def check_ollama():
    """Ollama service check karta hai"""
    print_message("Checking Ollama...", "PROGRESS")
    
    try:
        # Check Ollama installation
        subprocess.run(["ollama", "--version"], check=True, capture_output=True)
        
        # Check if service running
        result = subprocess.run(["ollama", "list"], check=True, capture_output=True, text=True)
        
        if "llama3.1:8b" in result.stdout:
            print_message("Ollama + Model ready ✓", "SUCCESS")
            return True
        else:
            print_message("Model missing. Run: ollama pull llama3.1:8b", "WARNING")
            return True  # Service OK, just model missing
            
    except FileNotFoundError:
        print_message("Ollama not installed. Visit: https://ollama.ai", "ERROR")
        return False
    except subprocess.CalledProcessError:
        print_message("Ollama not running. Run: ollama serve", "WARNING") 
        
        # Try to start Ollama
        try:
            print_message("Trying to start Ollama...", "PROGRESS")
            subprocess.Popen(["ollama", "serve"], 
                           stdout=subprocess.DEVNULL, 
                           stderr=subprocess.DEVNULL)
            time.sleep(3)
            
            # Check again
            subprocess.run(["ollama", "list"], check=True, capture_output=True)
            print_message("Ollama started ✓", "SUCCESS")
            return True
        except:
            print_message("Auto-start failed. Manual start karo: ollama serve", "ERROR")
            return False

def check_files():
    """Required files check karta hai"""
    required = ['agent.py', 'config.py', 'utils.py']
    missing = [f for f in required if not Path(f).exists()]
    
    if missing:
        print_message(f"Missing files: {', '.join(missing)}", "ERROR")
        return False
    
    print_message("All files present ✓", "SUCCESS")
    return True

def start_agent():
    """Agent start karta hai"""
    print_message("Starting AI Agent...", "PROGRESS")
    
    try:
        # Find available port
        port = 8501
        import socket
        
        while port < 8510:  # Try multiple ports
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex(('localhost', port))
            sock.close()
            
            if result != 0:  # Port available
                break
            port += 1
        
        print_message(f"Starting on port {port}...", "SUCCESS")
        
        # Open browser after 3 seconds
        def open_browser():
            time.sleep(3)
            webbrowser.open(f"http://localhost:{port}")
        
        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()
        
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "agent.py",
            "--server.port", str(port),
            "--server.headless", "true"
        ])
        
    except KeyboardInterrupt:
        print_message("Agent stopped by user", "INFO")
    except Exception as e:
        print_message(f"Start failed: {e}", "ERROR")
        return False
    
    return True

def quick_test():
    """Quick functionality test"""
    print_message("Running quick test...", "PROGRESS")
    
    try:
        # Test imports
        import ollama, streamlit
        print_message("Imports working ✓", "SUCCESS")
        
        # Test Ollama connection
        models = ollama.list()
        print_message("Ollama connection ✓", "SUCCESS")
        
        # Test file system
        Path('projects').mkdir(exist_ok=True)
        print_message("File system ✓", "SUCCESS")
        
        print_message("All tests passed! Agent ready to run.", "SUCCESS")
        return True
        
    except Exception as e:
        print_message(f"Test failed: {e}", "ERROR")
        return False

def main():
    """Main function"""
    print("=" * 50)
    print("🤖 LOCAL AI AGENT - QUICK START")
    print("=" * 50)
    print()
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            quick_test()
            return
        elif sys.argv[1] == "--help":
            print("Usage:")
            print("  python run.py        # Normal start")
            print("  python run.py --test # Test functionality")
            return
    
    checks_passed = 0
    total_checks = 5
    
    # Check 1: Virtual environment
    if check_venv():
        checks_passed += 1
    
    # Check 2: Required files
    if check_files():
        checks_passed += 1
    
    # Check 3: Dependencies
    if check_dependencies():
        checks_passed += 1
    
    # Check 4: Ollama
    if check_ollama():
        checks_passed += 1
    
    print()
    print_message(f"Pre-flight checks: {checks_passed}/{total_checks}", 
                 "SUCCESS" if checks_passed >= 3 else "WARNING")
    
    if checks_passed < 3:
        print_message("Critical issues found. Fix them first:", "ERROR")
        print("1. Run: python setup.py")
        print("2. Install Ollama from ollama.ai") 
        print("3. Download model: ollama pull llama3.1:8b")
        return False
    
    # Start the agent
    print_message("Starting agent in 3 seconds...", "SUCCESS")
    time.sleep(3)
    
    return start_agent()

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            print("\n💡 Troubleshooting:")
            print("1. python setup.py")
            print("2. Install Ollama: https://ollama.ai")
            print("3. ollama pull llama3.1:8b")
            print("4. python run.py")
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Try: python setup.py")