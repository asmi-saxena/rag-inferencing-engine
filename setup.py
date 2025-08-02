#!/usr/bin/env python3
"""
Setup script for Groq RAG Implementation
"""

import os
import subprocess
import sys

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print("✅ Python version is compatible")

def install_requirements():
    """Install required packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        sys.exit(1)

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write("# Groq API Configuration\n")
            f.write("GROQ_API_KEY=your_groq_api_key_here\n")
            f.write("\n# Optional: Ollama Configuration\n")
            f.write("OLLAMA_BASE_URL=http://localhost:11434\n")
        print("✅ Created .env file")
        print("⚠️  Please update .env with your Groq API key")
    else:
        print("✅ .env file already exists")

def check_ollama():
    """Check if Ollama is running"""
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama is running")
        else:
            print("⚠️  Ollama might not be running properly")
    except:
        print("⚠️  Ollama is not running. Please start Ollama first:")
        print("   ollama serve")

def main():
    """Main setup function"""
    print("🚀 Setting up Groq RAG Implementation...")
    print()
    
    check_python_version()
    install_requirements()
    create_env_file()
    check_ollama()
    
    print()
    print("🎉 Setup complete!")
    print()
    print("Next steps:")
    print("1. Update .env with your Groq API key")
    print("2. Start Ollama: ollama serve")
    print("3. Download models: ollama pull llama2")
    print("4. Run the app: streamlit run app.py")

if __name__ == "__main__":
    main() 