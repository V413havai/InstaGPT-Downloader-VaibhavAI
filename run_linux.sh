#!/usr/bin/env bash
# One-click runner for Linux
set -e
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python3 not found. Install from your package manager."
  exit 1
fi

python3 - <<'PY'
import sys
assert sys.version_info[:2] >= (3,10), "Need Python 3.10+"
PY

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg not found. Install it (e.g., sudo apt install ffmpeg)."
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
