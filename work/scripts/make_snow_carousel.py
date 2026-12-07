#!/usr/bin/env python3
"""Carousel slides from the snow-night stills: 3:4 (1080x1440) and 4:5 (1080x1350), + logo slide.
usage: make_snow_carousel.py <src_dir> <out_dir>"""
import os, sys
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = [("01_living.png", 720), ("02_dining.png", 700), ("03_bedroom.png", 720),
         ("04_bath.png", 720), ("05_exterior.png", 700)]   # (file, crop centre y in source px)
for name, (ow, oh) in {"3x4": (1080, 1440), "4x5": (1080, 1350)}.items():
    d = os.path.join(out, name); os.makedirs(d, exist_ok=True)
    for i, (f, cy) in enumerate(ORDER, 1):
        im = Image.open(os.path.join(src, f)).convert("RGB")
        ch = round(im.width * oh / ow)
        y0 = min(max(cy - ch // 2, 0), im.height - ch)
        sl = im.crop((0, y0, im.width, y0 + ch)).resize((ow, oh), Image.LANCZOS)
        sl = sl.filter(ImageFilter.UnsharpMask(radius=1.4, percent=40, threshold=2))
        sl.save(os.path.join(d, f"TECARTE_SnowNight_{name}_{i:02d}.jpg"), quality=95, subsampling=0)
    logo = Image.open(os.path.join(ROOT, "assets", "logo_source_89c11a66.png")).convert("RGB")
    y0 = 955 - oh // 2   # logo block spans y 661-1250 in the 1080x1920 source
    logo.crop((0, y0, 1080, y0 + oh)).save(os.path.join(d, f"TECARTE_SnowNight_{name}_06_logo.jpg"), quality=95, subsampling=0)
print("ok")
