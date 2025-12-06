@echo off
title Installing RAG Packages
color 0E
cls

echo ========================================
echo    INSTALLING RAG PACKAGES
echo ========================================
echo.

cd /d "C:\Users\Dell\Desktop\ai for cybersecuirty"

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Installing packages (wait 2-3 minutes)...
echo.

pip install tf-keras
pip install langchain-core langchain-community langchain-text-splitters faiss-cpu sentence-transformers pypdf

if errorlevel 1 (
    echo.
    echo ERROR: Installation failed!
    echo Try running this file as Administrator
    pause
    exit /b 1
)

echo.
echo ========================================
echo    BUILDING RAG KNOWLEDGE BASE
echo ========================================
echo.

cd /d "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"
python build_rag.py

echo.
echo ========================================
echo    INSTALLATION COMPLETE!
echo ========================================
echo.
echo Now run start_local.bat to start AI
echo.

pause
