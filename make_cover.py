#!/usr/bin/env python3
"""Cover factory for Q187-ScaleForge — family style, 2736x912, Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 2736, 912
BG = (10, 14, 26); PANEL = (18, 26, 46); ACCENT = (64, 190, 255); TEXT = (235, 242, 250); DIM = (140, 160, 190)

def font(size, bold=True):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
                 else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()

def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 114):
        d.line([(x, 0), (x, H)], fill=(16, 22, 40))
    for y in range(0, H, 114):
        d.line([(0, y), (W, y)], fill=(16, 22, 40))
    d.rounded_rectangle([72, 72, W - 72, H - 72], radius=36, outline=ACCENT, width=6)
    d.rounded_rectangle([120, 120, W - 120, 330], radius=24, fill=PANEL)
    d.text((170, 165), "Q187-ScaleForge", font=font(150), fill=TEXT)
    d.text((170, 400), "Collision-checked waves + split plans", font=font(64, bold=False), fill=ACCENT)
    d.text((170, 520), "Q187 fleet ops - Darion Kellar", font=font(54, bold=False), fill=DIM)
    d.text((170, 640), "offline - deterministic - receipt-checked", font=font(48, bold=False), fill=DIM)
    out = Path(__file__).parent / "assets" / "cover.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"cover -> {{out}} {{img.size}}")

if __name__ == "__main__":
    main()
