from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

NAVY=(25,54,86); BLUE=(54,116,171); LIGHT=(239,244,249); GRID=(215,224,234); TEXT=(40,55,72); MUTED=(105,119,135); RED=(183,83,61); GREEN=(55,132,104)
try:
    FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    FONTS=ImageFont.truetype(FONT,15); FONTB=ImageFont.truetype(BOLD,15)
except Exception:
    FONTS=ImageFont.load_default(); FONTB=ImageFont.load_default()
def get_font(size=15,bold=False):
    try:
        import os
        candidates=(['C:/Windows/Fonts/arialbd.ttf','C:/Windows/Fonts/calibrib.ttf'] if bold else ['C:/Windows/Fonts/arial.ttf','C:/Windows/Fonts/calibri.ttf'])
        for p in candidates:
            if os.path.exists(p): return ImageFont.truetype(p,size)
    except Exception: pass
    return ImageFont.load_default()
def canvas(title,subtitle,width=1200,height=760):
    im=Image.new('RGB',(width,height),'white'); d=ImageDraw.Draw(im)
    d.text((width//2,34),title,font=get_font(28,True),fill=NAVY,anchor='mt')
    d.text((width//2,78),subtitle,font=get_font(14),fill=MUTED,anchor='mt')
    d.line((55,112,width-55,112),fill=GRID,width=2)
    return im,d
def save(im,path):
    Path(path).parent.mkdir(parents=True,exist_ok=True); im.save(path,'PNG',optimize=True)
def footer(draw,width,height,text='Reference visualization. See project README for interpretation.'):
    draw.line((55,height-48,width-55,height-48),fill=GRID,width=1)
    draw.text((width//2,height-30),text,font=get_font(11),fill=MUTED,anchor='mm')
