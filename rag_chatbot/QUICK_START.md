# Quick Ollama Setup Instructions

## ❌ Issue: Ollama Command Not Found

This means Ollama is either not installed or not added to your system PATH.

---

## ✅ Solution: Install Ollama Properly

### **Step 1: Download Ollama**
1. Go to **https://ollama.ai**
2. Click the **Download** button
3. Download the Windows installer (`.exe` file)

### **Step 2: Install Ollama**
1. Run the downloaded `.exe` file
2. Follow the installation wizard
3. **Important:** Let it add Ollama to your PATH (usually automatic)
4. Restart your computer after installation

### **Step 3: Verify Installation**
Open PowerShell and run:
```powershell
ollama --version
```

If you see a version number, Ollama is installed correctly.

### **Step 4: Start Ollama Server**
**Option A (Recommended - GUI):**
- Open Start Menu
- Search for "Ollama"
- Click to launch
- It will run in the system tray

**Option B (Command Line):**
```powershell
ollama serve
```
Keep this window open.

### **Step 5: Download Embedding Model**
Open a **new** PowerShell window and run:
```powershell
ollama pull nomic-embed-text
```

Wait for it to complete (about 5-10 minutes, ~270MB download).

### **Step 6: Verify Download**
```powershell
ollama list
```

You should see `nomic-embed-text` in the list.

### **Step 7: Use the App**
Return to the Streamlit app and upload your PDF!

---

## Alternative: Use a Different Embedding Model

If you don't want to wait for `nomic-embed-text`, use an alternative:

### **Smaller Model (Faster Download)**
```powershell
ollama pull all-minilm
```

Then in the Streamlit app sidebar:
- Change "Embedding Model" from `nomic-embed-text` to `all-minilm`
- Try uploading again

---

## Troubleshooting

### **"ollama is not recognized" after installation**
- Restart your computer
- Or restart PowerShell completely
- Or use the full path: `C:\Users\YourUsername\AppData\Local\Programs\Ollama\ollama.exe pull nomic-embed-text`

### **Ollama service won't start**
- Make sure you downloaded from the official https://ollama.ai
- Uninstall and reinstall
- Check that you have admin rights

### **Download is very slow**
- Check your internet connection
- Try a smaller model first: `ollama pull all-minilm`
- Pause and resume if needed

### **"Cannot connect to Ollama" in the app**
- Make sure Ollama is running (check system tray for Ollama icon)
- If you closed it, launch it again from Start Menu
- Or run `ollama serve` in PowerShell

---

## Recommended Models by Speed

| Model | Download Size | Speed | Command |
|-------|---------------|-------|---------|
| all-minilm | 67 MB | ⚡⚡⚡ | `ollama pull all-minilm` |
| nomic-embed-text | 274 MB | ⚡⚡ | `ollama pull nomic-embed-text` |

---

## Still Need Help?

1. **Verify Ollama installation:**
   ```powershell
   ollama --version
   ```

2. **Check available models:**
   ```powershell
   ollama list
   ```

3. **Start the server manually:**
   ```powershell
   ollama serve
   ```

4. **Test the connection:**
   ```powershell
   curl http://localhost:11434/api/tags
   ```

   If this works, Ollama is running properly.

---

**Once you have Ollama running and at least one model downloaded, come back to the app and try uploading your PDF!** 🚀
