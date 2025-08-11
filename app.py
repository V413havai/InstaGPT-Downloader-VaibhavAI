
import os
from flask import Flask, render_template, request, send_from_directory, redirect, url_for, flash
from werkzeug.utils import secure_filename
import yt_dlp

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "devkey")
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_reel(url: str, cookies_path: str | None = None):
    ydl_opts = {
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(uploader)s_%(id)s_%(title).200B.%(ext)s"),
        # Instagram usually provides at most 1080x1920 for Reels.
        # We still ask yt-dlp for best available.
        "format": "bv*+ba/b",
        "merge_output_format": "mp4",
        "noprogress": True,
        "quiet": True,
        "writesubtitles": False,
        "ignoreerrors": False,
        "cookiefile": cookies_path if cookies_path else None,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # When a playlist-like page is supplied, info may be a dict with 'entries'
        if info is None:
            raise RuntimeError("Failed to fetch info for this URL.")
        if "entries" in info and info["entries"]:
            # Take first entry for simplicity
            entry = info["entries"][0]
            filename = ydl.prepare_filename(entry)
            if not os.path.exists(filename):
                # try with merged extension mp4
                base, _ = os.path.splitext(filename)
                merged = base + ".mp4"
                filename = merged if os.path.exists(merged) else filename
            return entry, filename
        else:
            filename = ydl.prepare_filename(info)
            if not os.path.exists(filename):
                base, _ = os.path.splitext(filename)
                merged = base + ".mp4"
                filename = merged if os.path.exists(merged) else filename
            return info, filename

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        cookies = request.files.get("cookies")
        cookies_path = None
        if cookies and cookies.filename:
            # Save cookies.txt if provided
            filename = secure_filename(cookies.filename)
            cookies_path = os.path.join(BASE_DIR, filename)
            cookies.save(cookies_path)

        if not url:
            flash("Please paste a valid Instagram Reel URL.")
            return redirect(url_for("index"))

        try:
            info, filepath = download_reel(url, cookies_path)
            relname = os.path.basename(filepath)
            fileurl = url_for("download_file", filename=relname)
            previewurl = url_for("preview_file", filename=relname)
            title = info.get("title") or "Instagram Reel"
            return render_template("done.html", title=title, fileurl=fileurl, previewurl=previewurl, filename=relname)
        except Exception as e:
            flash(f"Error: {e}")
            return redirect(url_for("index"))
        finally:
            if cookies_path and os.path.exists(cookies_path):
                try:
                    os.remove(cookies_path)
                except OSError:
                    pass

    return render_template("index.html")

@app.route("/downloads/<path:filename>")
def download_file(filename):
    return send_from_directory(DOWNLOAD_DIR, filename, as_attachment=True)

@app.route("/preview/<path:filename>")
def preview_file(filename):
    # Simple video preview page
    return render_template("preview.html", videopath=url_for("static_video", filename=filename), filename=filename)

@app.route("/video/<path:filename>")
def static_video(filename):
    # Raw file server for <video> tag
    return send_from_directory(DOWNLOAD_DIR, filename)

if __name__ == "__main__":
    # Run the app
    app.run(host="0.0.0.0", port=5000, debug=False)
