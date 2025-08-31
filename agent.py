"""
Local AI Agent - Main Application File (CORRECTED VERSION)
File Name: agent.py

Complete AI agent with chat interface aur file processing
"""

import ollama
import streamlit as st
import os
import json
import time
from pathlib import Path
import re
from datetime import datetime
import traceback

# Simplified imports - only essential ones
try:
    from utils import FileUtils, ProjectManager
    from config import AGENT_CONFIG, FILE_CONFIG, UI_CONFIG
except ImportError:
    # Fallback if utils not available
    class FileUtils:
        @staticmethod
        def detect_programming_language(filename, content=""):
            ext = Path(filename).suffix.lower()
            mapping = {'.py': 'Python', '.js': 'JavaScript', '.html': 'HTML', 
                      '.css': 'CSS', '.dart': 'Dart/Flutter', '.json': 'JSON'}
            return mapping.get(ext, 'Text')
        
        @staticmethod
        def extract_functions(content, language):
            if language == 'Python':
                return re.findall(r'def\s+(\w+)', content)
            elif language == 'JavaScript':
                return re.findall(r'function\s+(\w+)|const\s+(\w+)\s*=', content)
            return []
    
    class ProjectManager:
        def __init__(self):
            Path('projects').mkdir(exist_ok=True)
        
        def save_project(self, name, data):
            try:
                with open(f'projects/{name}.json', 'w') as f:
                    json.dump(data, f, indent=2)
                return True
            except: return False
        
        def load_project(self, name):
            try:
                with open(f'projects/{name}.json', 'r') as f:
                    return json.load(f)
            except: return None
        
        def list_projects(self):
            return [f.stem for f in Path('projects').glob('*.json')]
    
    # Default configs if config.py not available
    AGENT_CONFIG = {'model': 'llama3.1:8b', 'temperature': 0.7, 'max_context_length': 8192}
    FILE_CONFIG = {'max_files': 20, 'chunk_size': 8000}
    UI_CONFIG = {'page_title': 'Local AI Agent', 'page_icon': '🤖'}

class LocalAIAgent:
    def __init__(self):
        self.model = AGENT_CONFIG['model']
        self.conversation_history = []
        self.file_cache = {}
        self.project_manager = ProjectManager()
        
    def initialize_model(self):
        """Model check aur initialize karta hai"""
        try:
            models = ollama.list()
            available_models = [model['name'] for model in models['models']]
            
            if self.model not in available_models:
                st.error(f"❌ Model {self.model} available nahi hai!")
                st.info("Terminal mein run karo: ollama pull llama3.1:8b")
                st.stop()
                return False
            
            st.success(f"✅ Model {self.model} ready!")
            return True
        except Exception as e:
            st.error(f"❌ Ollama connection error: {str(e)}")
            st.info("Terminal mein run karo: ollama serve")
            st.stop()
            return False
    
    def read_file_content(self, uploaded_file):
        """File content read karta hai"""
        try:
            content = uploaded_file.read().decode('utf-8')
            uploaded_file.seek(0)  # Reset file pointer for future reads
            return content
        except Exception as e:
            return f"Error reading {uploaded_file.name}: {str(e)}"
    
    def analyze_file(self, filename, content):
        """File analyze karta hai"""
        language = FileUtils.detect_programming_language(filename, content)
        functions = FileUtils.extract_functions(content, language)
        
        return {
            'file_type': language,
            'lines': len(content.split('\n')),
            'size': len(content),
            'functions': functions[:10],  # First 10 functions only
            'classes': re.findall(r'class\s+(\w+)', content)[:5]  # First 5 classes
        }
    
    def process_files(self, uploaded_files):
        """Multiple files process karta hai"""
        if not uploaded_files:
            return "", []
        
        file_context = ""
        summaries = []
        
        for file in uploaded_files:
            try:
                content = self.read_file_content(file)
                analysis = self.analyze_file(file.name, content)
                
                # Store in cache
                self.file_cache[file.name] = {
                    'content': content,
                    'analysis': analysis,
                    'timestamp': datetime.now().isoformat()
                }
                
                # Create summary
                summary = f"""
📄 {file.name} ({analysis['file_type']})
   Lines: {analysis['lines']} | Size: {analysis['size']/1024:.1f}KB
   Functions: {len(analysis['functions'])} | Classes: {len(analysis['classes'])}
"""
                summaries.append(summary)
                
                # Add to context (limit size to prevent token overflow)
                if len(content) > 8000:
                    content_preview = content[:8000] + f"\n... (file truncated, total {len(content)} chars)"
                else:
                    content_preview = content
                
                file_context += f"\n=== FILE: {file.name} ===\n{content_preview}\n"
                
            except Exception as e:
                st.error(f"Error processing {file.name}: {e}")
        
        return file_context, summaries
    
    def chat_with_ai(self, user_input, file_context=""):
        """AI ke saath chat karta hai"""
        try:
            # Simple but effective prompt
            prompt = f"""
Tum ek expert software developer ho jo Hindi mein help karta hai.

Files uploaded: 
{file_context}

User ka question: {user_input}

Instructions:
1. Files ko analyze karo
2. User ki problem samjho  
3. Practical solution do
4. Working code provide karo
5. Hindi mein explain karo
6. Step-by-step guide do

Response:
"""
            
            # Call Ollama
            response = ollama.chat(
                model=self.model,
                messages=[{'role': 'user', 'content': prompt}],
                options={
                    'temperature': AGENT_CONFIG['temperature'],
                    'num_ctx': AGENT_CONFIG['max_context_length']
                }
            )
            
            ai_response = response['message']['content']
            
            # Save conversation
            self.conversation_history.append({
                'user': user_input,
                'ai': ai_response,
                'timestamp': datetime.now().isoformat(),
                'files': list(self.file_cache.keys())
            })
            
            return ai_response
            
        except Exception as e:
            error_msg = f"AI Response Error: {str(e)}"
            st.error(error_msg)
            return "Error aa gayi. Ollama running hai check karo."

def main():
    """Main application"""
    # Page setup
    st.set_page_config(
        page_title="🤖 Local AI Agent",
        page_icon="🤖",
        layout="wide"
    )
    
    # CSS for better UI
    st.markdown("""
    <style>
    .main { padding: 1rem; }
    .stTextArea textarea { font-family: 'Courier New', monospace; }
    .metric-box { 
        background: #f0f2f6; 
        padding: 1rem; 
        border-radius: 0.5rem; 
        margin: 0.5rem 0; 
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize agent
    if 'agent' not in st.session_state:
        st.session_state.agent = LocalAIAgent()
    
    agent = st.session_state.agent
    
    # Check model availability
    if not agent.initialize_model():
        return
    
    # Sidebar
    with st.sidebar:
        st.header("📁 File Upload")
        
        uploaded_files = st.file_uploader(
            "Code files upload karo",
            accept_multiple_files=True,
            type=['py', 'js', 'html', 'css', 'dart', 'json', 'txt', 'md'],
            help="Multiple files select kar sakte ho"
        )
        
        if uploaded_files:
            st.success(f"✅ {len(uploaded_files)} files ready")
        
        st.divider()
        
        # Project management
        st.header("💾 Project Management")
        project_name = st.text_input("Project Name", "my_project")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Save", use_container_width=True):
                data = {
                    'files': agent.file_cache,
                    'conversations': agent.conversation_history
                }
                if agent.project_manager.save_project(project_name, data):
                    st.success("Saved!")
                else:
                    st.error("Save failed!")
        
        with col2:
            if st.button("Load", use_container_width=True):
                data = agent.project_manager.load_project(project_name)
                if data:
                    agent.file_cache = data.get('files', {})
                    agent.conversation_history = data.get('conversations', [])
                    st.success("Loaded!")
                    st.rerun()
                else:
                    st.error("Project not found!")
        
        # Existing projects
        projects = agent.project_manager.list_projects()
        if projects:
            st.selectbox("Saved Projects", ["Select..."] + projects)
        
        st.divider()
        
        # Clear options
        if st.button("🗑️ Clear All"):
            agent.conversation_history = []
            agent.file_cache = {}
            st.rerun()
    
    # Main interface
    st.title("🤖 Mera Personal AI Agent")
    st.markdown("**Code analysis, debugging, aur development ke liye**")
    
    # Show current files
    if agent.file_cache:
        st.subheader("📊 Current Files")
        
        cols = st.columns(min(len(agent.file_cache), 4))
        for i, (filename, data) in enumerate(agent.file_cache.items()):
            with cols[i % 4]:
                analysis = data['analysis']
                st.metric(
                    filename[:20] + "..." if len(filename) > 20 else filename,
                    f"{analysis['lines']} lines",
                    analysis['file_type']
                )
        st.divider()
    
    # Conversation history
    if agent.conversation_history:
        st.subheader("💬 Previous Conversations")
        
        # Show last 2 conversations
        for i, conv in enumerate(agent.conversation_history[-2:]):
            with st.expander(f"Conversation {len(agent.conversation_history) - 1 + i}"):
                st.markdown(f"**You:** {conv['user']}")
                st.markdown(f"**Agent:** {conv['ai']}")
                st.caption(conv['timestamp'])
        
        st.divider()
    
    # Input area
    st.subheader("💭 Kya Problem Hai? Kya Banana Hai?")
    
    # Quick examples
    examples = [
        "Custom query...",
        "Login system mein OTP feature add karna hai",
        "API response handle nahi ho raha, fix karo",
        "Database connection setup karna hai", 
        "UI design improve karna hai",
        "Code review karo aur bugs find karo"
    ]
    
    selected_example = st.selectbox("Quick Examples:", examples)
    
    # Main input
    user_input = st.text_area(
        "Detail mein batao:",
        value="" if selected_example == "Custom query..." else selected_example,
        height=120,
        placeholder="Example: Login controller mein email verification add karna hai. User registration ke baad email bhejni hai."
    )
    
    # Action buttons
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        process_btn = st.button("🚀 Process Karo", type="primary", use_container_width=True)
    
    with col2:
        if st.button("📋 Copy Last", use_container_width=True):
            if agent.conversation_history:
                last_response = agent.conversation_history[-1]['ai']
                st.text_area("Copy this:", value=last_response, height=200)
    
    with col3:
        if st.button("🔄 New Chat", use_container_width=True):
            agent.conversation_history = []
            st.rerun()
    
    # Process request
    if process_btn and user_input.strip():
        with st.spinner("🧠 Agent soch raha hai... Please wait..."):
            try:
                # Process uploaded files
                file_context = ""
                if uploaded_files:
                    file_context, summaries = agent.process_files(uploaded_files)
                    
                    # Show file analysis
                    with st.expander("📊 File Analysis"):
                        for summary in summaries:
                            st.text(summary)
                
                # Get AI response
                start_time = time.time()
                ai_response = agent.chat_with_ai(user_input, file_context)
                response_time = time.time() - start_time
                
                # Display response
                st.subheader("🤖 Agent Response:")
                
                # Check for code blocks
                if "```" in ai_response:
                    parts = ai_response.split("```")
                    
                    for i, part in enumerate(parts):
                        if i % 2 == 0:  # Text part
                            if part.strip():
                                st.markdown(part.strip())
                        else:  # Code part
                            lines = part.strip().split('\n')
                            if lines and lines[0] and not lines[0].startswith(' '):
                                lang = lines[0]
                                code = '\n'.join(lines[1:])
                            else:
                                lang = 'text'
                                code = part.strip()
                            
                            st.code(code, language=lang)
                            
                            # Copy button for each code block
                            if st.button(f"📋 Copy Code {i//2 + 1}", key=f"copy_{i}"):
                                st.text_area("Copy this code:", value=code, height=150, key=f"copy_area_{i}")
                else:
                    st.markdown(ai_response)
                
                # Response metrics
                st.caption(f"⏱️ Response time: {response_time:.2f}s | Model: {agent.model}")
                
                # Auto-save session
                if uploaded_files:
                    auto_save_data = {
                        'files': agent.file_cache,
                        'conversations': agent.conversation_history[-1:]  # Only last conversation
                    }
                    agent.project_manager.save_project(f"auto_save_{int(time.time())}", auto_save_data)
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                with st.expander("🔍 Debug Info"):
                    st.code(traceback.format_exc())
    
    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("🤖 Model", agent.model, "Active")
    with col2:
        st.metric("📁 Files", len(agent.file_cache))
    with col3:
        st.metric("💬 Chats", len(agent.conversation_history))

if __name__ == "__main__":
    # Create required directories
    os.makedirs('projects', exist_ok=True)
    os.makedirs('cache', exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    
    # Run main app
    main()