# Ollama Setup Guide

## ❌ Error: "Failed to connect to Ollama"

This means Ollama is not running or not accessible. Follow these steps:

---

## ✅ Solution: Setup Ollama

### Step 1: Download Ollama
1. Visit **https://ollama.ai**
2. Click "Download"
3. Select your operating system (Windows, macOS, or Linux)
4. Download the installer

### Step 2: Install Ollama
- **Windows**: Run the `.exe` installer and follow the setup wizard
- **macOS**: Drag Ollama to Applications folder
- **Linux**: Follow the installation script

### Step 3: Launch Ollama
**Option A: Graphical (Recommended - easiest)**
1. Open your Start Menu (Windows) or Applications (macOS)
2. Find and click "Ollama"
3. It will run in the background (system tray)
4. You should see the Ollama icon in your taskbar/menu bar

**Option B: Command Line**
Open PowerShell/Terminal and run:
```bash
ollama serve
```
Keep this window open while using the chatbot.

### Step 4: Download a Language Model
Once Ollama is running, **open a new PowerShell/Terminal window** and run one of these:

**Recommended (Fast & Good Quality):**
```bash
ollama pull mistral
```

**Other Options:**
```bash
ollama pull llama2          # Good general purpose
ollama pull neural-chat     # Good for conversations
ollama pull orca-mini       # Smaller, faster (3B)
ollama pull dolphin-mixtral # Larger, higher quality (8x7B)
```

⏳ **First download may take 10-30 minutes** depending on model size and internet speed.

### Step 5: Verify Ollama is Working
Open PowerShell and run:
```bash
curl http://localhost:11434/api/tags
```

You should see JSON output with your downloaded models. If you see an error, Ollama is not running.

### Step 6: Use the Chatbot
1. Return to the Streamlit app (http://localhost:8501)
2. Upload your PDF file
3. Click "Process PDFs"
4. Start asking questions!

---

## 🔧 Troubleshooting

### **Problem: "No module named 'langchain_ollama'"**
**Solution:** Make sure you installed dependencies:
```bash
pip install -r requirements.txt
```

### **Problem: Model download is very slow**
**Solution:** 
- Check your internet connection
- Try a smaller model first: `ollama pull orca-mini`
- Be patient - large models can take 20+ minutes

### **Problem: Ollama keeps crashing**
**Solution:**
- Make sure you have at least 4GB free RAM
- Close other applications to free up memory
- Try a smaller model

### **Problem: "Connection refused" error**
**Solution:**
- Ollama is not running
- Launch Ollama from Start Menu or run `ollama serve`
- Wait a few seconds for it to fully start
- Try the connection test again

### **Problem: Getting errors about deprecated modules**
**Solution:**
- Run: `pip install --upgrade langchain-ollama`
- Restart the Streamlit app

---

## 📊 Recommended Setup by Use Case

### **Fast Testing (Low RAM)**
```bash
ollama pull orca-mini       # 3B model
```
- Memory: 2-4GB
- Speed: ⚡⚡⚡ Very fast
- Quality: ⭐⭐⭐

### **Balanced (Recommended)**
```bash
ollama pull mistral         # 7B model
```
- Memory: 4-8GB
- Speed: ⚡⚡⭐ Good
- Quality: ⭐⭐⭐⭐

### **High Quality (More RAM)**
```bash
ollama pull dolphin-mixtral # 8x7B model
```
- Memory: 8-16GB+
- Speed: ⚡ Slower
- Quality: ⭐⭐⭐⭐⭐

---

## 📝 Verify Your Installation

Run this checklist:

- [ ] Ollama downloaded and installed
- [ ] Ollama application is running (check system tray)
- [ ] A model is downloaded (ran `ollama pull mistral`)
- [ ] Connection test passed (`curl http://localhost:11434/api/tags`)
- [ ] Streamlit app is running
- [ ] Can upload PDF without errors

If all ✅, you're ready to use the chatbot!

---

## 🆘 Still Having Issues?

1. **Check Ollama is running:**
   ```bash
   ollama list
   ```
   If this works, Ollama is running properly.

2. **Check models are installed:**
   ```bash
   ollama list
   ```
   You should see at least one model listed.

3. **Try restarting everything:**
   - Close the Streamlit app
   - Restart Ollama
   - Refresh the browser
   - Try again

4. **Check system resources:**
   - Make sure you have 4GB+ free RAM
   - Close unnecessary applications
   - Check disk space

---

## ℹ️ Ollama Documentation

For more information, visit: **https://github.com/ollama/ollama**

