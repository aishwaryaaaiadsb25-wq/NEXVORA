#!/usr/bin/env bash
# NEXVORA frontend for macOS / Linux
set -e
cd "$(dirname "$0")"
command -v node >/dev/null 2>&1 || { echo "Node.js is not installed. Get the LTS version from https://nodejs.org/"; exit 1; }
[ -d node_modules/vite ] || { echo "Installing frontend dependencies..."; npm install; }
echo "Starting NEXVORA frontend at http://localhost:5173"
npm run dev -- --host 127.0.0.1
