"""Overlay assets for the TECARTE Noir Arch reel (1080x1920).

Renders transparent PNG layers: on-screen sentences, the gold symbol watermark.
All colours come from the brand sheet; text is drawn, never generated.
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
IVORY = (242, 238, 230)
GOLD = (200, 169, 106)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {
    "en": os.path.join(ROOT, "fonts", "CormorantGaramond_300Light.ttf"),
    "ko": os.path.join(ROOT, "fonts", "NotoSerifKR_300Light.ttf"),
}
# one sentence per screen; line breaks chosen for balance
TEXTS = {
    "en": {
        "hook": ["From bare concrete", "to a private gallery."],
        "noir": ["Noir Arch —", "black marble, walnut, brushed gold."],
    },
    "ko": {
        "hook": ["콘크리트 골조에서,", "프라이빗 갤러리까지."],
        "noir": ["누아르 아치 —", "블랙 마블, 월넛, 브러시드 골드."],
    },
}
SIZES = {"en": 58, "ko": 48}
LINE_GAP = {"en": 1.22, "ko": 1.55}
TEXT_CENTER_Y = 318  # upper area: below platform top bar (~0-230 px), above the gold cove line (~y 440)
# watermark: symbol ~7% of frame width, sitting just above the bottom 20 %
WM_WIDTH = round(W * 0.07)
WM_GAP_ABOVE_SAFE = 24
SAFE_BOTTOM_Y = round(H * 0.80)


def text_layer(lang, key, shadow=True):
    font = ImageFont.truetype(FONTS[lang], SIZES[lang])
    lines = TEXTS[lang][key]
    asc, desc = font.getmetrics()
    lh = round(SIZES[lang] * LINE_GAP[lang])
    block_h = lh * (len(lines) - 1) + asc + desc
    top = TEXT_CENTER_Y - block_h // 2
    alpha = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(alpha)
    for i, line in enumerate(lines):
        w = d.textlength(line, font=font)
        d.text(((W - w) / 2, top + i * lh), line, font=font, fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if shadow:
        sh = alpha.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.55))
        glow = alpha.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.35))
        sha = np.maximum(np.array(sh), np.array(glow))
        out = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), sha]), "RGBA")
    fg = Image.new("RGBA", (W, H), IVORY + (0,))
    fg.putalpha(alpha)
    return Image.alpha_composite(out, fg)


def scaled_symbol(width):
    sym = Image.open(os.path.join(ROOT, "assets", "symbol.png")).convert("RGBA")
    a = np.array(sym)[..., 3]
    ys, xs = np.where(a > 0)
    sym = sym.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    h = round(sym.height * width / sym.width)
    # colour is flat gold, so resampling alpha alone is exact
    al = sym.getchannel("A").resize((width, h), Image.LANCZOS)
    out = Image.new("RGBA", (width, h), GOLD + (0,))
    out.putalpha(al)
    return out


def watermark_layer(opacity=0.9):
    sym = scaled_symbol(WM_WIDTH)
    a = np.array(sym)
    a[..., 3] = (a[..., 3].astype(np.float32) * opacity).astype(np.uint8)
    sym = Image.fromarray(a, "RGBA")
    x = (W - sym.width) // 2
    y = SAFE_BOTTOM_Y - WM_GAP_ABOVE_SAFE - sym.height
    # faint soft shadow so the gold still reads on light concrete
    sh = Image.new("L", (W, H), 0)
    sh.paste(sym.getchannel("A"), (x, y))
    sh = sh.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.45))
    out = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.array(sh)]), "RGBA")
    out.alpha_composite(sym, (x, y))
    return out, (x, y, sym.width, sym.height)


if __name__ == "__main__":
    dst = sys.argv[1]
    os.makedirs(dst, exist_ok=True)
    for lang in TEXTS:
        for key in TEXTS[lang]:
            text_layer(lang, key).save(os.path.join(dst, f"text_{lang}_{key}.png"))
    wm, box = watermark_layer()
    wm.save(os.path.join(dst, "watermark.png"))
    json.dump({"watermark_box": box}, open(os.path.join(dst, "overlay_meta.json"), "w"))
    print("watermark box", box)
