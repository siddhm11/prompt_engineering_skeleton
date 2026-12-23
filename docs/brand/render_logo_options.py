"""Render docs/brand/logo-options.html to docs/brand/logo-options.png. Needs Playwright."""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1760, "height": 900}, device_scale_factor=1)
    page.goto((HERE / "logo-options.html").as_uri())
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(600)
    page.screenshot(path=str(HERE / "logo-options.png"), full_page=True)
    browser.close()
print(HERE / "logo-options.png")
