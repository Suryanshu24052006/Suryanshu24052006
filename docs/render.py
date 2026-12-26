"""Re-renders docs/img/*.webp from the Three.js scene: python docs/render.py [project ids]
Needs Pillow and Chrome or Edge (set BROWSER to its path)."""
import base64, functools, http.server, io, os, pathlib, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

DOCS = pathlib.Path(__file__).resolve().parent
BROWSER = os.environ.get("BROWSER", r"C:\Program Files\Google\Chrome\Application\chrome.exe")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

def capture(project, port):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        dom = subprocess.run([BROWSER, "--headless=new", f"--user-data-dir={profile}", "--no-first-run", "--enable-unsafe-swiftshader",
                              "--window-size=1100,700", "--dump-dom", f"http://127.0.0.1:{port}/?shot#{project}"],
                             capture_output=True, timeout=60).stdout.decode("utf8", "ignore")
    return [Image.open(io.BytesIO(base64.b64decode(b))).convert("RGB") for b in re.findall(r"data:image/webp;base64,([\w+/=]+)", dom)]

def render(project, port):
    for _ in range(4):  # a busy machine can return the page before it has drawn
        frames = capture(project, port)
        if len(frames) == 20: break
    else: raise SystemExit(f"{project}: no complete set of frames")
    out = DOCS / "img" / f"{project}.webp"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=80, loop=0, quality=82, method=4)
    return f"{out.name}: {frames[0].size}, {out.stat().st_size // 1024} KB"

server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(DOCS)))
threading.Thread(target=server.serve_forever, daemon=True).start()
ids = sys.argv[1:] or re.findall(r"id: '(\w+)'", (DOCS / "projects.js").read_text(encoding="utf8"))
with ThreadPoolExecutor(2) as pool:
    for line in pool.map(lambda i: render(i, server.server_port), ids): print(line, flush=True)
