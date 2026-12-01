"""Use the cover skill compositor, then typeset this article's short headline."""
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEXT = [
    ("Hunger G", (47, 83), 55, "C:/Windows/Fonts/msyhbd.ttc", "#FFF8EE"),
    ("五题实测", (47, 155), 48, "C:/Windows/Fonts/msyhbd.ttc", "#F0C575"),
    ("几斤几两？", (50, 232), 24, "C:/Windows/Fonts/msyh.ttc", "#E8DED0"),
]

if __name__ == "__main__":
    subprocess.run([
        sys.executable,
        str(ROOT / ".agents/skills/gzh-webchat-cover/scripts/compose_cover.py"),
        "--background", str(HERE / "background.png"),
        "--output", str(HERE / "cover.png"),
        "--title", "", "--overlay", "0.15",
    ], check=True)
    cover = Image.open(HERE / "cover.png").convert("RGB")
    draw = ImageDraw.Draw(cover)
    for text, position, size, font, color in TEXT:
        draw.text(position, text, font=ImageFont.truetype(font, size), fill=color)
    cover.save(HERE / "cover.png")
    cover.resize((360, 153), Image.Resampling.LANCZOS).save(HERE / "thumbnail.png")
