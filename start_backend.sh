#!/usr/bin/env bash
# NEXVORA backend for macOS / Linux
set -e
cd "$(dirname "$0")/backend"
if [ ! -d .venv ]; then
  echo "Creating Python virtual environment..."
  python3 -m venv .venv
fi
source .venv/bin/activate
python -c "import fastapi, uvicorn" >/dev/null 2>&1 || {
  echo "Installing backend dependencies..."
  python -m pip install -r requirements.txt
}
echo "Starting NEXVORA API at http://127.0.0.1:8000"
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
