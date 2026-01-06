"""
Setup script for RAG Chatbot
Installs dependencies and configures the environment
"""
import subprocess
import sys
import os
from pathlib import Path


def run_command(command: str, description: str):
    """Run a shell command and report status"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print('='*60)
    
    try:
        result = subprocess.run(command, shell=True, check=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        return False


def check_python_version():
    """Check if Python version is compatible"""
    print("\n🐍 Checking Python version...")
    version = sys.version_info
    
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print(f"❌ Python 3.8+ required, found {version.major}.{version.minor}")
        return False


def check_ollama():
    """Check if Ollama is installed and running"""
    print("\n🤖 Checking Ollama installation...")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            print("✅ Ollama is running and accessible")
            return True
    except Exception:
        pass
    
    print("❌ Ollama is not running")
    print("   1. Download Ollama from https://ollama.ai")
    print("   2. Install and run Ollama")
    print("   3. Pull a model: ollama pull mistral")
    return False


def install_dependencies():
    """Install Python dependencies"""
    requirements_file = Path("requirements.txt")
    
    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        return False
    
    command = f"{sys.executable} -m pip install -r requirements.txt"
    return run_command(command, "Installing dependencies")


def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["data", "faiss_index"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"  ✅ Created/verified directory: {directory}")
    
    return True


def create_env_file():
    """Create .env file from .env.example"""
    print("\n⚙️  Setting up configuration...")
    
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if env_example.exists() and not env_file.exists():
        with open(env_example, 'r') as f:
            content = f.read()
        with open(env_file, 'w') as f:
            f.write(content)
        print("✅ Created .env file from .env.example")
    elif env_file.exists():
        print("ℹ️  .env file already exists, skipping")
    
    return True


def main():
    """Main setup function"""
    print("\n" + "="*60)
    print("🚀 RAG CHATBOT SETUP")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        print("\n❌ Python version check failed")
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        print("❌ Directory creation failed")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n⚠️  Dependency installation had issues")
        print("Try running: pip install -r requirements.txt")
    
    # Create environment file
    create_env_file()
    
    # Check Ollama
    print("\n" + "="*60)
    if not check_ollama():
        print("\n⚠️  Ollama Setup Required")
        print("-" * 60)
        print("Please follow these steps:")
        print("\n1. Download Ollama:")
        print("   Visit: https://ollama.ai")
        print("\n2. Install and run Ollama")
        print("\n3. Pull a language model:")
        print("   ollama pull mistral")
        print("   (or: ollama pull llama2, neural-chat, etc.)")
        print("\n4. Keep Ollama running while using the chatbot")
    
    # Final instructions
    print("\n" + "="*60)
    print("✅ SETUP COMPLETE")
    print("="*60)
    print("\n📖 Next steps:")
    print("\n1. Ensure Ollama is running:")
    print("   ollama serve")
    print("\n2. Run the web interface:")
    print("   streamlit run app.py")
    print("\n   Or run the CLI interface:")
    print("   python cli.py")
    print("\n3. Upload your PDF files and start asking questions!")
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
