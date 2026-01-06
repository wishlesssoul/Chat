#!/usr/bin/env python
"""
Quick start script for RAG Chatbot
Run this to get started immediately
"""
import subprocess
import sys
import os
from pathlib import Path


def main():
    print("\n" + "="*70)
    print(" 🚀 RAG CHATBOT QUICK START")
    print("="*70 + "\n")
    
    # Step 1: Run setup
    print("Step 1️⃣  Running setup...")
    setup_script = Path("setup.py")
    if setup_script.exists():
        result = subprocess.run([sys.executable, str(setup_script)])
        if result.returncode != 0:
            print("Setup had issues, but continuing...")
    
    # Step 2: Check Ollama
    print("\n" + "-"*70)
    print("Step 2️⃣  Checking Ollama...")
    print("-"*70)
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            data = response.json()
            models = data.get("models", [])
            if models:
                print("✅ Ollama is running with models:")
                for model in models:
                    name = model.get("name", "Unknown").split(":")[0]
                    size = model.get("size", 0)
                    size_gb = size / (1024**3)
                    print(f"   • {name} ({size_gb:.1f} GB)")
            else:
                print("⚠️  Ollama is running but no models found")
                print("   Pull a model: ollama pull mistral")
        else:
            print("❌ Ollama connection issue")
    except Exception as e:
        print("❌ Ollama is not running!")
        print("\n   To start Ollama:")
        print("   • Download from: https://ollama.ai")
        print("   • Install and launch the application")
        print("   • Or run: ollama serve")
        print("\n   Then pull a model:")
        print("   • ollama pull mistral")
        sys.exit(1)
    
    # Step 3: Choose interface
    print("\n" + "-"*70)
    print("Step 3️⃣  Choose interface...")
    print("-"*70)
    print("\nOptions:")
    print("1. 🌐 Web Interface (Streamlit) - Recommended")
    print("2. 💻 Command Line Interface (CLI)")
    print("3. 📚 Run Examples")
    print("0. ❌ Exit\n")
    
    choice = input("Enter choice (0-3): ").strip()
    
    if choice == "1":
        print("\n🌐 Starting Streamlit web interface...")
        print("   Opening browser at http://localhost:8501\n")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    
    elif choice == "2":
        print("\n💻 Starting CLI interface...\n")
        subprocess.run([sys.executable, "cli.py"])
    
    elif choice == "3":
        print("\n📚 Running examples...\n")
        subprocess.run([sys.executable, "examples.py"])
    
    elif choice != "0":
        print("Invalid choice")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
