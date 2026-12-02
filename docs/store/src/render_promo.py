"""Render the store promo tiles from promo.html into docs/store/.

    python docs/store/src/render_promo.py    (needs Google Chrome and Pillow)

Chrome draws each tile at 2x; Pillow scales it down for smooth edges and
saves a 24-bit PNG with no alpha, as the Chrome Web Store requires.
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TILES = {
    "small": ((440, 280), "promo-small-440x280.png"),
    "marquee": ((1400, 560), "promo-marquee-1400x560.png"),
}

for tile, ((w, h), name) in TILES.items():
    with tempfile.TemporaryDirectory() as tmp:
        shot = Path(tmp) / "shot.png"
        subprocess.run([
            CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=2",
            f"--window-size={w},{h}", "--virtual-time-budget=4000",
            f"--screenshot={shot}", f"{(HERE / 'promo.html').as_uri()}?t={tile}",
        ], check=True, capture_output=True)
        img = Image.open(shot).convert("RGB").resize((w, h), Image.LANCZOS)
        img.save(OUT / name, optimize=True)
        print(OUT / name, img.size, img.mode)
