"""
Installation and Setup Script for Medical Agent
This script helps automate the setup process.
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{'='*60}")
    print(f"🔧 {description}")
    print(f"{'='*60}")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        if result.stderr:
            print("Warnings:", result.stderr)
        print(f"✅ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    print("\n🐍 Checking Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ Python 3.9 or higher is required!")
        print("Please upgrade Python and try again.")
        return False
    
    print("✅ Python version is compatible")
    return True

def check_env_file():
    """Check if .env file exists and has required keys."""
    print("\n🔑 Checking environment variables...")
    
    env_file = Path(".env")
    template_file = Path("env_template.txt")
    
    if not env_file.exists():
        print("⚠️  .env file not found!")
        if template_file.exists():
            print("📋 Creating .env from template...")
            try:
                with open(template_file, 'r') as src:
                    content = src.read()
                with open(".env", 'w') as dst:
                    dst.write(content)
                print("✅ .env file created!")
                print("⚠️  Please edit .env and add your API keys:")
                print("   - GOOGLE_API_KEY")
                print("   - COHERE_API_KEY")
                return False
            except Exception as e:
                print(f"❌ Error creating .env: {e}")
                return False
        else:
            print("❌ env_template.txt not found!")
            return False
    
    # Check if keys are set
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        google_key = os.getenv("GOOGLE_API_KEY")
        cohere_key = os.getenv("COHERE_API_KEY")
        
        if not google_key or google_key == "your_google_api_key_here":
            print("⚠️  GOOGLE_API_KEY not set in .env")
            print("   Get it from: https://makersuite.google.com/app/apikey")
            return False
        
        if not cohere_key or cohere_key == "your_cohere_api_key_here":
            print("⚠️  COHERE_API_KEY not set in .env")
            print("   Get it from: https://dashboard.cohere.ai/api-keys")
            print("   (App will work without it, but with reduced performance)")
        
        print("✅ Environment variables configured")
        return True
        
    except Exception as e:
        print(f"⚠️  Error checking .env: {e}")
        return False

def check_pdfs():
    """Check if PDF files exist."""
    print("\n📄 Checking for PDF files...")
    
    data_dir = Path("data")
    if not data_dir.exists():
        print("⚠️  data/ directory not found")
        return False
    
    pdf_files = list(data_dir.rglob("*.pdf"))
    
    if not pdf_files:
        print("⚠️  No PDF files found in data/ directory")
        print("   Add PDF files to data/raw/ before running ingest.py")
        return False
    
    print(f"✅ Found {len(pdf_files)} PDF files")
    for pdf in pdf_files[:5]:  # Show first 5
        print(f"   - {pdf}")
    if len(pdf_files) > 5:
        print(f"   ... and {len(pdf_files) - 5} more")
    
    return True

def check_faiss_index():
    """Check if FAISS index exists."""
    print("\n🗄️  Checking FAISS index...")
    
    index_path = Path("faiss_index")
    if not index_path.exists() or not any(index_path.iterdir()):
        print("⚠️  FAISS index not found")
        print("   Run: python ingest.py")
        return False
    
    print("✅ FAISS index exists")
    return True

def main():
    """Main installation workflow."""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║     🏥 Medical Agent Installation Script 🏥          ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    # Step 1: Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Step 2: Uninstall conflicting packages
    print("\n" + "="*60)
    print("STEP 1: Cleaning old packages")
    print("="*60)
    
    packages_to_remove = [
        "langchain",
        "langchain-cohere",
        "cohere",
        "duckduckgo-search",
        "ddgs",
        "langchain-community"
    ]
    
    for package in packages_to_remove:
        run_command(
            f"pip uninstall -y {package}",
            f"Uninstalling {package}"
        )
    
    # Step 3: Install requirements
    print("\n" + "="*60)
    print("STEP 2: Installing packages from requirements.txt")
    print("="*60)
    
    if not run_command(
        "pip install -r requirements.txt",
        "Installing requirements"
    ):
        print("\n❌ Installation failed!")
        print("Try running manually: pip install -r requirements.txt")
        sys.exit(1)
    
    # Step 4: Verify installation
    print("\n" + "="*60)
    print("STEP 3: Verifying installation")
    print("="*60)
    
    critical_packages = [
        "streamlit",
        "langchain",
        "langchain-cohere",
        "cohere",
        "langchain-google-genai",
        "faiss-cpu"
    ]
    
    all_installed = True
    for package in critical_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} NOT installed")
            all_installed = False
    
    if not all_installed:
        print("\n❌ Some packages failed to install!")
        print("Try running: pip install -r requirements.txt")
        sys.exit(1)
    
    # Step 5: Check environment
    check_env_file()
    
    # Step 6: Check PDFs
    has_pdfs = check_pdfs()
    
    # Step 7: Check FAISS index
    has_index = check_faiss_index()
    
    # Final summary
    print("\n" + "="*60)
    print("📊 INSTALLATION SUMMARY")
    print("="*60)
    
    if not has_index and has_pdfs:
        print("\n⚠️  Next step: Create FAISS index")
        print("   Run: python ingest.py")
    elif not has_pdfs:
        print("\n⚠️  Add PDF files to data/raw/ directory")
        print("   Then run: python ingest.py")
    else:
        print("\n✅ All set! You can now run:")
        print("   streamlit run app.py")
    
    print("\n📖 For detailed instructions, see: SETUP_GUIDE.md")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Installation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

