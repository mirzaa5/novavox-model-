# Troubleshooting Guide

## ❌ Problem: Python not found / Command not recognized

### Symptoms:
```
'python' is not recognized as an internal or external command
'pip' is not recognized as an internal or external command
```

### Solution:

#### Option 1: Install Python Properly (Recommended)

1. **Download Python 3.9 or higher** from https://www.python.org/downloads/
2. **During installation, CHECK THE BOX** that says "Add Python to PATH"
   - This is CRITICAL! Without this, Python won't work from command line
3. Restart your command prompt/PowerShell after installation
4. Verify installation:
   ```bash
   python --version
   pip --version
   ```

#### Option 2: Add Python to PATH Manually

If Python is already installed but not in PATH:

1. Find your Python installation directory (usually):
   - `C:\Python39\` or
   - `C:\Users\YourName\AppData\Local\Programs\Python\Python39\`

2. Add to PATH:
   - Press `Win + X` → System → Advanced system settings
   - Click "Environment Variables"
   - Under "System Variables", find "Path" and click "Edit"
   - Click "New" and add:
     - `C:\Python39\` (your Python directory)
     - `C:\Python39\Scripts\` (for pip)
   
3. Restart your terminal and verify:
   ```bash
   python --version
   pip --version
   ```

---

## ❌ Problem: ModuleNotFoundError: No module named 'langchain_cohere'

### Solution:
```bash
pip install --upgrade langchain-cohere cohere
```

If that doesn't work:
```bash
pip uninstall -y langchain-cohere cohere
pip install langchain-cohere>=0.1.0 cohere>=5.0.0
```

---

## ❌ Problem: ImportError with Cohere

### Symptoms:
```
ImportError: cannot import name 'CohereRerank' from 'langchain_cohere'
```

### Solution:
```bash
pip uninstall -y langchain-cohere cohere
pip cache purge
pip install langchain-cohere cohere
```

---

## ❌ Problem: Conflicting packages (ddgs vs duckduckgo-search)

### Symptoms:
```
ERROR: pip's dependency resolver does not currently take into account all the packages that are installed
```

### Solution:
```bash
pip uninstall -y ddgs duckduckgo-search
pip install duckduckgo-search>=4.0.0
```

---

## ❌ Problem: FAISS index not found

### Symptoms:
```
🚨 FAISS index not found at 'faiss_index'. Did you run `python ingest.py` first?
```

### Solution:

1. **Make sure you have PDF files** in the `data` directory (preferably in `data/raw/`)

2. **Run the ingestion script:**
   ```bash
   python ingest.py
   ```

3. **Wait for it to complete.** You should see:
   ```
   --- SUCCESS ---
   Vector database created and saved to 'faiss_index'.
   ```

---

## ❌ Problem: API Key errors

### Symptoms:
```
🚨 GOOGLE_API_KEY not found. Please set it in your .env file.
🚨 COHERE_API_KEY not found.
```

### Solution:

1. **Create a `.env` file** in the project root:
   ```bash
   # On Windows
   copy env_template.txt .env
   
   # On Linux/Mac
   cp env_template.txt .env
   ```

2. **Edit `.env`** and replace the placeholder values:
   ```
   GOOGLE_API_KEY=your_actual_key_here
   COHERE_API_KEY=your_actual_key_here
   ```

3. **Get API Keys:**
   - **Google Gemini**: https://makersuite.google.com/app/apikey
     - Free tier: 60 requests per minute
   - **Cohere**: https://dashboard.cohere.ai/api-keys
     - Free tier: 100 requests per minute

---

## ❌ Problem: Streamlit won't start

### Symptoms:
```
'streamlit' is not recognized as an internal or external command
```

### Solution:
```bash
pip install --upgrade streamlit
```

If still doesn't work:
```bash
python -m streamlit run app.py
```

---

## ❌ Problem: DuckDuckGo search fails

### Symptoms:
```
RatelimitException: Ratelimit
```

### Solution:

The DuckDuckGo search has rate limits. Wait a few seconds between searches, or the app will automatically fall back to showing an error message.

---

## ❌ Problem: Memory errors during PDF ingestion

### Symptoms:
```
MemoryError
```

### Solution:

1. **Process fewer PDFs at a time:**
   - Move some PDFs out of the `data` directory temporarily
   - Run `python ingest.py`
   - Repeat with remaining PDFs (FAISS can be updated incrementally)

2. **Reduce chunk size** in `ingest.py`:
   ```python
   text_splitter = RecursiveCharacterTextSplitter(
       chunk_size=500,  # Reduced from 1000
       chunk_overlap=75  # Reduced from 150
   )
   ```

---

## 🔍 General Debugging Steps

### 1. Check Python and Package Versions
```bash
python --version
pip list | findstr langchain
pip list | findstr cohere
pip list | findstr streamlit
```

### 2. Clear pip cache and reinstall
```bash
pip cache purge
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### 3. Use Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 4. Check for conflicting installations
```bash
# Windows
where python
where pip

# Linux/Mac
which python
which pip
```

Make sure you're using the correct Python installation!

---

## 🆘 Still Having Issues?

### Check these:

1. ✅ Python 3.9+ installed and in PATH
2. ✅ pip is working
3. ✅ All requirements installed: `pip install -r requirements.txt`
4. ✅ `.env` file exists with valid API keys
5. ✅ PDF files in `data/` directory
6. ✅ `faiss_index/` directory exists (created by `ingest.py`)
7. ✅ Internet connection is working

### Enable verbose logging:

Edit `app.py` and add at the top:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Run with detailed error output:
```bash
streamlit run app.py --logger.level=debug
```

---

## 📞 Common Error Messages and Quick Fixes

| Error | Quick Fix |
|-------|-----------|
| `ModuleNotFoundError` | `pip install [package-name]` |
| `ImportError` | Check package version compatibility |
| `FAISS index not found` | Run `python ingest.py` |
| `API key not found` | Add keys to `.env` file |
| `Python not found` | Add Python to PATH |
| `Permission denied` | Run terminal as Administrator |
| `SSL Certificate error` | `pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org [package]` |

---

## 📝 System Requirements

- **Python**: 3.9 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 2GB for packages + space for PDFs and indices
- **Internet**: Required for API calls
- **OS**: Windows 10/11, Linux, macOS

---

## 🎯 Quick Start Checklist

- [ ] Python 3.9+ installed
- [ ] Python added to PATH
- [ ] Ran `pip install -r requirements.txt`
- [ ] Created `.env` file with API keys
- [ ] Added PDF files to `data/` directory
- [ ] Ran `python ingest.py` successfully
- [ ] Started app with `streamlit run app.py`

If all checked, your app should be running! 🎉

