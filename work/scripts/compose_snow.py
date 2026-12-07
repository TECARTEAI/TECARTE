"""TECARTE 'snow night black house' reel from 5 stills, 1080x1920 @ 30 fps (0 credits).

usage: python compose_snow.py <src_dir> <music.mp3|none> <out.mp4> [--no-text]
Timeline: living -> dining -> bedroom -> bath -> exterior, slow push/pull on each still,
0.6 s cross-dissolves, falling snow over the exterior only, then the TECARTE ending card
(the only logo in the reel). One sentence per screen, Cormorant Garamond Light, upper area.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as cp  # noqa: E402  (ramp, over, rgba, ending-card timings)
import overlays as ov  # noqa: E402  (fonts, ivory, text position)

W, H, FPS = 1080, 1920, 30
XF = 0.6                      # cross-dissolve
CARD_LEN = 3.2
UPS = 2                       # work from a 2x Lanczos upscale for clean sub-pixel motion

# file, visible length (s, incl. the dissolve into the next), zoom a->b, centre a->b (source px)
SHOTS = [
    ("01_living.png",   3.4, (1.00, 1.07), ((376, 672), (400, 700))),
    ("02_dining.png",   3.2, (1.00, 1.06), ((376, 690), (376, 720))),
    ("03_bedroom.png",  3.2, (1.10, 1.03), ((430, 730), (390, 700))),
    ("04_bath.png",     3.2, (1.00, 1.07), ((376, 690), (330, 760))),
    ("05_exterior.png", 3.8, (1.10, 1.00), ((520, 700), (376, 672))),
]
# (shot index, text, in, out) — times relative to the reel; first line is on from frame 0 (cover)
TEXTS = [
    (0, "Snow outside.", 0.0, 2.55),
    (1, "Warmth within.", 3.10, 5.35),
    (3, "Quiet is a material.", 8.50, 10.55),
]
TEXT_FADE = 0.4
# the brass pendants hang through the usual y=318 text band in every interior;
# y=800 sits on the dark window/forest between pendants and furniture (still upper half, clear of the bottom 20 %)
TEXT_Y = 800


def starts():
    t, out = 0.0, []
    for _, dur, _, _ in SHOTS:
        out.append(t)
        t += dur - XF
    return out, t + XF   # last shot has no outgoing dissolve


def text_layer(line, size=60):
    font = ImageFont.truetype(ov.FONTS["en"], size)
    alpha = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(alpha)
    asc, desc = font.getmetrics()
    w = d.textlength(line, font=font)
    d.text(((W - w) / 2, TEXT_Y - (asc + desc) // 2), line, font=font, fill=255)
    sh = np.maximum(np.asarray(alpha.filter(ImageFilter.GaussianBlur(9)), float) * 0.55,
                    np.asarray(alpha.filter(ImageFilter.GaussianBlur(28)), float) * 0.35)
    out = np.zeros((H, W, 4), np.float32)
    a = np.asarray(alpha, np.float32) / 255
    sa = sh / 255
    tot = a + sa * (1 - a)
    rgb = np.array(ov.IVORY, np.float32) * a[..., None] / np.maximum(tot, 1e-6)[..., None]
    out[..., :3] = rgb
    out[..., 3] = tot * 255
    return out


class Still:
    def __init__(self, path):
        im = Image.open(path).convert("RGB")
        self.sw, self.sh = im.size
        big = im.resize((self.sw * UPS, self.sh * UPS), Image.LANCZOS)
        self.big = big.filter(ImageFilter.UnsharpMask(radius=1.6, percent=45, threshold=2))
        self.vw = float(self.sw)                 # fit width; frame is slightly wider than source
        self.vh = self.vw * H / W
        if self.vh > self.sh:
            self.vh, self.vw = float(self.sh), self.sh * W / H

    def frame(self, s, c):
        w, h = self.vw / s, self.vh / s
        cx = min(max(c[0], w / 2), self.sw - w / 2)
        cy = min(max(c[1], h / 2), self.sh - h / 2)
        box = tuple(v * UPS for v in (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
        return np.asarray(self.big.resize((W, H), Image.BICUBIC, box=box), np.float32)


class Snow:
    """Soft falling flakes in three depth layers, deterministic."""
    def __init__(self, n=320, seed=7):
        r = np.random.default_rng(seed)
        self.depth = r.choice([0, 1, 2], n, p=[0.55, 0.32, 0.13])
        self.x = r.uniform(0, W, n)
        self.y0 = r.uniform(-200, H, n)
        self.speed = np.array([55, 95, 160])[self.depth] * r.uniform(0.8, 1.2, n)
        self.amp = r.uniform(6, 22, n)
        self.ph = r.uniform(0, 2 * np.pi, n)
        self.size = np.array([1.6, 2.8, 4.6])[self.depth] * r.uniform(0.8, 1.25, n)
        self.alpha = np.array([0.45, 0.65, 0.55])[self.depth]
        self.sprites = {}

    def sprite(self, rad):
        k = round(rad * 2) / 2
        if k not in self.sprites:
            R = int(np.ceil(k * 3))
            yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
            self.sprites[k] = np.exp(-(xx ** 2 + yy ** 2) / (2 * (k * 0.75) ** 2)).astype(np.float32)
        return self.sprites[k]

    def layer(self, t):
        a = np.zeros((H, W), np.float32)
        ys = (self.y0 + self.speed * t) % (H + 220) - 110
        xs = self.x + self.amp * np.sin(0.6 * t + self.ph)
        for i in range(len(xs)):
            sp = self.sprite(self.size[i]) * self.alpha[i]
            R = sp.shape[0] // 2
            x, y = int(xs[i]), int(ys[i])
            x0, y0, x1, y1 = max(x - R, 0), max(y - R, 0), min(x + R + 1, W), min(y + R + 1, H)
            if x1 <= x0 or y1 <= y0:
                continue
            a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], sp[y0 - (y - R):y1 - (y - R), x0 - (x - R):x1 - (x - R)])
        return a


def lerp(a, b, k):
    return a + (b - a) * k


def main(src, music, out, no_text=False):
    stills = [Still(os.path.join(src, f)) for f, *_ in SHOTS]
    st, footage_len = starts()
    t_card, t_end = footage_len, footage_len + CARD_LEN
    print(f"shot starts {[round(s, 2) for s in st]}, card at {t_card:.2f}s, total {t_end:.2f}s")
    texts = [] if no_text else [(text_layer(s), a, b) for _, s, a, b in TEXTS]
    snow = Snow()
    a = os.path.join(ov.ROOT, "assets")
    import json
    pos = json.load(open(os.path.join(a, "logo_layout.json")))
    sym, word = cp.rgba(os.path.join(a, "symbol.png")), cp.rgba(os.path.join(a, "wordmark.png"))
    div, tag = cp.rgba(os.path.join(a, "divider.png")), cp.rgba(os.path.join(a, "tagline.png"))
    rise = round(H / 2 - (pos["symbol"][1] + sym.shape[0] / 2))

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if music != "none":
        cmd += ["-i", music, "-filter_complex",
                f"[1:a]atrim=0:{t_end},asetpts=N/SR/TB,afade=t=out:st={t_end - 0.9}:d=0.9,"
                "loudnorm=I=-14:TP=-1.5:LRA=11[a]", "-map", "0:v", "-map", "[a]",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += ["-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", "-t", f"{t_end}", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last = len(SHOTS) - 1
    for f in range(round(t_end * FPS)):
        t = f / FPS
        base = None
        for i, (_, dur, z, c) in enumerate(SHOTS):
            t0 = st[i]
            if not (t0 <= t < t0 + dur or (i == last and t >= t0)):
                continue
            k = min((t - t0) / dur, 1.0) if i < last else min((t - t0) / (footage_len - t0), 1.0)
            img = stills[i].frame(lerp(*z, k), (lerp(c[0][0], c[1][0], k), lerp(c[0][1], c[1][1], k)))
            if i == last:  # snow in front of the exterior only
                sa = snow.layer(t)[..., None]
                img = img * (1 - sa) + 248 * sa
            w_in = 1.0 if i == 0 else cp.ramp(t, t0, t0 + XF)
            base = img if base is None else base * (1 - w_in) + img * w_in
        for layer, ta, tb in texts:
            k_in = 1.0 if ta <= 0 else cp.ramp(t, ta, ta + TEXT_FADE)
            k = k_in * (1 - cp.ramp(t, tb - TEXT_FADE, tb))
            if k > 0:
                cp.over(base, layer, k)
        if t >= t_card:
            e = t - t_card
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
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*args[:3], no_text="--no-text" in sys.argv)
