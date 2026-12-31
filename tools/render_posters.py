#!/usr/bin/env python3
"""Render poster images for every catalogue entry that has a GLB preview.
Usage: python3 tools/render_posters.py [site_dir]   (serves site_dir on a local port, uses Playwright Chromium)
"""
import json, os, sys, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
PAGE = """<!doctype html><html><body style="margin:0;background:radial-gradient(circle at 50%% 40%%,#1b2030,#0b0d12)">
<script type="module" src="/vendor/model-viewer.min.js"></script>
<model-viewer id="m" src="/%s" camera-orbit="-35deg 62deg auto" field-of-view="17deg" shadow-intensity="1.2" exposure="1.1"
 style="width:960px;height:720px;background:transparent"></model-viewer></body></html>"""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def main():
    handler = functools.partial(Q, directory=SITE)
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as srv:
        port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
        models = json.load(open(os.path.join(SITE, "data/models.json")))
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
            pg = b.new_page(viewport={"width": 960, "height": 720})
            for m in models:
                if not m.get("preview"): continue
                html = os.path.join(SITE, "_render.html"); open(html, "w").write(PAGE % m["preview"])
                pg.goto(f"http://127.0.0.1:{port}/_render.html")
                pg.wait_for_function("document.getElementById('m') && document.getElementById('m').loaded", timeout=60000)
                pg.wait_for_timeout(1500)
                out = os.path.join(SITE, m.get("poster") or f"models/{m['id']}/poster.webp")
                png = out.rsplit(".", 1)[0] + ".png"
                pg.screenshot(path=png)
                try:
                    from PIL import Image
                    Image.open(png).convert("RGB").resize((640, 480)).save(out, "WEBP", quality=82); os.remove(png)
                except Exception: out = png
                print("poster", m["id"], out)
            b.close()
        os.remove(os.path.join(SITE, "_render.html"))
main()
