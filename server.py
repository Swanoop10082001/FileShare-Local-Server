"""
Local File Server - Cloudflare Tunnel + Password Protection + Delete
- Files stay on YOUR machine (uploads folder next to this script)
- Cloudflare gives a public HTTPS URL (no account needed)
- Humans visiting the link see a password prompt page
- AI gets a direct link with password embedded (shown after upload)

CHANGE THE PASSWORD BELOW before running:
"""

import http.server
import socketserver
import os
import socket
import cgi
import urllib.parse
import shutil
import json
import threading
import re
import subprocess
from pathlib import Path

PORT      = 8765
BASE_DIR  = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# ── SET YOUR PASSWORD HERE ────────────────────────────────────────────────────
FILE_PASSWORD = "U@#2614"
# ─────────────────────────────────────────────────────────────────────────────

public_base_url = None


# ── Cloudflare Tunnel ─────────────────────────────────────────────────────────

def get_cloudflared():
    exe = BASE_DIR / "cloudflared.exe"
    if exe.exists():
        return exe
    import urllib.request
    url = ("https://github.com/cloudflare/cloudflared/releases/latest"
           "/download/cloudflared-windows-amd64.exe")
    print("  Downloading cloudflared.exe from Cloudflare...")
    urllib.request.urlretrieve(url, exe)
    print(f"  Saved to {exe}")
    return exe


def start_tunnel():
    global public_base_url
    try:
        exe = get_cloudflared()
    except Exception as e:
        _fallback(f"Could not get cloudflared: {e}")
        return

    url_found = threading.Event()

    def read_output(proc):
        global public_base_url
        for raw in proc.stdout:
            line = raw.strip()
            m = re.search(r'https://[\w\-]+\.trycloudflare\.com', line)
            if m:
                public_base_url = m.group(0).rstrip("/")
                print(f"\n  Cloudflare tunnel active!")
                print(f"  Public URL : {public_base_url}\n")
                url_found.set()

    try:
        proc = subprocess.Popen(
            [str(exe), "tunnel", "--url", f"http://localhost:{PORT}", "--no-autoupdate"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        threading.Thread(target=read_output, args=(proc,), daemon=True).start()
        if not url_found.wait(timeout=30):
            proc.kill()
            raise TimeoutError("Tunnel URL not received within 30s")
    except Exception as e:
        _fallback(str(e))


def _fallback(reason):
    global public_base_url
    local_ip = get_local_ip()
    public_base_url = f"http://{local_ip}:{PORT}"
    print(f"\n  WARNING: Tunnel failed: {reason}")
    print(f"  Using local IP: {public_base_url}\n")


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


# ── Password prompt HTML ──────────────────────────────────────────────────────

def password_page(filename, error=False):
    err_html = '<p style="color:#e74c3c;margin-bottom:14px;">Wrong password. Try again.</p>' if error else ''
    return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Protected File</title>
<style>
  body{{font-family:'Segoe UI',sans-serif;background:#f0f2f5;display:flex;align-items:center;
        justify-content:center;min-height:100vh;margin:0}}
  .box{{background:#fff;border-radius:16px;box-shadow:0 4px 24px rgba(0,0,0,.1);
        padding:40px;width:360px;text-align:center}}
  h2{{margin-bottom:6px;color:#2c3e50}}
  .fname{{font-size:.85rem;color:#888;margin-bottom:24px;word-break:break-all}}
  input{{width:100%;padding:12px 14px;border:2px solid #d0d8e4;border-radius:8px;
         font-size:1rem;margin-bottom:14px;box-sizing:border-box}}
  input:focus{{outline:none;border-color:#3498db}}
  button{{width:100%;padding:13px;background:linear-gradient(135deg,#3498db,#2980b9);
          color:#fff;border:none;border-radius:8px;font-size:1rem;font-weight:700;cursor:pointer}}
  button:hover{{opacity:.92}}
  .lock{{font-size:2.5rem;margin-bottom:12px}}
</style></head>
<body><div class="box">
  <div class="lock">🔒</div>
  <h2>Protected File</h2>
  <div class="fname">{filename}</div>
  {err_html}
  <form method="POST">
    <input type="password" name="pass" placeholder="Enter password" autofocus>
    <button type="submit">Access File</button>
  </form>
</div></body></html>""".encode()


# ── HTTP Handler ──────────────────────────────────────────────────────────────

class FileHandler(http.server.BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        msg = format % args
        if '/ping' not in msg and '/config' not in msg:
            print(f"  [{self.address_string()}] {msg}")

    def send_cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(200); self.send_cors(); self.end_headers()

    # ── GET ──────────────────────────────────────────────────────────────────

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path   = parsed.path
        params = urllib.parse.parse_qs(parsed.query)

        # Serve HTML uploader
        if path in ('/', '/index.html', '/FileUploader.html'):
            html = (BASE_DIR / "FileUploader.html").read_bytes()
            self.send_response(200); self.send_cors()
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html))); self.end_headers()
            self.wfile.write(html); return

        if path == '/ping':
            self.send_response(200); self.send_cors()
            self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(b"ok"); return

        if path == '/config':
            is_cf = public_base_url and "trycloudflare.com" in public_base_url
            payload = json.dumps({"public_url": public_base_url, "is_cloudflare": is_cf}).encode()
            self.send_response(200); self.send_cors()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload))); self.end_headers()
            self.wfile.write(payload); return

        # File access
        if path.startswith("/files/"):
            filename  = os.path.basename(urllib.parse.unquote(path[7:]))
            file_path = UPLOAD_DIR / filename

            if not file_path.exists():
                self.send_response(404); self.end_headers()
                self.wfile.write(b"File not found"); return

            # Check password in URL (?pass=...)
            pw = params.get('pass', [''])[0]
            if pw != FILE_PASSWORD:
                # Show password page for browser users
                body = password_page(filename)
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers()
                self.wfile.write(body); return

            self._serve_file(file_path); return

        self.send_response(404); self.end_headers()

    # ── POST ─────────────────────────────────────────────────────────────────

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path   = parsed.path

        # Password form submission from browser
        if path.startswith("/files/"):
            filename  = os.path.basename(urllib.parse.unquote(path[7:]))
            file_path = UPLOAD_DIR / filename

            if not file_path.exists():
                self.send_response(404); self.end_headers()
                self.wfile.write(b"File not found"); return

            length = int(self.headers.get("Content-Length", 0))
            body   = self.rfile.read(length).decode()
            params = urllib.parse.parse_qs(body)
            pw     = params.get('pass', [''])[0]

            if pw == FILE_PASSWORD:
                self._serve_file(file_path)
            else:
                body = password_page(filename, error=True)
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers()
                self.wfile.write(body)
            return

        # File upload
        if path == "/upload":
            self._handle_upload(); return

        # Delete file
        if path == "/delete":
            self._handle_delete(); return

        self.send_response(404); self.end_headers()

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _serve_file(self, file_path):
        mime = _mime(file_path.suffix.lower())
        self.send_response(200); self.send_cors()
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(file_path.stat().st_size))
        self.send_header("Content-Disposition", f'inline; filename="{file_path.name}"')
        self.end_headers()
        with open(file_path, "rb") as f:
            shutil.copyfileobj(f, self.wfile)

    def _handle_upload(self):
        ct = self.headers.get("Content-Type", "")
        if "multipart/form-data" not in ct:
            self.send_response(400); self.end_headers()
            self.wfile.write(b"Expected multipart/form-data"); return

        form = cgi.FieldStorage(
            fp=self.rfile, headers=self.headers,
            environ={"REQUEST_METHOD": "POST", "CONTENT_TYPE": ct},
        )
        item = form["file"]
        if not item.filename:
            self.send_response(400); self.end_headers()
            self.wfile.write(b"No file"); return

        filename  = os.path.basename(item.filename)
        save_path = UPLOAD_DIR / filename
        stem, suffix = Path(filename).stem, Path(filename).suffix
        n = 2
        while save_path.exists():
            save_path = UPLOAD_DIR / f"{stem}_{n}{suffix}"; n += 1

        with open(save_path, "wb") as f:
            shutil.copyfileobj(item.file, f)

        base      = public_base_url or f"http://{get_local_ip()}:{PORT}"
        clean_url = f"{base}/files/{urllib.parse.quote(save_path.name)}"
        ai_url    = f"{clean_url}?pass={urllib.parse.quote(FILE_PASSWORD)}"

        print(f"\n  Saved : {save_path.name}")
        print(f"  Link  : {clean_url}\n")

        payload = json.dumps({"filename": save_path.name, "url": clean_url, "ai_url": ai_url}).encode()
        self.send_response(200); self.send_cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload))); self.end_headers()
        self.wfile.write(payload)

    def _handle_delete(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            data     = json.loads(self.rfile.read(length))
            pw       = data.get("password", "")
            filename = os.path.basename(data.get("filename", ""))
        except Exception:
            self.send_response(400); self.end_headers()
            self.wfile.write(b"Bad request"); return

        if pw != FILE_PASSWORD:
            self.send_response(403); self.send_cors(); self.end_headers()
            self.wfile.write(b"Wrong password"); return

        file_path = UPLOAD_DIR / filename
        if file_path.exists():
            file_path.unlink()
            print(f"  Deleted: {filename}")
            self.send_response(200); self.send_cors()
            self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(b"deleted")
        else:
            self.send_response(404); self.end_headers()
            self.wfile.write(b"File not found")


def _mime(ext):
    return {
        ".pdf":  "application/pdf",
        ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ".doc":  "application/msword",
        ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ".xls":  "application/vnd.ms-excel",
        ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
        ".txt":  "text/plain",
        ".csv":  "text/csv",
        ".png":  "image/png",
        ".jpg":  "image/jpeg",
        ".jpeg": "image/jpeg",
        ".json": "application/json",
    }.get(ext, "application/octet-stream")


# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("  FileShare - Cloudflare Tunnel + Password Auth")
    print("=" * 55)
    print(f"  Local UI   : http://localhost:{PORT}")
    print(f"  Password   : {FILE_PASSWORD}")
    print(f"  Files      : {UPLOAD_DIR}")
    print(f"  Starting Cloudflare tunnel...")

    start_tunnel()

    print(f"  Press Ctrl+C to stop")
    print("=" * 55 + "\n")

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), FileHandler) as httpd:
        httpd.serve_forever()
