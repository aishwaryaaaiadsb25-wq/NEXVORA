@echo off
setlocal
cd /d "%~dp0"
where node >nul 2>&1
if errorlevel 1 (
  echo Node.js is not installed or not in PATH.
  echo Install the current LTS version from https://nodejs.org/
  pause
  exit /b 1
)
if not exist "node_modules\vite" (
  echo Installing frontend dependencies...
  call npm install
  if errorlevel 1 goto failed
)
echo Starting NEXVORA frontend at http://localhost:5173
call npm run dev -- --host 127.0.0.1
goto end
:failed
echo Frontend setup failed. Check your internet connection and package.json.
pause
:end
