@echo off
setlocal
cd /d "%~dp0backend"
if not exist ".venv\Scripts\python.exe" (
  echo Creating Python virtual environment...
  python -m venv .venv
  if errorlevel 1 goto failed
)
call ".venv\Scripts\activate.bat"
python -c "import fastapi, uvicorn" >nul 2>&1
if errorlevel 1 (
  echo Installing backend dependencies...
  python -m pip install -r requirements.txt
  if errorlevel 1 goto failed
)
echo Starting NEXVORA API at http://127.0.0.1:8000
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
goto end
:failed
echo Backend setup failed. Check that Python 3.10+ is installed and available as "python".
pause
:end
