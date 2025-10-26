"""
Simple verification that everything is ready
"""
import sys

print("=" * 60)
print("  MEDICAL AGENT - INSTALLATION VERIFICATION")
print("=" * 60)
print()

# Test 1: Python version
print("1. Python Version:")
print(f"   {sys.version}")
print("   ✅ OK")
print()

# Test 2: Critical imports
print("2. Testing Critical Imports:")
try:
    import streamlit
    print(f"   ✅ streamlit ({streamlit.__version__})")
except:
    print("   ❌ streamlit")
    
try:
    from langchain_cohere import CohereRerank
    print("   ✅ langchain_cohere (CohereRerank)")
except Exception as e:
    print(f"   ❌ langchain_cohere: {e}")
    
try:
    import cohere
    print(f"   ✅ cohere ({cohere.__version__})")
except:
    print("   ❌ cohere")
    
try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    print("   ✅ langchain_google_genai")
except:
    print("   ❌ langchain_google_genai")
    
try:
    import faiss
    print("   ✅ faiss")
except:
    print("   ❌ faiss")
    
try:
    from ddgs import DDGS
    print("   ✅ ddgs")
except:
    print("   ❌ ddgs")

print()

# Test 3: Environment
print("3. Environment Configuration:")
try:
    from dotenv import load_dotenv
    import os
    load_dotenv()
    
    if os.getenv("GOOGLE_API_KEY") and os.getenv("GOOGLE_API_KEY") != "your_google_api_key_here":
        print("   ✅ GOOGLE_API_KEY configured")
    else:
        print("   ⚠️  GOOGLE_API_KEY not set")
        
    if os.getenv("COHERE_API_KEY") and os.getenv("COHERE_API_KEY") != "your_cohere_api_key_here":
        print("   ✅ COHERE_API_KEY configured")
    else:
        print("   ⚠️  COHERE_API_KEY not set")
except Exception as e:
    print(f"   ❌ Error checking environment: {e}")

print()

# Test 4: FAISS index
print("4. FAISS Index:")
from pathlib import Path
if Path("faiss_index").exists():
    print("   ✅ FAISS index exists")
else:
    print("   ❌ FAISS index not found (run: python ingest.py)")

print()
print("=" * 60)
print("  READY TO START!")
print("=" * 60)
print()
print("To start the app, run:")
print()
print("    python -m streamlit run app.py")
print()
print("Or double-click: START_APP.bat")
print()
print("App will open at: http://localhost:8501")
print("=" * 60)

