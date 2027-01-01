#!/usr/bin/env python3
"""End-to-end gallery test (Playwright Chromium + axe-core). Usage: python3 tests/test_site.py [site_dir]"""
import re
import json, os, sys, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
AXE = os.environ.get("AXE_JS", "node_modules/axe-core/axe.min.js")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
fails = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
with socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=SITE)) as srv:
    port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{port}/"
    data = json.load(open(os.path.join(SITE, "data/models.json")))
    idx_html = open(os.path.join(SITE, "index.html")).read(); app_js = open(os.path.join(SITE, "app.js")).read()
    check(re.search(r'src="app\.js\?v=[\w.-]+"', idx_html) is not None, "index.html loads a versioned app.js (cache bust)")
    check('fetch("data/models.json", { cache: "no-store" })' in app_js, "catalog fetched with cache: no-store")
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        errors = []; pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
        pg.goto(base); pg.wait_for_selector(".card")
        check(pg.locator(".card").count() == len(data), f"grid shows all {len(data)} models")
        check("models" in pg.locator("#count").inner_text(), "result count announced")
        pg.fill("#q", "haram"); pg.wait_for_timeout(300)
        check(pg.locator(".card").count() == 1, "search 'haram' -> 1 result")
        pg.fill("#q", "المسجد"); pg.wait_for_timeout(300)
        check(pg.locator(".card").count() >= 1, "Arabic search works")
        pg.fill("#q", "zzzz"); pg.wait_for_timeout(300)
        check(pg.locator(".empty").count() == 1, "empty state shown")
        pg.fill("#q", ""); pg.wait_for_timeout(300)
        pg.click(".filters button:text-is('Inventions')")
        n_inv = sum(1 for m in data if m["category"] == "Inventions")
        check(pg.locator(".card").count() == n_inv, f"category filter Inventions -> {n_inv}")
        check(pg.locator(".filters button[aria-pressed=true]").inner_text() == "Inventions", "aria-pressed reflects filter")
        pg.click(".filters button:text-is('All')"); pg.check("#only-preview")
        n_prev = sum(1 for m in data if m.get("preview"))
        check(pg.locator(".card").count() == n_prev, f"preview-only filter -> {n_prev}")
        pg.uncheck("#only-preview")
        # badges must never claim availability without real https listings
        buy = sum(1 for m in data if any(str(v).startswith("https://") for v in (m.get("listings") or {}).values()))
        check(pg.locator(".badge.buy").count() == buy, f"'Available' badges match real listings ({buy})")
        # keyboard: open first preview card via Enter
        card = pg.locator(".card", has_text="Masjid al-Haram"); card.focus(); pg.keyboard.press("Enter")
        pg.wait_for_selector("dialog[open]")
        check(pg.locator("#v-name").inner_text() == "Masjid al-Haram", "dialog opens with Enter")
        pg.wait_for_function("document.getElementById('mv').loaded === true", timeout=60000)
        check(True, "GLB preview loads in model-viewer")
        check(not pg.locator("#no-model").is_visible(), "placeholder hidden when preview exists")
        real = {v for v in (data[0].get("listings") or {}).values() if str(v).startswith("https://")}
        shown = {pg.locator("#v-buy a").nth(i).get_attribute("href") for i in range(pg.locator("#v-buy a").count())}
        check(shown == real and (real or "Not listed" in pg.locator("#v-buy").inner_text()), f"buy links exactly match catalogue listings ({len(real)})")
        if real:
            check(all(pg.locator("#v-buy a").nth(i).get_attribute("rel") == "noopener" for i in range(len(real))), "buy links open safely (rel=noopener)")
        check(pg.locator("#v-credits li").count() >= 1, "image credits shown")
        pg.screenshot(path="/tmp/site-dialog.png")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        check(pg.locator("dialog[open]").count() == 0, "Escape closes dialog")
        check(pg.evaluate("document.activeElement.classList.contains('card')"), "focus returns to card")
        check(pg.evaluate("location.hash") == "", "hash cleared on close")
        nopreview = next(m["id"] for m in data if not m.get("preview"))
        pg.goto(base + "#" + nopreview); pg.wait_for_selector("dialog[open]")
        check(pg.locator("#no-model").is_visible(), "deep link to model without preview shows placeholder")
        pg.keyboard.press("Escape")
        if os.path.exists(AXE):
            pg.add_script_tag(path=AXE)
            res = pg.evaluate("async () => (await axe.run(document, {runOnly:['wcag2a','wcag2aa']})).violations.map(v => v.id + ' (' + v.nodes.length + ')')")
            check(not res, "axe WCAG A/AA on grid: " + (", ".join(res) or "no violations"))
        pg.screenshot(path="/tmp/site-grid.png", full_page=False)
        m = b.new_page(viewport={"width": 390, "height": 844}); m.goto(base); m.wait_for_selector(".card")
        check(m.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), "no horizontal scroll on mobile")
        m.screenshot(path="/tmp/site-mobile.png")
        check(pg.locator("footer a[href='terms.html']").count() == 1, "footer links to terms")
        t = b.new_page(); t.goto(base + "terms.html")
        check("Preview" in t.locator("main").inner_text() and t.locator("h1").count() == 1, "terms page renders")
        s = b.new_page(); s.goto(base + "submit.html")
        check(s.locator("form input[required]").count() >= 2, "submit form has required fields")
        check(not errors, "no console/page errors " + "; ".join(errors[:3]))
        b.close()
print("\n%d failure(s)" % len(fails)); sys.exit(1 if fails else 0)
