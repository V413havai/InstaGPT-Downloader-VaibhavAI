@echo off
REM One-click runner for Windows
setlocal
where python >nul 2>&1
if errorlevel 1 (
  echo Python is not installed. Install Python 3.10+ from https://www.python.org/downloads/ and re-run.
  pause
  exit /b 1
)
python -c "import sys; assert sys.version_info[:2] >= (3,10), 'Need Python 3.10+'" || goto :pyfail

if not exist .venv (
  python -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Starting server...
python app.py
goto :eof

:pyfail
echo Please install Python 3.10 or newer.
pause
