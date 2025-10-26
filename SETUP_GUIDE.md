# Medical Agent Setup Guide

## 🚀 Quick Setup Instructions

### 1. Install Dependencies

First, uninstall any conflicting packages and do a clean install:

```bash
# Remove old/conflicting packages
pip uninstall -y langchain langchain-cohere cohere duckduckgo-search ddgs langchain-community

# Install fresh from requirements.txt
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root (copy from `env_template.txt`):

```bash
# On Windows
copy env_template.txt .env

# On Linux/Mac
cp env_template.txt .env
```

Then edit `.env` and add your API keys:

```
GOOGLE_API_KEY=your_actual_google_api_key
COHERE_API_KEY=your_actual_cohere_api_key
```

**Get API Keys:**
- **Google Gemini API**: https://makersuite.google.com/app/apikey (Free tier available)
- **Cohere API**: https://dashboard.cohere.ai/api-keys (Free tier: 100 requests/minute)

### 3. Create Vector Database

Run the ingestion script to create the FAISS index from your PDF files:

```bash
python ingest.py
```

This will:
- Read all PDFs from the `data` directory
- Split them into chunks
- Create embeddings using Google's embedding model
- Save the FAISS index to `faiss_index` directory

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'langchain_cohere'"

**Solution:**
```bash
pip install --upgrade langchain-cohere cohere
```

### Issue: "ImportError: cannot import name 'CohereRerank'"

**Solution:**
```bash
pip uninstall -y langchain-cohere cohere
pip install langchain-cohere>=0.1.0 cohere>=5.0.0
```

### Issue: "DuckDuckGo search not working"

**Solution:**
```bash
pip uninstall -y duckduckgo-search ddgs
pip install duckduckgo-search>=4.0.0
```

### Issue: "FAISS index not found"

**Solution:**
- Make sure you have PDF files in the `data/raw/` directory
- Run `python ingest.py` to create the index
- The index will be saved in the `faiss_index/` directory

### Issue: "COHERE_API_KEY not found"

**Solution:**
- The app will still work but without re-ranking
- For better results, add your Cohere API key to `.env`
- Get a free key at https://dashboard.cohere.ai/api-keys

## 📦 Requirements Explanation

- **streamlit**: Web interface
- **langchain**: Core LLM framework
- **langgraph**: Workflow orchestration
- **langchain-google-genai**: Google Gemini integration
- **langchain-cohere**: Cohere re-ranking for better RAG
- **faiss-cpu**: Vector database for document search
- **duckduckgo-search**: Web search capability
- **pypdf**: PDF document parsing

## 🎯 Features

- **Multi-Agent Architecture**: Router → Vision/RAG/Web Search → Critique → Safety Check
- **Image Analysis**: Upload medical images for AI analysis
- **RAG System**: Search through your medical documents with re-ranking
- **Web Search**: Access current medical information from the web
- **Conversation Memory**: Maintains context across multiple queries
- **Safety Checks**: Adds medical disclaimers and source citations

## 📁 Project Structure

```
Medical-agent/
├── app.py                 # Main Streamlit application
├── ingest.py             # Vector database creation script
├── requirements.txt      # Python dependencies
├── env_template.txt      # Environment variables template
├── SETUP_GUIDE.md        # This file
├── data/
│   ├── raw/              # Place your PDF files here
│   └── qdrant_db/        # Alternative vector DB (if used)
└── faiss_index/          # Created by ingest.py
```

## 🆘 Still Having Issues?

1. **Check Python Version**: Requires Python 3.9 or higher
   ```bash
   python --version
   ```

2. **Use Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Reinstall Everything Clean**:
   ```bash
   pip uninstall -r requirements.txt -y
   pip cache purge
   pip install -r requirements.txt
   ```

4. **Check API Keys are Valid**:
   - Test Google API: https://makersuite.google.com/
   - Test Cohere API: https://dashboard.cohere.ai/

## 📝 Notes

- The app requires internet connection for API calls
- First run may take longer as models are initialized
- PDF ingestion time depends on the number and size of documents
- Free tier API limits may apply

