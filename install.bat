@echo off
echo ========================================
echo Medical Agent Installation Script
echo ========================================
echo.

REM Try to find Python
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found in PATH!
    echo.
    echo Please install Python 3.9 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo Found Python:
python --version
echo.

echo Step 1: Uninstalling old/conflicting packages...
echo ================================================
pip uninstall -y langchain langchain-cohere cohere duckduckgo-search ddgs langchain-community 2>nul

echo.
echo Step 2: Upgrading pip...
echo ================================================
python -m pip install --upgrade pip

echo.
echo Step 3: Installing requirements...
echo ================================================
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Installation failed!
    echo.
    echo Try running manually:
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo.
echo Step 4: Verifying installation...
echo ================================================
python -c "import streamlit; print('✓ streamlit')"
python -c "import langchain; print('✓ langchain')"
python -c "import langchain_cohere; print('✓ langchain-cohere')"
python -c "import cohere; print('✓ cohere')"
python -c "from langchain_google_genai import ChatGoogleGenerativeAI; print('✓ langchain-google-genai')"
python -c "import faiss; print('✓ faiss-cpu')"

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Copy env_template.txt to .env
echo 2. Edit .env and add your API keys
echo 3. Run: python ingest.py (to create vector database)
echo 4. Run: streamlit run app.py (to start the app)
echo.
pause

