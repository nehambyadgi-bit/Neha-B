@echo off
REM One-click run helper (Windows)
cd /d "%~dp0"
if not exist venv (
  echo Creating virtual environment...
  python -m venv venv
)
call venv\Scripts\activate
pip install -q -r requirements.txt
echo Starting the app at http://localhost:8501 ...
streamlit run app.py
