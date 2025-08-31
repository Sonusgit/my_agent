"""
Setup Script for Local AI Agent (SIMPLIFIED WORKING VERSION)
File Name: setup.py

Virtual environment aur essential dependencies install karta hai
"""

import subprocess
import sys
import os
import platform
from pathlib import Path

def print_message(message, status="INFO"):
    """Messages print karta hai"""
    icons = {"INFO": "ℹ️", "SUCCESS": "✅", "ERROR": "❌", "WARNING": "⚠️"}
    print(f"{icons.get(status, 'ℹ️')} {message}")

def check_python():
    """Python version check"""
    print_message("Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_message(f"Python 3.8+ required. Current: {version.major}.{version.minor}", "ERROR")
        return False
    
    print_message(f"Python {version.major}.{version.minor} ✓", "SUCCESS")
    return True

def create_venv():
    """Virtual environment create karta hai"""
    print_message("Creating virtual environment...")
    
    try:
        subprocess.run([sys.executable, "-m", "venv", "ai_agent_env"], check=True)
        print_message("Virtual environment created ✓", "SUCCESS")
        
        # Print activation instructions
        system_os = platform.system().lower()
        print_message("Activation instructions:", "INFO")
        
        if "windows" in system_os:
            print("   ai_agent_env\\Scripts\\activate")
        else:
            print("   source ai_agent_env/bin/activate")
        
        return True
        
    except Exception as e:
        print_message(f"Virtual environment creation failed: {e}", "ERROR")
        return False

def install_deps():
    """Essential dependencies install karta hai"""
    print_message("Installing dependencies...")
    
    # Essential packages only
    packages = [
        "ollama>=0.2.0",
        "streamlit>=1.25.0", 
        "pandas>=1.5.0",
        "requests>=2.28.0"
    ]
    
    system_os = platform.system().lower()
    
    # Get pip path
    if "windows" in system_os:
        pip_path = "ai_agent_env\\Scripts\\pip.exe"
    else:
        pip_path = "ai_agent_env/bin/pip"
    
    try:
        # Upgrade pip first
        subprocess.run([pip_path, "install", "--upgrade", "pip"], check=True)
        
        # Install packages one by one
        for package in packages:
            print_message(f"Installing {package}...")
            subprocess.run([pip_path, "install", package], check=True)
        
        print_message("Dependencies installed ✓", "SUCCESS")
        return True
        
    except Exception as e:
        print_message(f"Installation failed: {e}", "ERROR")
        return False

def create_directories():
    """Required directories create karta hai"""
    print_message("Creating project directories...")
    
    dirs = ['projects', 'cache', 'logs', 'temp']
    
    try:
        for directory in dirs:
            Path(directory).mkdir(exist_ok=True)
        
        print_message("Directories created ✓", "SUCCESS")
        return True
        
    except Exception as e:
        print_message(f"Directory creation failed: {e}", "ERROR")
        return False

def check_files():
    """Required files check karta hai"""
    print_message("Checking required files...")
    
    required_files = ['agent.py', 'config.py', 'utils.py', 'run.py']
    missing_files = []
    
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print_message(f"Missing files: {', '.join(missing_files)}", "ERROR")
        return False
    
    print_message("All files present ✓", "SUCCESS")
    return True

def print_ollama_instructions():
    """Ollama installation instructions"""
    print_message("Ollama Setup Instructions:", "INFO")
    print("1. Visit: https://ollama.ai")
    print("2. Download for your operating system")
    print("3. Install Ollama")
    print("4. Open new terminal and run:")
    print("   ollama pull llama3.1:8b")
    print("5. Wait for download (4.7GB)")
    print()

def print_final_instructions():
    """Final setup instructions"""
    print_message("Setup Complete! Next Steps:", "SUCCESS")
    print()
    print("1. 🔄 Activate virtual environment:")
    
    system_os = platform.system().lower()
    if "windows" in system_os:
        print("   ai_agent_env\\Scripts\\activate")
    else:
        print("   source ai_agent_env/bin/activate")
    
    print()
    print("2. 🚀 Start AI Agent:")
    print("   python run.py")
    print()
    print("3. 🌐 Browser mein open hoga:")
    print("   http://localhost:8501")
    print()
    print("4. 📁 Files upload karo aur coding start karo!")
    print()

def main():
    """Main setup function"""
    print("=" * 50)
    print("🤖 LOCAL AI AGENT SETUP")
    print("=" * 50)
    print()
    
    # Step 1: Check Python
    if not check_python():
        return False
    
    # Step 2: Check files
    if not check_files():
        print_message("Please copy all required files first!", "ERROR")
        return False
    
    # Step 3: Create virtual environment
    if not create_venv():
        return False
    
    # Step 4: Install dependencies
    if not install_deps():
        return False
    
    # Step 5: Create directories
    if not create_directories():
        return False
    
    # Step 6: Print Ollama instructions
    print_ollama_instructions()
    
    # Step 7: Final instructions
    print_final_instructions()
    
    print_message("🎉 Setup successful! Ready to code!", "SUCCESS")
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Setup cancelled.")
    except Exception as e:
        print_message(f"Setup error: {e}", "ERROR")