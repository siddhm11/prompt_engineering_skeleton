"""Render the five store screenshots from screens.html into docs/store/screenshots/.

    python docs/store/src/render_screens.py    (needs Google Chrome and Pillow)

Chrome draws each at 2x; Pillow scales to 1280x800 and saves a 24-bit PNG
with no alpha, as the Chrome Web Store requires.
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "screenshots"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAMES = ["context", "styles", "save-as-context", "library", "get-started"]

OUT.mkdir(exist_ok=True)
for i, name in enumerate(NAMES, 1):
    with tempfile.TemporaryDirectory() as tmp:
        shot = Path(tmp) / "shot.png"
        subprocess.run([
            CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=2",
            "--window-size=1280,800", "--virtual-time-budget=4000",
            f"--screenshot={shot}", f"{(HERE / 'screens.html').as_uri()}?s={i}",
        ], check=True, capture_output=True)
        img = Image.open(shot).convert("RGB").resize((1280, 800), Image.LANCZOS)
        path = OUT / f"{i:02d}-{name}-1280x800.png"
        img.save(path, optimize=True)
        print(path, img.size, img.mode)
