"""Sketch -> space reel from stills only (format of reference #1), 1080x1920 @ 30 fps.

usage: python compose_sketch.py <src_dir> <music.mp3|none> <out.mp4>
No generated video: slow eased push-ins on the stills, sketch dissolving into the
photoreal frame (same composition), hard cut between the two spaces, ending card.
Cuts sit on onsets of the TECARTE music (7.69 s, 9.83 s, 16.68 s).
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as cp  # noqa: E402
import overlays as ov  # noqa: E402

W, H, FPS = 1080, 1920, 30
T_END_CARD, T_END = 16.68, 19.9
# shot table: (start, end, sketch, real, dissolve (start, end), zoom (from, to), focus y (from, to))
SHOTS = [
    (0.00, 7.69, "hall_sketch.png", "hall_real.png", (2.15, 2.85), (1.00, 1.10), (0.50, 0.44)),
    (7.69, T_END, "bath_sketch.png", "bath_real.png", (9.53, 10.13), (1.00, 1.12), (0.50, 0.53)),
]
TEXTS = [  # (text, start, end, colour)
    ("From a sketch…", 0.0, 2.35, (11, 11, 11)),
    ("…to a space.", 2.75, 6.6, (242, 238, 230)),
]
FONT = os.path.join(ov.ROOT, "fonts", "CormorantGaramond_300Light.ttf")


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def text_layer(text, colour):
    font = ImageFont.truetype(FONT, 64)
    alpha = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(alpha)
    w = d.textlength(text, font=font)
    asc, desc = font.getmetrics()
    d.text(((W - w) / 2, ov.TEXT_CENTER_Y - (asc + desc) / 2), text, font=font, fill=255)
    light_text = sum(colour) > 380
    sh_col = (0, 0, 0) if light_text else (255, 250, 240)
    # soft feathered band behind the line (dark for ivory text, paper-light for ink text)
    band = Image.new("L", (W, H), 0)
    cy = ov.TEXT_CENTER_Y
    ImageDraw.Draw(band).rounded_rectangle(((W - w) / 2 - 70, cy - 52, (W + w) / 2 + 70, cy + 52), 50, fill=255)
    band = band.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * (0.68 if light_text else 0.62)))
    sh = alpha.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * (0.55 if light_text else 0.6)))
    sh = Image.fromarray(np.maximum(np.asarray(band), np.asarray(sh)))
    out = Image.merge("RGBA", (*[Image.new("L", (W, H), c) for c in sh_col], sh))
    fg = Image.new("RGBA", (W, H), tuple(colour) + (0,))
    fg.putalpha(alpha)
    return np.asarray(Image.alpha_composite(out, fg))


def view(img, scale, fy):
    """Crop a 9:16 window from the 1520x2688 still, zoomed by `scale`, centred at fy."""
    sw, sh = img.size
    cw, ch = sw / scale, sh / scale
    x0 = (sw - cw) / 2
    y0 = min(max(fy * sh - ch / 2, 0), sh - ch)
    return np.asarray(img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))).astype(np.float32)


def main(src, music, out, notext=False):
    imgs = {n: Image.open(os.path.join(src, n)).convert("RGB")
            for s in SHOTS for n in (s[2], s[3])}
    texts = [] if notext else [(text_layer(t, c), a, b) for t, a, b, c in TEXTS]
    wm = cp.rgba(os.path.join(ov.ROOT, "layers", "watermark.png"))
    a = os.path.join(ov.ROOT, "assets")
    pos = json.load(open(os.path.join(a, "logo_layout.json")))
    sym, word = cp.rgba(os.path.join(a, "symbol.png")), cp.rgba(os.path.join(a, "wordmark.png"))
    div, tag = cp.rgba(os.path.join(a, "divider.png")), cp.rgba(os.path.join(a, "tagline.png"))
    rise = round(H / 2 - (pos["symbol"][1] + sym.shape[0] / 2))

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if music != "none":
        cmd += ["-i", music, "-filter_complex",
                f"[1:a]atrim=0:{T_END},asetpts=N/SR/TB,afade=t=out:st={T_END - 0.7}:d=0.7,"
                "loudnorm=I=-14:TP=-1.5:LRA=11[a]", "-map", "0:v", "-map", "[a]",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += ["-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", "-t", f"{T_END}", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    for f in range(round(T_END * FPS)):
        t = f / FPS
        shot = next(s for s in SHOTS if s[0] <= t < s[1]) if t < SHOTS[-1][1] else SHOTS[-1]
        t0, t1, sk, re, (d0, d1), (z0, z1), (y0, y1) = shot
        u = smooth((t - t0) / (min(t1, T_END_CARD + 1.0) - t0))
        scale, fy = z0 + (z1 - z0) * u, y0 + (y1 - y0) * u
        k = smooth((t - d0) / (d1 - d0))
        if k <= 0:
            base = view(imgs[sk], scale, fy)
        elif k >= 1:
            base = view(imgs[re], scale, fy)
        else:
            base = (1 - k) * view(imgs[sk], scale, fy) + k * view(imgs[re], scale, fy)
        for layer, a0, a1 in texts:
            vis = cp.ramp(t, a0 - 0.01, a0 + 0.35) * (1 - cp.ramp(t, a1 - 0.35, a1)) if a0 > 0 \
                else 1 - cp.ramp(t, a1 - 0.35, a1)
            cp.over(base, layer, vis)
        cp.over(base, wm, 1 - cp.ramp(t, T_END_CARD - 0.35, T_END_CARD))
        if t >= T_END_CARD:
            e = t - T_END_CARD
            base *= 1 - cp.ramp(e, *cp.E_BLACK)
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
    main(*sys.argv[1:4], notext="--no-text" in sys.argv)
