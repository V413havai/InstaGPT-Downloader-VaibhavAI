#!/bin/bash
# One-click runner for macOS
set -e
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python3 not found. Install from https://www.python.org/downloads/"
  exit 1
fi

PYVER=$(python3 -c 'import sys; print((sys.version_info.major, sys.version_info.minor) >= (3,10))')
if [ "$PYVER" != "True" ]; then
  echo "Need Python 3.10+."
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg not found. Install via: brew install ffmpeg"
fi

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo
echo "Starting server..."
python app.py
