"""The ThreatMeter minimap icon: four threat bars, longest first, the top one lit (who holds aggro).

Run from the addon folder: python -B .dev/make_icon.py media/ThreatMeter-Icon.tga [preview folder]
(Pillow). It writes a 64x64 32-bit TGA, as the 1.12 client reads; with a
preview folder, two enlarged PNGs to look at. The look is ActionBars': a dark
round backdrop and the addons' orange."""
import sys
from PIL import Image, ImageDraw, ImageFilter

S = 256  # drawn at 4x, saved at 64x64
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.ellipse((6, 6, S - 6, S - 6), fill=(12, 10, 8, 235))

ORANGE, ORANGE_HI = (255, 158, 56), (255, 214, 150)
DIM, DIM_HI = (120, 92, 66), (170, 140, 110)
LENGTHS, HEIGHT, GAP = (144, 116, 88, 60), 30, 12
x0 = (S - LENGTHS[0]) // 2
y0 = (S - (len(LENGTHS) * HEIGHT + (len(LENGTHS) - 1) * GAP)) // 2
for i, length in enumerate(LENGTHS):
    base, hi = (ORANGE, ORANGE_HI) if i == 0 else (DIM, DIM_HI)
    y = y0 + i * (HEIGHT + GAP)
    d.rectangle((x0 - 3, y - 3, x0 + length + 3, y + HEIGHT + 3), fill=(0, 0, 0, 255))  # bar frame
    d.rectangle((x0, y, x0 + length, y + HEIGHT), fill=base)
    d.rectangle((x0 + 4, y + 4, x0 + length - 4, y + 10), fill=hi)  # top shine
    d.rectangle((x0, y + HEIGHT - 8, x0 + length, y + HEIGHT), fill=tuple(int(c * 0.7) for c in base))

# A soft glow behind the lit bar, kept inside the round backdrop.
glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ImageDraw.Draw(glow).rectangle((x0 - 14, y0 - 14, x0 + LENGTHS[0] + 14, y0 + HEIGHT + 14), fill=(255, 158, 56, 110))
out = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10)), img)
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).ellipse((6, 6, S - 6, S - 6), fill=255)
out.putalpha(Image.composite(out.getchannel("A"), Image.new("L", (S, S), 0), mask))

small = out.resize((64, 64), Image.LANCZOS)
small.save(sys.argv[1])
if len(sys.argv) < 3:
    sys.exit()
from pathlib import Path
out_dir = Path(sys.argv[2])
small.resize((256, 256), Image.NEAREST).save(out_dir / "preview_big.png")
# What the minimap shows: 20x20 on a grey map.
bg = Image.new("RGBA", (40, 40), (90, 110, 80, 255))
bg.alpha_composite(small.resize((20, 20), Image.LANCZOS), (10, 10))
bg.resize((160, 160), Image.NEAREST).save(out_dir / "preview_minimap.png")
