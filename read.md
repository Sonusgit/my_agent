# cmd
-  ollama run llama3.1:8b
Every Time Use Karne Ke Liye:
bash# 1. Terminal open karo
cd my_ai_agent

# 2. Virtual environment activate karo
# Windows:
ai_agent_env\Scripts\activate
# Linux/Mac:
source ai_agent_env/bin/activate

# 3. Check Ollama running (separate terminal)
ollama serve

# 4. Start agent
python run.py

# 5. Browser mein work karo!