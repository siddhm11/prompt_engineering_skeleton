"""Render the YouTube channel banner and the video thumbnail.

    python docs/store/src/render_youtube_banner.py
Writes docs/store/youtube-banner-2560x1440.png (from youtube-banner.html) and
docs/store/youtube-thumbnail-1280x720.png (from youtube-thumbnail.html).
Needs Playwright.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

SRC = Path(__file__).resolve().parent
JOBS = [
    ("youtube-banner.html", SRC.parent / "youtube-banner-2560x1440.png", 2560, 1440),
    ("youtube-thumbnail.html", SRC.parent / "youtube-thumbnail-1280x720.png", 1280, 720),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for html, out, w, h in JOBS:
        page = browser.new_page(viewport={"width": w, "height": h})
        page.goto((SRC / html).as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out))
        page.close()
        print(out)
    browser.close()
