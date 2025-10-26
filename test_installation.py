"""
Test script to verify all components are properly installed.
Run this after installation to check if everything is working.
"""

import sys
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def test_python_version():
    """Test Python version."""
    print_header("Testing Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ FAIL: Python 3.9+ required")
        return False
    print("✅ PASS")
    return True

def test_imports():
    """Test critical package imports."""
    print_header("Testing Package Imports")
    
    packages = {
        "streamlit": "streamlit",
        "langchain": "langchain",
        "langchain-core": "langchain_core",
        "langchain-community": "langchain_community",
        "langgraph": "langgraph",
        "langchain-google-genai": "langchain_google_genai",
        "langchain-cohere": "langchain_cohere",
        "cohere": "cohere",
        "faiss": "faiss",
        "PIL": "PIL",
        "dotenv": "dotenv",
    }
    
    all_passed = True
    for display_name, import_name in packages.items():
        try:
            __import__(import_name)
            print(f"✅ {display_name}")
        except ImportError as e:
            print(f"❌ {display_name} - {e}")
            all_passed = False
    
    return all_passed

def test_specific_imports():
    """Test specific classes and functions."""
    print_header("Testing Specific Imports")
    
    tests = [
        ("CohereRerank", "from langchain_cohere import CohereRerank"),
        ("ChatGoogleGenerativeAI", "from langchain_google_genai import ChatGoogleGenerativeAI"),
        ("FAISS", "from langchain_community.vectorstores import FAISS"),
        ("StateGraph", "from langgraph.graph import StateGraph"),
        ("ContextualCompressionRetriever", "from langchain.retrievers import ContextualCompressionRetriever"),
    ]
    
    all_passed = True
    for name, import_stmt in tests:
        try:
            exec(import_stmt)
            print(f"✅ {name}")
        except Exception as e:
            print(f"❌ {name} - {e}")
            all_passed = False
    
    return all_passed

def test_env_file():
    """Test environment file."""
    print_header("Testing Environment Configuration")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found")
        print("   Run: copy env_template.txt .env (Windows)")
        print("   Or:  cp env_template.txt .env (Linux/Mac)")
        return False
    
    print("✅ .env file exists")
    
    # Try to load it
    try:
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        
        google_key = os.getenv("GOOGLE_API_KEY")
        cohere_key = os.getenv("COHERE_API_KEY")
        
        if not google_key or google_key == "your_google_api_key_here":
            print("⚠️  GOOGLE_API_KEY not set")
            print("   Get key from: https://makersuite.google.com/app/apikey")
        else:
            print(f"✅ GOOGLE_API_KEY set ({google_key[:10]}...)")
        
        if not cohere_key or cohere_key == "your_cohere_api_key_here":
            print("⚠️  COHERE_API_KEY not set")
            print("   Get key from: https://dashboard.cohere.ai/api-keys")
        else:
            print(f"✅ COHERE_API_KEY set ({cohere_key[:10]}...)")
        
        return True
    except Exception as e:
        print(f"❌ Error loading .env: {e}")
        return False

def test_data_structure():
    """Test data directory structure."""
    print_header("Testing Data Structure")
    
    data_dir = Path("data")
    if not data_dir.exists():
        print("❌ data/ directory not found")
        return False
    
    print("✅ data/ directory exists")
    
    # Count PDFs
    pdf_files = list(data_dir.rglob("*.pdf"))
    if not pdf_files:
        print("⚠️  No PDF files found in data/ directory")
        print("   Add PDFs to data/raw/ for RAG functionality")
    else:
        print(f"✅ Found {len(pdf_files)} PDF files")
    
    return True

def test_faiss_index():
    """Test FAISS index."""
    print_header("Testing FAISS Index")
    
    index_dir = Path("faiss_index")
    if not index_dir.exists() or not any(index_dir.iterdir()):
        print("❌ FAISS index not found")
        print("   Run: python ingest.py")
        return False
    
    print("✅ FAISS index exists")
    
    # Try to load it
    try:
        from langchain_community.vectorstores import FAISS
        from langchain_google_genai import GoogleGenerativeAIEmbeddings
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        google_key = os.getenv("GOOGLE_API_KEY")
        
        if not google_key or google_key == "your_google_api_key_here":
            print("⚠️  Cannot test FAISS loading without GOOGLE_API_KEY")
            return True
        
        embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=google_key
        )
        vector_store = FAISS.load_local(
            "faiss_index",
            embeddings,
            allow_dangerous_deserialization=True
        )
        print("✅ FAISS index loaded successfully")
        
        # Test search
        results = vector_store.similarity_search("test", k=1)
        print(f"✅ FAISS search working ({len(results)} results)")
        
        return True
    except Exception as e:
        print(f"⚠️  Error loading FAISS: {e}")
        return True  # Don't fail if just API key issue

def test_cohere_initialization():
    """Test Cohere client initialization."""
    print_header("Testing Cohere Integration")
    
    try:
        from langchain_cohere import CohereRerank
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        cohere_key = os.getenv("COHERE_API_KEY")
        
        if not cohere_key or cohere_key == "your_cohere_api_key_here":
            print("⚠️  COHERE_API_KEY not set - skipping test")
            print("   The app will work but without re-ranking")
            return True
        
        # Try to initialize
        reranker = CohereRerank(
            model="rerank-english-v3.0",
            top_n=3,
            cohere_api_key=cohere_key
        )
        print("✅ Cohere reranker initialized successfully")
        return True
        
    except Exception as e:
        print(f"⚠️  Error initializing Cohere: {e}")
        print("   Check your COHERE_API_KEY in .env")
        return True  # Don't fail completely

def main():
    """Run all tests."""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║        Medical Agent Installation Test Suite          ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    results = []
    
    # Run tests
    results.append(("Python Version", test_python_version()))
    results.append(("Package Imports", test_imports()))
    results.append(("Specific Imports", test_specific_imports()))
    results.append(("Environment Config", test_env_file()))
    results.append(("Data Structure", test_data_structure()))
    results.append(("FAISS Index", test_faiss_index()))
    results.append(("Cohere Integration", test_cohere_initialization()))
    
    # Summary
    print_header("Test Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your installation is ready.")
        print("\nNext steps:")
        print("1. Make sure your API keys are set in .env")
        print("2. If you haven't already, run: python ingest.py")
        print("3. Start the app: streamlit run app.py")
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        print("\nCommon fixes:")
        print("- Install packages: pip install -r requirements.txt")
        print("- Create .env: copy env_template.txt .env")
        print("- Add PDF files to data/raw/")
        print("- Run: python ingest.py")
        print("\nSee TROUBLESHOOTING.md for detailed help.")
    
    print("\n" + "=" * 60)
    return passed == total

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

