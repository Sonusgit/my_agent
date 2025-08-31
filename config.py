"""
Configuration File for Local AI Agent (SIMPLIFIED WORKING VERSION)
File Name: config.py

Basic settings jo guaranteed work karengi
"""

import os
from pathlib import Path

# =================================
# Basic Agent Configuration
# =================================
AGENT_CONFIG = {
    'model': 'llama3.1:8b',           # AI model name
    'max_context_length': 8192,       # Context window
    'temperature': 0.7,               # Response creativity
    'max_tokens': 4096,               # Max response length
    'timeout': 120,                   # Timeout seconds
    'language': 'hindi'               # Response language
}

# =================================
# File Processing Settings
# =================================
FILE_CONFIG = {
    'max_file_size': 10 * 1024 * 1024,  # 10MB per file
    'max_files': 20,                     # Max files at once
    'chunk_size': 8000,                  # Characters per chunk
    'max_lines': 5000,                   # Lines per file
    
    # Supported file types
    'supported_extensions': [
        '.py', '.js', '.html', '.css', '.dart', '.json', 
        '.md', '.txt', '.java', '.cpp', '.c', '.php', '.rb'
    ]
}

# =================================  
# UI Configuration
# =================================
UI_CONFIG = {
    'page_title': 'Local AI Agent',
    'page_icon': '🤖',
    'layout': 'wide',
    'theme': 'light'
}

# =================================
# Storage Directories
# =================================
STORAGE_CONFIG = {
    'projects_dir': 'projects',
    'cache_dir': 'cache', 
    'logs_dir': 'logs',
    'temp_dir': 'temp'
}

# =================================
# Model Information
# =================================
MODEL_INFO = {
    'llama3.1:8b': {
        'ram_needed': '12GB',
        'download_size': '4.7GB',
        'good_for': '16GB RAM systems',
        'speed': 'Medium'
    },
    'codellama:7b': {
        'ram_needed': '10GB',
        'download_size': '3.8GB', 
        'good_for': 'Coding tasks',
        'speed': 'Fast'
    },
    'llama3.1:70b': {
        'ram_needed': '48GB',
        'download_size': '40GB',
        'good_for': '64GB+ RAM systems', 
        'speed': 'Slow but very smart'
    }
}

# =================================
# System Prompts
# =================================
SYSTEM_PROMPTS = {
    'default': """
Tum ek expert software developer ho jo Hindi mein help karta hai.
User ki coding problems solve karo aur practical solutions do.
""",
    
    'flutter': """
Tum ek expert Flutter developer ho. Dart language aur Flutter framework mein expert ho.
State management, API integration, UI/UX best practices jaante ho.
""",
    
    'python': """
Tum ek expert Python developer ho. Backend development, APIs, databases mein expert ho.
Django, Flask, FastAPI frameworks jaante ho.
""",
    
    'javascript': """
Tum ek expert JavaScript developer ho. Frontend aur backend dono mein expert ho.
React, Vue, Node.js, Express frameworks jaante ho.
"""
}

# =================================
# Error Messages (Hindi)
# =================================
ERROR_MESSAGES = {
    'model_not_found': '❌ AI model nahi mila. "ollama pull llama3.1:8b" run karo.',
    'ollama_not_running': '❌ Ollama service nahi chal rahi. "ollama serve" run karo.',
    'file_too_large': '❌ File bahut badi hai. 10MB se chhoti file use karo.',
    'too_many_files': '❌ Bahut files hain. Maximum 20 files allowed.',
    'processing_error': '❌ Processing error. Thoda wait karke try karo.',
    'network_error': '❌ Connection problem. Internet check karo.',
    'memory_error': '❌ Memory full. System restart karo.'
}

# =================================
# Success Messages (Hindi)  
# =================================
SUCCESS_MESSAGES = {
    'model_loaded': '✅ AI model ready!',
    'files_processed': '✅ Files successfully processed!',
    'project_saved': '✅ Project saved!',
    'project_loaded': '✅ Project loaded!',
    'agent_ready': '✅ Agent ready! Questions poocho.'
}

# =================================
# Auto Setup
# =================================
def setup_directories():
    """Required directories banata hai"""
    for directory in STORAGE_CONFIG.values():
        Path(directory).mkdir(exist_ok=True)

def validate_config():
    """Config validate karta hai"""
    errors = []
    
    # Check temperature range
    if not 0 <= AGENT_CONFIG['temperature'] <= 2:
        errors.append("Temperature 0-2 range mein hona chahiye")
    
    # Check chunk size
    if FILE_CONFIG['chunk_size'] < 1000:
        errors.append("Chunk size kam se kam 1000 hona chahiye")
    
    return errors

# Auto-run setup when imported
if __name__ != "__main__":
    setup_directories()
    config_errors = validate_config()
    
    if config_errors:
        print("⚠️ Config warnings:")
        for error in config_errors:
            print(f"  - {error}")

# =================================
# Export all configs
# =================================
__all__ = [
    'AGENT_CONFIG',
    'FILE_CONFIG',
    'UI_CONFIG', 
    'STORAGE_CONFIG',
    'MODEL_INFO',
    'SYSTEM_PROMPTS',
    'ERROR_MESSAGES',
    'SUCCESS_MESSAGES'
]