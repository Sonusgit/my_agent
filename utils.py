"""
Utility Functions for Local AI Agent (SIMPLIFIED WORKING VERSION)
File Name: utils.py

Essential helper functions jo guaranteed work karengi
"""

import re
import os
import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

class FileUtils:
    """File handling utilities - Essential functions only"""
    
    @staticmethod
    def detect_programming_language(filename: str, content: str = "") -> str:
        """Programming language detect karta hai"""
        extension = Path(filename).suffix.lower()
        
        # Simple mapping - guaranteed to work
        language_map = {
            '.py': 'Python',
            '.js': 'JavaScript', 
            '.html': 'HTML',
            '.css': 'CSS',
            '.dart': 'Dart/Flutter',
            '.java': 'Java',
            '.cpp': 'C++',
            '.c': 'C',
            '.php': 'PHP',
            '.json': 'JSON',
            '.md': 'Markdown',
            '.txt': 'Text',
            '.sql': 'SQL',
            '.xml': 'XML'
        }
        
        return language_map.get(extension, 'Text')
    
    @staticmethod
    def extract_functions(content: str, language: str) -> List[str]:
        """Functions extract karta hai - Safe implementation"""
        functions = []
        
        try:
            if language == 'Python':
                # Python functions
                functions = re.findall(r'def\s+(\w+)\s*\(', content)
                
            elif language == 'JavaScript':
                # JS functions
                functions = re.findall(r'function\s+(\w+)\s*\(', content)
                # Arrow functions
                arrow_funcs = re.findall(r'const\s+(\w+)\s*=\s*\(', content)
                functions.extend(arrow_funcs)
                
            elif language == 'Dart/Flutter':
                # Dart methods
                functions = re.findall(r'(?:void|int|String|bool|Future|Widget)\s+(\w+)\s*\(', content)
                
            elif language == 'Java':
                # Java methods
                functions = re.findall(r'(?:public|private|protected)?\s*(?:static)?\s*\w+\s+(\w+)\s*\(', content)
                
        except Exception:
            # Safe fallback - no crash
            functions = []
        
        # Return unique functions, max 10
        return list(set(functions))[:10]
    
    @staticmethod
    def get_file_info(filename: str, content: str) -> Dict[str, Any]:
        """File ki basic information return karta hai"""
        return {
            'name': filename,
            'type': FileUtils.detect_programming_language(filename),
            'size': len(content),
            'lines': len(content.split('\n')),
            'functions': FileUtils.extract_functions(content, FileUtils.detect_programming_language(filename)),
            'has_classes': 'class ' in content,
            'has_imports': any(keyword in content for keyword in ['import ', 'from ', 'require(', '#include'])
        }

class ProjectManager:
    """Simple project management - No complex dependencies"""
    
    def __init__(self, projects_dir: str = 'projects'):
        self.projects_dir = Path(projects_dir)
        self.projects_dir.mkdir(exist_ok=True)
    
    def save_project(self, project_name: str, data: Dict[str, Any]) -> bool:
        """Project save karta hai"""
        try:
            # Clean project name
            clean_name = re.sub(r'[^\w\-_]', '_', project_name)
            
            # Add timestamp
            data['saved_at'] = datetime.now().isoformat()
            data['project_name'] = project_name
            
            # Save to file
            file_path = self.projects_dir / f"{clean_name}.json"
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
            
        except Exception as e:
            print(f"Save error: {e}")
            return False
    
    def load_project(self, project_name: str) -> Optional[Dict[str, Any]]:
        """Project load karta hai"""
        try:
            clean_name = re.sub(r'[^\w\-_]', '_', project_name)
            file_path = self.projects_dir / f"{clean_name}.json"
            
            if not file_path.exists():
                return None
            
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            print(f"Load error: {e}")
            return None
    
    def list_projects(self) -> List[str]:
        """Available projects list karta hai"""
        try:
            projects = []
            for file_path in self.projects_dir.glob("*.json"):
                projects.append(file_path.stem)
            return sorted(projects)
        except:
            return []
    
    def delete_project(self, project_name: str) -> bool:
        """Project delete karta hai"""
        try:
            clean_name = re.sub(r'[^\w\-_]', '_', project_name)
            file_path = self.projects_dir / f"{clean_name}.json"
            
            if file_path.exists():
                file_path.unlink()
                return True
            return False
            
        except Exception as e:
            print(f"Delete error: {e}")
            return False

class TextProcessor:
    """Simple text processing utilities"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Text clean karta hai"""
        # Remove extra whitespaces
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @staticmethod
    def split_into_chunks(text: str, chunk_size: int = 8000) -> List[str]:
        """Text ko chunks mein divide karta hai"""
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at newline
            if end < len(text):
                last_newline = text.rfind('\n', start, end)
                if last_newline > start:
                    end = last_newline
            
            chunks.append(text[start:end])
            start = end
        
        return chunks
    
    @staticmethod
    def count_lines(text: str) -> int:
        """Lines count karta hai"""
        return len(text.split('\n'))
    
    @staticmethod
    def count_words(text: str) -> int:
        """Words count karta hai"""
        return len(text.split())

class ValidationUtils:
    """Input validation utilities"""
    
    @staticmethod
    def is_valid_filename(filename: str) -> bool:
        """Filename valid hai ya nahi check karta hai"""
        # Check for dangerous characters
        dangerous_chars = ['<', '>', ':', '"', '|', '?', '*']
        return not any(char in filename for char in dangerous_chars)
    
    @staticmethod
    def is_safe_content(content: str) -> bool:
        """Content safe hai ya nahi check karta hai"""
        # Basic safety check
        dangerous_patterns = [
            r'<script[^>]*>',
            r'javascript:',
            r'eval\s*\(',
            r'exec\s*\('
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                return False
        
        return True
    
    @staticmethod
    def sanitize_input(user_input: str) -> str:
        """User input sanitize karta hai"""
        # Limit length
        if len(user_input) > 10000:
            user_input = user_input[:10000]
        
        # Remove potentially dangerous content
        user_input = re.sub(r'<script[^>]*>.*?</script>', '', user_input, flags=re.IGNORECASE | re.DOTALL)
        
        return user_input.strip()

class SimpleLogger:
    """Simple logging without external dependencies"""
    
    def __init__(self, log_dir: str = 'logs'):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
    
    def log(self, message: str, level: str = 'INFO'):
        """Simple logging function"""
        try:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            log_entry = f"[{timestamp}] {level}: {message}\n"
            
            # Write to daily log file
            log_file = self.log_dir / f"agent_{datetime.now().strftime('%Y%m%d')}.log"
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
                
        except Exception:
            pass  # Silent fail - logging should never crash the app
    
    def error(self, message: str):
        """Error log karta hai"""
        self.log(message, 'ERROR')
    
    def info(self, message: str):
        """Info log karta hai"""
        self.log(message, 'INFO')

# =================================
# Helper Functions
# =================================

def setup_directories():
    """Required directories setup karta hai"""
    directories = ['projects', 'cache', 'logs', 'temp']
    
    for directory in directories:
        try:
            Path(directory).mkdir(exist_ok=True)
        except Exception as e:
            print(f"Directory creation error: {e}")

def get_system_stats():
    """Basic system stats - No external dependencies"""
    try:
        import psutil
        
        memory = psutil.virtual_memory()
        
        return {
            'ram_total_gb': round(memory.total / (1024**3), 1),
            'ram_available_gb': round(memory.available / (1024**3), 1),
            'ram_percent': memory.percent,
            'cpu_count': psutil.cpu_count(),
            'platform': os.name
        }
    except ImportError:
        # Fallback without psutil
        return {
            'ram_total_gb': 'Unknown',
            'ram_available_gb': 'Unknown',
            'ram_percent': 'Unknown',
            'cpu_count': 'Unknown', 
            'platform': os.name
        }

def format_file_size(size_bytes: int) -> str:
    """File size human readable format mein convert karta hai"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024
        i += 1
    
    return f"{size_bytes:.1f} {size_names[i]}"

def check_dependencies() -> Dict[str, bool]:
    """Essential dependencies check karta hai"""
    deps = {}
    
    # Check essential packages
    essential_packages = ['ollama', 'streamlit', 'pathlib', 're', 'json', 'os']
    
    for package in essential_packages:
        try:
            __import__(package)
            deps[package] = True
        except ImportError:
            deps[package] = False
    
    return deps

def create_sample_files():
    """Sample files create karta hai testing ke liye"""
    # Sample Python file
    sample_python = '''
def hello_world():
    """Sample function"""
    print("Hello from AI Agent!")
    return "success"

class SampleClass:
    def __init__(self):
        self.name = "Sample"
    
    def greet(self):
        return f"Hello from {self.name}"

if __name__ == "__main__":
    hello_world()
'''
    
    # Sample JavaScript file
    sample_js = '''
function calculateSum(a, b) {
    return a + b;
}

const multiply = (x, y) => {
    return x * y;
}

class Calculator {
    constructor() {
        this.result = 0;
    }
    
    add(num) {
        this.result += num;
        return this;
    }
}
'''
    
    # Create sample files for testing
    try:
        with open('sample.py', 'w') as f:
            f.write(sample_python)
        
        with open('sample.js', 'w') as f:
            f.write(sample_js)
        
        return True
    except:
        return False

# =================================
# Export utilities
# =================================
__all__ = [
    'FileUtils',
    'ProjectManager',
    'TextProcessor', 
    'ValidationUtils',
    'SimpleLogger',
    'setup_directories',
    'get_system_stats',
    'format_file_size',
    'check_dependencies',
    'create_sample_files'
]

# Auto-setup on import
if __name__ != "__main__":
    setup_directories()