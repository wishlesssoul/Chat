# INSTALLATION AND SETUP GUIDE

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.8 or higher
- Windows, macOS, or Linux

### Step 1: Install Ollama

**Windows/macOS:**
1. Visit [ollama.ai](https://ollama.ai)
2. Download the installer for your OS
3. Install and run Ollama
4. Keep it running in the background

**Linux:**
```bash
curl https://ollama.ai/install.sh | sh
ollama serve
```

### Step 2: Pull a Language Model

Open terminal/command prompt and run:
```bash
ollama pull mistral
```

This downloads the Mistral 7B model (~4GB). Other options:
```bash
ollama pull llama2          # Llama 2 (7B)
ollama pull neural-chat     # Neural Chat (7B)
ollama pull orca-mini       # Orca Mini (3B, faster)
```

### Step 3: Install Python Dependencies

```bash
# Navigate to the project directory
cd path\to\rag_chatbot

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Run the Application

**Web Interface (Recommended):**
```bash
streamlit run app.py
```
Browser opens automatically at http://localhost:8501

**Command Line Interface:**
```bash
python cli.py
```

**Quick Start Menu:**
```bash
python quickstart.py
```

---

## 📋 Detailed Setup Instructions

### 1. System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8 | 3.9+ |
| RAM | 4GB | 8GB+ |
| Disk Space | 2GB | 10GB+ |
| Processor | Any | Multi-core |
| GPU | Optional | Recommended |

### 2. Python Installation

**Check your Python version:**
```bash
python --version
```

If you don't have Python 3.8+, download from [python.org](https://python.org)

### 3. Ollama Installation

#### Windows
1. Download from https://ollama.ai
2. Run the installer (ollama-windows.exe)
3. Follow the installation wizard
4. Ollama will start automatically
5. Check running: visit http://localhost:11434/api/tags

#### macOS
1. Download from https://ollama.ai
2. Open the .dmg file
3. Drag Ollama to Applications
4. Launch from Applications
5. Ollama runs in the menu bar

#### Linux
```bash
# Ubuntu/Debian
curl https://ollama.ai/install.sh | sh

# Start service
sudo systemctl start ollama
sudo systemctl enable ollama

# Check status
curl http://localhost:11434/api/tags
```

### 4. Download Language Models

```bash
# Recommended (7B, balanced)
ollama pull mistral

# Lightweight (3B, faster)
ollama pull orca-mini

# Alternative options
ollama pull llama2
ollama pull neural-chat
ollama pull dolphin-mixtral  # Large (8x7B)
```

**Check installed models:**
```bash
ollama list
```

**View model performance:**
```bash
ollama show mistral
```

### 5. Virtual Environment Setup

**Why use virtual environment?**
- Isolates project dependencies
- Prevents conflicts with other projects
- Easy to manage versions

**Windows:**
```bash
# Create
python -m venv venv

# Activate
venv\Scripts\activate

# Deactivate (later)
deactivate
```

**macOS/Linux:**
```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate

# Deactivate (later)
deactivate
```

### 6. Install Python Packages

With virtual environment activated:

```bash
# Upgrade pip first
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import streamlit; import langchain; print('✅ All packages installed')"
```

### 7. Project Structure

After setup, your project structure should be:

```
rag_chatbot/
├── app.py                      # Streamlit web app
├── cli.py                      # Command line interface
├── setup.py                    # Setup script
├── quickstart.py               # Quick start menu
├── examples.py                 # Example usage
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
├── INSTALL.md                  # This file
├── .env.example                # Example config
├── .env                        # Your config (create after setup)
├── data/                       # PDFs go here
│   └── .gitkeep
├── faiss_index/                # Vector store (auto-created)
│   └── .gitkeep
└── utils/
    ├── __init__.py
    ├── pdf_loader.py          # PDF processing
    ├── embeddings.py          # Vector database
    ├── llm_chain.py           # RAG implementation
    └── helpers.py             # Utilities
```

### 8. Configuration (Optional)

Create `.env` file (copy from `.env.example`):

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=mistral
LLM_TEMPERATURE=0.7
EMBEDDING_MODEL=nomic-embed-text
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

---

## 🧪 Testing Installation

### Test 1: Verify Python
```bash
python --version
```

### Test 2: Verify Ollama
```bash
curl http://localhost:11434/api/tags
# Should return JSON with available models
```

### Test 3: Verify Dependencies
```bash
python -c "
import langchain
import streamlit
import pdfplumber
import faiss
print('✅ All dependencies installed correctly')
"
```

### Test 4: Run Setup Script
```bash
python setup.py
```

### Test 5: Try Examples
```bash
python examples.py
```

---

## 🐛 Troubleshooting

### "Python not found"
```bash
# Use python3 instead (on macOS/Linux)
python3 -m venv venv
python3 cli.py

# Or add Python to PATH (Windows)
# https://docs.python.org/3/using/windows.html#finding-the-python-executable
```

### "Ollama not running"
```bash
# Windows: Check if Ollama is in system tray
# macOS: Check menu bar
# Linux: Start service
sudo systemctl start ollama

# Or start manually
ollama serve
```

### "Model not found"
```bash
# Pull the model
ollama pull mistral

# Check available models
ollama list

# See model details
ollama show mistral
```

### "ModuleNotFoundError: No module named 'langchain'"
```bash
# Make sure virtual environment is activated
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### "Connection refused" when running app
1. Ensure Ollama is running
2. Check if port 11434 is correct in `.env`
3. Try: http://localhost:11434/api/tags in browser

### "PDF processing fails"
- Ensure PDF has extractable text (not image-based scans)
- Try a different PDF
- Check file permissions
- Ensure PDF is not corrupted

### "Slow responses"
- Use smaller model: `ollama pull orca-mini`
- Increase temperature setting
- Reduce chunk size
- Check RAM availability (Task Manager/Activity Monitor)

### "Out of memory error"
- Close other applications
- Use smaller model (3B instead of 7B)
- Reduce chunk size
- Add more RAM if possible
- Consider GPU acceleration

---

## 🚀 Performance Optimization

### For Fast Responses
```bash
ollama pull orca-mini           # 3B model
# In app: set temperature lower (0.5)
# In app: smaller chunk size (500)
```

### For Better Quality
```bash
ollama pull mistral             # Balanced
ollama pull neural-chat         # Good for conversation
```

### For Best Quality (Slow)
```bash
ollama pull dolphin-mixtral     # 8x7B MoE
ollama pull neural-chimera      # Larger model
```

### Enable GPU (Advanced)
Ollama automatically uses GPU if available. To verify:
```bash
# Should show GPU info
ollama show mistral
```

---

## 📦 Dependency Details

Key packages installed:

| Package | Purpose | Version |
|---------|---------|---------|
| langchain | RAG framework | 0.1.9 |
| ollama | LLM integration | 0.1.25 |
| faiss-cpu | Vector search | 1.7.4 |
| streamlit | Web interface | 1.28.1 |
| pdfplumber | PDF extraction | 0.10.3 |
| python-dotenv | Config management | 1.0.0 |

---

## 🔄 Updating

### Update Python Packages
```bash
pip install -r requirements.txt --upgrade
```

### Update Ollama
Download latest from [ollama.ai](https://ollama.ai)

### Update LLM Models
```bash
ollama pull mistral  # Downloads latest version
```

---

## 📚 Next Steps

1. **Add your PDF**: Place files in `data/` directory
2. **Run the app**: `streamlit run app.py`
3. **Upload PDF**: Use the web interface
4. **Ask questions**: Start chatting!

---

## 💬 Getting Help

1. **Check README.md** for features and usage
2. **Check examples.py** for code samples
3. **Ollama docs**: https://github.com/ollama/ollama
4. **LangChain docs**: https://python.langchain.com
5. **Streamlit docs**: https://docs.streamlit.io

---

## ✅ You're All Set!

Run:
```bash
python quickstart.py
```

Then follow the interactive menu to get started! 🎉

---

**Last Updated:** January 2026
**Status:** Ready for Production Use
