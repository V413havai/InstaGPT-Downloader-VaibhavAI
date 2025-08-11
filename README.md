
# Instagram Reel Downloader (Local)

A tiny local web app (Flask + yt-dlp) that downloads publicly accessible Instagram Reels in the **highest available quality** (Instagram usually caps Reels at 1080x1920). It also gives you a **preview** page and a **download** link.

> Respect Instagram's Terms and creator rights. Only download content you have the rights to save/use.

## 1) Prereqs

- **Python 3.10+**
- **ffmpeg** installed and available in PATH (for merging video+audio nicely)
- Internet access (your machine)
- Optional: a `cookies.txt` (export from your browser) for private reels you can already view in your account.

## 2) Install

```bash
cd ig_reel_downloader
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## 3) Run

```bash
python app.py
```

Then open **http://localhost:5000**

## 4) Use

- Paste a Reel URL like `https://www.instagram.com/reel/XXXXXXXX/`
- Optionally upload `cookies.txt` if the reel is private but visible to your account
- Click **Download**. After it finishes, you'll see a **Preview** link and a **Download file** button.
- The file is saved inside `downloads/`

## Notes

- **4K**: Instagram Reels aren't provided in true 4K. You'll get the best available (commonly 1080x1920 at up to 60fps).
- **Playlists / multi-posts**: If the supplied URL resolves to multiple items, the app will take the first one.
- **Troubleshooting**:
  - Update yt-dlp regularly: `pip install -U yt-dlp`
  - Ensure `ffmpeg -version` works in your terminal.
  - If you see login-required errors, export cookies and upload them on the form.
