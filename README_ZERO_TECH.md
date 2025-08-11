
# ZERO-TECH Guide

## A) Run on your computer (no coding)

**Windows**
1. Double-click `run_windows.bat`
2. Wait until it says "Starting server..."
3. Open your browser and go to **http://localhost:5000**

**macOS**
1. Double-click `run_mac.command` (if blocked, right-click → Open)
2. When it says "Starting server...", open **http://localhost:5000**
3. If you don't have ffmpeg: run `brew install ffmpeg` in Terminal (one-time)

**Linux**
1. Double-click `run_linux.sh` (or run `bash run_linux.sh`)
2. Open **http://localhost:5000**

Paste a public Instagram Reel URL → Download or Preview.

> Instagram usually caps Reels at **1080x1920**. There is no true 4K for Reels.

---

## B) Share with everyone (free hosting)

**The easiest: Render**

1. Create a free account at **https://render.com**
2. Put these files into a new GitHub repo (everything in this folder).
3. On Render, click **New → Web Service → Connect to your GitHub repo**
4. Choose **Docker** (we already included a `Dockerfile`)
5. Click **Create Web Service** → wait ~2–3 minutes
6. Render gives you a public URL. Share that link.

That’s it. No coding.

> If you ever see "login required," you (or your visitors) can upload a `cookies.txt` exported from your own browser for reels you already have access to.
