# 🏥 Medical Agent - Advanced Multi-Agent Medical Assistant

An intelligent medical assistant powered by LangGraph, Google Gemini 1.5 Pro, FAISS vector database, and Cohere re-ranking. Features multi-agent architecture for handling text queries, medical image analysis, document search (RAG), and web search.

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- 🤖 **Multi-Agent Architecture**: Intelligent routing between specialized agents
- 🔍 **RAG System**: Search through medical documents with Cohere re-ranking
- 🖼️ **Medical Image Analysis**: AI-powered image analysis using Gemini Vision
- 🌐 **Web Search**: Real-time medical information from DuckDuckGo
- 💬 **Conversation Memory**: Maintains context across multiple queries
- 🛡️ **Safety Checks**: Automatic disclaimers and source citations
- ⚡ **Streaming Responses**: Real-time response generation

## 🏗️ Architecture

```
User Query → Router Agent
    │
    ├─→ Vision Agent (if image) → Critique → Safety Check → Response
    ├─→ RAG Agent (document search) → Critique → Safety Check → Response
    ├─→ Web Search Agent → Critique → Safety Check → Response
    └─→ Greeting Agent → Response
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- Google Gemini API key ([Get it here](https://makersuite.google.com/app/apikey))
- Cohere API key ([Get it here](https://dashboard.cohere.ai/api-keys))

### Installation

#### Windows

1. **Run the installation batch file:**
   ```bash
   install.bat
   ```

2. **Configure environment variables:**
   ```bash
   copy env_template.txt .env
   ```
   Then edit `.env` and add your API keys.

3. **Create vector database:**
   ```bash
   python ingest.py
   ```

4. **Run the application:**
   ```bash
   run_app.bat
   ```
   Or manually:
   ```bash
   streamlit run app.py
   ```

#### Linux/Mac

1. **Install dependencies:**
   ```bash
   python3 install.py
   ```
   Or manually:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   ```bash
   cp env_template.txt .env
   nano .env  # Add your API keys
   ```

3. **Create vector database:**
   ```bash
   python3 ingest.py
   ```

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

### Manual Installation (If Scripts Don't Work)

```bash
# 1. Clean old packages
pip uninstall -y langchain langchain-cohere cohere duckduckgo-search ddgs langchain-community

# 2. Install requirements
pip install -r requirements.txt

# 3. Verify installation
python -c "import langchain_cohere; print('✓ langchain-cohere installed')"
python -c "import cohere; print('✓ cohere installed')"

# 4. Set up environment
cp env_template.txt .env
# Edit .env with your API keys

# 5. Create vector database
python ingest.py

# 6. Run app
streamlit run app.py
```

## 📁 Project Structure

```
Medical-agent/
├── app.py                     # Main Streamlit application
├── ingest.py                  # Vector database creation script
├── requirements.txt           # Python dependencies
├── env_template.txt          # Environment variables template
├── install.py                 # Python installation script
├── install.bat                # Windows installation script
├── run_app.bat               # Windows run script
├── README.md                  # This file
├── SETUP_GUIDE.md            # Detailed setup instructions
├── TROUBLESHOOTING.md        # Common issues and solutions
├── data/
│   ├── raw/                  # Place your PDF files here
│   ├── parsed_docs/          # Parsed document images
│   └── qdrant_db/            # Alternative vector DB
└── faiss_index/              # Created by ingest.py (FAISS vector database)
```

## 🔑 API Keys Setup

### Google Gemini API

1. Visit https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy and add to `.env` file

**Free Tier:** 60 requests per minute

### Cohere API

1. Visit https://dashboard.cohere.ai/api-keys
2. Sign up for free account
3. Copy your API key
4. Add to `.env` file

**Free Tier:** 100 requests per minute

## 📚 Usage Examples

### Text Query
```
User: "What are the symptoms of diabetes?"
Agent: [Uses Web Search] → [Critique] → [Safety Check] → Response with sources
```

### Medical Document Search
```
User: "What does the brain tumor PDF say about treatment options?"
Agent: [Uses RAG with Cohere Re-ranking] → [Critique] → [Safety Check] → Response with citations
```

### Image Analysis
```
User: [Uploads X-ray image] "Analyze this chest X-ray"
Agent: [Uses Vision Model] → [Critique] → [Safety Check] → Detailed analysis with disclaimer
```

## ⚙️ Configuration

### Environment Variables

```bash
# Required
GOOGLE_API_KEY=your_google_api_key
COHERE_API_KEY=your_cohere_api_key

# Optional (for debugging)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=medical-agent
```

### Customization

Edit `app.py` to customize:

- **LLM Model**: Change `model="models/gemini-1.5-pro-latest"` to other Gemini models
- **Temperature**: Adjust `temperature=0.1` for creativity (0.0 = deterministic, 1.0 = creative)
- **Retrieval Count**: Modify `search_kwargs={"k": 5}` for more/fewer RAG results
- **Re-ranking Count**: Change `top_n=3` in CohereRerank for more/fewer final results
- **Chunk Size**: Edit `ingest.py` chunk_size and chunk_overlap for different splitting

## 🔧 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Python not found | Install Python 3.9+ and add to PATH |
| Module not found | Run `pip install -r requirements.txt` |
| FAISS index not found | Run `python ingest.py` |
| API key errors | Check `.env` file has valid keys |
| Cohere import error | Run `pip install langchain-cohere cohere` |

**Full troubleshooting guide:** See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

## 📦 Dependencies

### Core Framework
- `streamlit` - Web interface
- `langchain` - LLM framework
- `langgraph` - Multi-agent orchestration
- `langchain-core` - Core components

### AI/ML Services
- `langchain-google-genai` - Google Gemini integration
- `langchain-cohere` - Cohere re-ranking
- `cohere` - Cohere SDK

### Vector Database & Search
- `faiss-cpu` - Vector similarity search
- `duckduckgo-search` - Web search

### Document Processing
- `pypdf` - PDF parsing
- `Pillow` - Image processing
- `langchain-text-splitters` - Text chunking

## 🎯 Agent Workflow

1. **Router Agent**: Analyzes query and routes to appropriate agent
2. **Vision Agent**: Handles medical image analysis
3. **RAG Agent**: Searches internal documents with re-ranking
4. **Web Search Agent**: Fetches current information from web
5. **Critique Agent**: Evaluates response quality
6. **Safety Check Agent**: Adds disclaimers and citations

## 🧪 Testing

```bash
# Test imports
python -c "from langchain_cohere import CohereRerank; print('✓ Cohere working')"

# Test RAG system
python -c "from langchain_community.vectorstores import FAISS; print('✓ FAISS working')"

# Test Streamlit
streamlit hello
```

## 📊 Performance Tips

1. **Use virtual environment** to avoid conflicts
2. **Enable LangSmith tracing** for debugging
3. **Adjust chunk size** in ingest.py based on document type
4. **Use Cohere re-ranking** for better RAG results
5. **Monitor API usage** to stay within free tiers

## 🔒 Security Notes

- Never commit `.env` file with real API keys
- API keys should be kept private
- The app includes safety disclaimers for medical advice
- Not a substitute for professional medical consultation

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

- **Setup Issues**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Errors**: See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Questions**: Open an issue on GitHub

## 🙏 Acknowledgments

- **LangChain** for the amazing framework
- **Google** for Gemini API
- **Cohere** for re-ranking capabilities
- **Streamlit** for the beautiful UI framework

## ⚠️ Disclaimer

This is an AI assistant for educational and informational purposes. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified health providers with questions regarding medical conditions.

---

**Made with ❤️ using LangGraph, Gemini, and Cohere**

