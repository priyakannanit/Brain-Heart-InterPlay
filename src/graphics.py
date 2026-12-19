from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

NAVY = (26, 55, 89)
BLUE = (52, 115, 180)
LIGHT = (235, 242, 249)
GRID = (215, 224, 234)
TEXT = (48, 62, 78)
MUTED = (105, 119, 135)
WHITE = (255, 255, 255)
ORANGE = (181, 91, 55)
GREEN = (53, 130, 105)

def font(size=16, bold=False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in candidates:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()

def canvas(title, width=1200, height=760):
    im = Image.new("RGB", (width, height), WHITE)
    d = ImageDraw.Draw(im)
    d.text((width//2, 48), title, fill=NAVY, font=font(30, True), anchor="mm")
    d.line((60, 92, width-60, 92), fill=GRID, width=2)
    return im, d

def save(im, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    im.save(path, format="PNG", optimize=True)

def axes(draw, box, ymax=100, suffix="%"):
    x0,y0,x1,y1 = box
    for v in range(0, ymax+1, 20):
        y = y1 - (v/ymax)*(y1-y0)
        draw.line((x0,y,x1,y), fill=GRID, width=1)
        draw.text((x0-14,y), f"{v}{suffix}", fill=MUTED, font=font(12), anchor="rm")
    draw.line((x0,y0,x0,y1), fill=MUTED, width=2)
    draw.line((x0,y1,x1,y1), fill=MUTED, width=2)
