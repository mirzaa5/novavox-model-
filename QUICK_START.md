# ⚡ Quick Start Guide - Medical Agent

## 🎯 Most Important Steps

### 1️⃣ Install Python (if needed)
- Download from: https://www.python.org/downloads/
- **CRITICAL**: Check "Add Python to PATH" during installation!
- Restart your terminal after installation

### 2️⃣ Install Packages
**Windows:**
```bash
install.bat
```

**Linux/Mac or Manual:**
```bash
pip install -r requirements.txt
```

### 3️⃣ Get API Keys

**Google Gemini API** (Required):
- Go to: https://makersuite.google.com/app/apikey
- Click "Create API Key"
- Copy the key

**Cohere API** (Recommended):
- Go to: https://dashboard.cohere.ai/api-keys
- Sign up and get free API key
- Copy the key

### 4️⃣ Setup Environment

**Windows:**
```bash
copy env_template.txt .env
notepad .env
```

**Linux/Mac:**
```bash
cp env_template.txt .env
nano .env
```

Edit `.env` and paste your API keys:
```
GOOGLE_API_KEY=paste_your_key_here
COHERE_API_KEY=paste_your_key_here
```

### 5️⃣ Add Your PDFs
- Place PDF files in `data/raw/` directory
- Medical papers, research, documentation, etc.

### 6️⃣ Create Vector Database
```bash
python ingest.py
```
Wait for completion. You should see: "SUCCESS - Vector database created"

### 7️⃣ Run the App
**Windows:**
```bash
run_app.bat
```

**Linux/Mac or Manual:**
```bash
streamlit run app.py
```

App opens at: http://localhost:8501

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Python not found | Install Python and check "Add to PATH" |
| pip not found | Same as above |
| Module not found | Run `pip install -r requirements.txt` |
| Can't import langchain_cohere | Run `pip install langchain-cohere cohere` |
| API key error | Check `.env` file has correct keys |
| FAISS index not found | Run `python ingest.py` |
| No PDFs found | Add PDFs to `data/raw/` |

---

## 📝 Test Your Installation
```bash
python test_installation.py
```

This will check:
- ✅ Python version
- ✅ All packages installed
- ✅ API keys configured
- ✅ FAISS index created
- ✅ Cohere working

---

## 🎮 Using the App

### Ask Questions
```
"What are the symptoms of diabetes?"
"Explain brain tumor treatment options"
"What does my document say about COVID-19?"
```

### Upload Images
1. Click "Upload a medical image"
2. Select PNG/JPG file
3. Ask a question about it
4. Get AI analysis

### Features
- 💬 Conversational - maintains context
- 📚 Searches your PDFs with smart re-ranking
- 🌐 Web search for current info
- 🖼️ Image analysis with Gemini Vision
- 🛡️ Safety disclaimers automatically added

---

## 📂 File Structure
```
Medical-agent/
├── app.py              ← Main app (run this)
├── ingest.py           ← Create vector DB (run once)
├── requirements.txt    ← Dependencies
├── .env               ← Your API keys (create this!)
├── install.bat        ← Windows installer
├── run_app.bat        ← Windows run script
└── data/
    └── raw/           ← Put PDFs here
```

---

## 🔑 API Keys Cheat Sheet

### Google Gemini
- **URL**: https://makersuite.google.com/app/apikey
- **Free Tier**: 60 requests/minute
- **Required**: Yes

### Cohere
- **URL**: https://dashboard.cohere.ai/api-keys
- **Free Tier**: 100 requests/minute
- **Required**: No (but recommended for better results)

---

## ⚡ Common Commands

```bash
# Install everything
pip install -r requirements.txt

# Test installation
python test_installation.py

# Create vector database
python ingest.py

# Run app
streamlit run app.py

# Update packages
pip install --upgrade -r requirements.txt

# Clean install (if issues)
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

---

## 🚀 Ready to Go?

1. ✅ Python installed with PATH
2. ✅ Ran `pip install -r requirements.txt`
3. ✅ Created `.env` with API keys
4. ✅ Added PDFs to `data/raw/`
5. ✅ Ran `python ingest.py`
6. ✅ Ran `python test_installation.py`

**Now run:** `streamlit run app.py`

---

## 📚 More Help

- **Detailed Setup**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Troubleshooting**: See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Full Documentation**: See [README.md](README.md)

---

## 💡 Tips

- Use Chrome or Firefox for best Streamlit experience
- First query may be slow while models initialize
- Web search has rate limits - wait a few seconds between searches
- Image analysis works best with clear, high-quality images
- Add medical disclaimers are automatic - this is NOT a doctor!

---

**Questions? Check the documentation or open an issue!**

