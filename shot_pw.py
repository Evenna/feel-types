#!/usr/bin/env python3
"""screenshot via playwright. usage: shot_pw.py <html> <out.png> <w> <h> <dsf> [full]"""
import sys
from playwright.sync_api import sync_playwright

f, out, w, h, dsf = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
full = len(sys.argv) > 6 and sys.argv[6] == "full"

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage",
                                "--font-render-hinting=none"])
    pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dsf)
    pg.goto("file://" + f, wait_until="load")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(350)
    if full:
        pg.screenshot(path=out, full_page=True)
    else:
        pg.screenshot(path=out)
    b.close()
print("ok", out)