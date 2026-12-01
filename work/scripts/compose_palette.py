"""TECARTE 'material palette -> room' reel, 1080x1920 @ 30 fps (format of reference #5).

usage: python compose_palette.py <palette_dir> <out.mp4> [--no-watermark-on-palettes]
Timeline: 4 x (palette 2 s -> room 2 s) hard cuts, then the 3 s ending card.
Palette cards: slow 1.00 -> 1.03 push-in, one wide-tracked serif label per band.
Rooms: static. Watermark on rooms only (it would sit on, or vanish into, the bottom band).
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as cp  # noqa: E402  (ramp, over, rgba, ending timings, logo layout)
import overlays as ov  # noqa: E402

W, H, FPS = 1080, 1920, 30
SEG = 2.0
T_END_CARD = 16.0
T_END = 19.0
MUSIC_OFFSET = 0.98   # first musical beat lands at t = 0
IVORY, INK = (242, 238, 230), (11, 11, 11)
FONT = os.path.join(ov.ROOT, "fonts", "CormorantGaramond_300Light.ttf")
LABEL_SIZE, TRACK = 44, 0.42
# band seams measured at 33.3 % / 66.5 % of the cards
SEAMS = (0.333, 0.665)
# label centres: band 1 and 2 centred, band 3 lifted to stay above the bottom 20 %
LABEL_Y = (int(H * SEAMS[0] / 2), int(H * (SEAMS[0] + SEAMS[1]) / 2), 1440)
SETS = [
    ("palette_1.png", "room_1.png", ("BLACK MARBLE", "WALNUT", "BRUSHED GOLD")),
    ("palette_2.png", "room_2.png", ("TRAVERTINE", "SMOKED OAK", "BRASS")),
    ("palette_3.png", "room_3.png", ("CHARCOAL", "NERO MARQUINA", "CHAMPAGNE GOLD")),
    ("palette_4.png", "room_4.png", ("IVORY BOUCLÉ", "BLACK OAK", "BRONZE")),
]


def fit(path):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def tracked(draw, text, font, y_center, fill):
    track = LABEL_SIZE * TRACK
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x = (W - total) / 2
    asc, desc = font.getmetrics()
    y = y_center - (asc + desc) / 2 + desc * 0.35
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=font, fill=fill)
        x += w + track


def label_card(card, labels):
    """Draw one label per band, colour chosen from the band's brightness."""
    font = ImageFont.truetype(FONT, LABEL_SIZE)
    arr = np.asarray(card.convert("L"), float)
    out = card.convert("RGBA")
    for y, text in zip(LABEL_Y, labels):
        band = arr[max(0, y - 120):y + 120]
        light = band.mean() > 130
        alpha = Image.new("L", (W, H), 0)
        tracked(ImageDraw.Draw(alpha), text, font, y, 255)
        if not light:  # soft shadow behind ivory text on dark material
            sh = alpha.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.5))
            out.alpha_composite(Image.merge("RGBA", (*[Image.new("L", (W, H), 0)] * 3, sh)))
        col = Image.new("RGBA", (W, H), (INK if light else IVORY) + (0,))
        col.putalpha(alpha.point(lambda v: int(v * (0.90 if light else 0.95))))
        out.alpha_composite(col)
    return out.convert("RGB")


def zoom(img, s):
    cw, ch = W / s, H / s
    x0, y0 = (W - cw) / 2, (H - ch) / 2
    return np.asarray(img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)))


def main(src, out, music):
    cards = [label_card(fit(os.path.join(src, p)), lab) for p, _, lab in SETS]
    rooms = [np.asarray(fit(os.path.join(src, r))) for _, r, _ in SETS]
    for i, c in enumerate(cards):
        c.save(os.path.join(src, f"_labeled_{i + 1}.jpg"), quality=92)
    wm = cp.rgba(os.path.join(ov.ROOT, "layers", "watermark.png"))
    a = os.path.join(ov.ROOT, "assets")
    import json
    pos = json.load(open(os.path.join(a, "logo_layout.json")))
    sym, word = cp.rgba(os.path.join(a, "symbol.png")), cp.rgba(os.path.join(a, "wordmark.png"))
    div, tag = cp.rgba(os.path.join(a, "divider.png")), cp.rgba(os.path.join(a, "tagline.png"))
    rise = round(H / 2 - (pos["symbol"][1] + sym.shape[0] / 2))

    enc = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", music,
        "-filter_complex",
        f"[1:a]atrim={MUSIC_OFFSET}:{MUSIC_OFFSET + T_END},asetpts=N/SR/TB,"
        f"afade=t=out:st={T_END - 0.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
        "-map", "0:v", "-map", "[a]",
        "-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{T_END}", out,
    ], stdin=subprocess.PIPE)

    last_room = rooms[-1]
    for f in range(round(T_END * FPS)):
        t = f / FPS
        if t < T_END_CARD:
            seg = int(t // SEG)
            u = (t - seg * SEG) / SEG
            k = seg // 2
            if seg % 2 == 0:
                base = zoom(cards[k], 1.0 + 0.03 * u).astype(np.float32)
            else:
                base = rooms[k].astype(np.float32)
                cp.over(base, wm, 1.0)
        else:
            base = last_room.astype(np.float32)
            e = t - T_END_CARD
            k_black = cp.ramp(e, *cp.E_BLACK)
            base *= 1 - k_black
            dy = round(rise * (1 - cp.ramp(e, *cp.E_RISE)))
            cp.over(base, sym, cp.ramp(e, *cp.E_SYM_IN), (pos["symbol"][0], pos["symbol"][1] + dy))
            cp.over(base, word, cp.ramp(e, *cp.E_WORD), tuple(pos["wordmark"]))
            kd = cp.ramp(e, *cp.E_DIV)
            if kd > 0:
                w_full = div.shape[1]
                w_now = max(2, round(w_full * (0.25 + 0.75 * kd)))
                xo = (w_full - w_now) // 2
                cp.over(base, div[:, xo:xo + w_now], kd, (pos["divider"][0] + xo, pos["divider"][1]))
            cp.over(base, tag, cp.ramp(e, *cp.E_TAG), tuple(pos["tagline"]))
        enc.stdin.write(np.clip(base + 0.5, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    enc.wait()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
