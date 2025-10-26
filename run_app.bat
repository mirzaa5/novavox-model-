@echo off
echo Starting Medical Agent...
echo.

REM Check if Python is available
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found!
    echo Please run install.bat first.
    pause
    exit /b 1
)

REM Check if .env exists
if not exist .env (
    echo WARNING: .env file not found!
    echo.
    if exist env_template.txt (
        echo Creating .env from template...
        copy env_template.txt .env
        echo.
        echo Please edit .env and add your API keys:
        echo   - GOOGLE_API_KEY
        echo   - COHERE_API_KEY
        echo.
        echo Then run this script again.
        pause
        exit /b 1
    )
)

REM Check if FAISS index exists
if not exist faiss_index (
    echo WARNING: FAISS index not found!
    echo.
    echo Please run: python ingest.py
    echo.
    pause
    exit /b 1
)

echo Starting Streamlit app...
echo Opening browser at http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
python -m streamlit run app.py

