"""Compose the TECARTE Noir Arch reel, 1080x1920 @ 30 fps.

usage: python compose.py <build_30fps.mp4> <flyin_30fps.mp4> <music> <lang en|ko> <out.mp4>
       python compose.py --clean <build_30fps.mp4> <out_hold.mp4>   (hold clip only)

Inputs must already be conformed to 1080x1920 @ 30 fps (see conform.sh).
The fly-in input holds only NEW footage (the repeated reference frames removed).
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import overlays as ov  # noqa: E402

W, H, FPS = 1080, 1920, 30
ROOT = ov.ROOT

# ---- timeline (seconds), cut points matched to music onsets ----------------
T_HOOK_OUT = (1.70, 2.10)     # no onset within +-0.3 s of 2.0 -> nominal
T1 = 295 / FPS                # 9.833: build -> hold (onset 9.83 s)
T2 = 360 / FPS                # 12.000: hold -> fly-in (onset 11.98 s)
T3 = 540 / FPS                # 18.000: ending card starts (onset 17.97 s)
T_END = 21.0
NOIR_IN = (T1 + 0.12, T1 + 0.52)
NOIR_OUT = (T2 - 0.45, T2 - 0.05)
WM_OUT = (T3 - 0.35, T3)
# slow push-in that starts on the held frame and carries on smoothly into the
# fly-in, so scale never jumps back at the 12 s cut
ZOOM_START, ZOOM_END, ZOOM_MAX = T1, 13.0, 0.035
# the fly-in's camera is still creeping forward on its last frames (~0.23 %/frame);
# past the last moving frame, continue with a digital push that eases to a stop
TAIL_RATE, TAIL_N = 0.0023, 24
# the 1080p fly-in starts a touch softer in texture than the 1080p build (it was
# conditioned on the 480p draft tail); geometry matches, so a short dissolve
# from the held frame hides the texture change without reading as a transition
XFADE_N = 9
# ending card, relative to T3
E_SYM_IN = (0.00, 0.50)
E_BLACK = (0.45, 0.95)
E_RISE = (0.80, 1.30)
E_WORD = (1.00, 1.35)
E_DIV = (1.25, 1.50)
E_TAG = (1.40, 1.75)


def ramp(t, a, b):
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    x = (t - a) / (b - a)
    return x * x * (3 - 2 * x)  # smoothstep


def zoom_at(t):
    return 1.0 + ZOOM_MAX * ramp(t, ZOOM_START, ZOOM_END)


def read_frames(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-sws_flags", "accurate_rnd+full_chroma_int+bitexact", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    p.wait()


def load_all(path):
    return list(read_frames(path))


def zoomed(frame, s):
    if s <= 1.0001:
        return frame
    im = Image.fromarray(frame)
    cw, ch = W / s, H / s
    x0, y0 = (W - cw) / 2, (H - ch) / 2
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)))


def over(base, layer_rgba, alpha_mul=1.0, offset=(0, 0)):
    """Alpha-composite an RGBA numpy layer onto float RGB base in place."""
    if layer_rgba is None or alpha_mul <= 0:
        return
    lh, lw = layer_rgba.shape[:2]
    x, y = offset
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + lw, W), min(y + lh, H)
    if x1 <= x0 or y1 <= y0:
        return
    sub = layer_rgba[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = sub[..., 3:4] / 255.0 * alpha_mul
    region = base[y0:y1, x0:x1]
    region *= 1 - a
    region += sub[..., :3] * a


def rgba(path):
    return np.asarray(Image.open(path).convert("RGBA"))


# 2026-12-05 (user): no running watermark; the logo appears only on the ending card.
# Set TECARTE_WATERMARK=1 to bring the corner symbol back.
SHOW_WATERMARK = os.environ.get("TECARTE_WATERMARK", "0") == "1"


def load_watermark():
    if not SHOW_WATERMARK:
        return None
    return rgba(os.path.join(ROOT, "layers", "watermark.png"))


def compose(build_path, flyin_path, music, lang, out):
    build = load_all(build_path)
    flyin = load_all(flyin_path)
    hold_src = build[-1]
    diffs = [np.abs(flyin[i].astype(np.int16) - flyin[i - 1]).mean() for i in range(1, len(flyin))]
    k_last = max(i for i, dv in enumerate(diffs, start=1) if dv > 0.3)
    layers = os.path.join(ROOT, "layers")
    # lang "none": no on-screen sentences (2026-12-07 request); ending logo card unchanged
    hook = None if lang == "none" else rgba(os.path.join(layers, f"text_{lang}_hook.png"))
    noir = None if lang == "none" else rgba(os.path.join(layers, f"text_{lang}_noir.png"))
    wm = load_watermark()
    a = os.path.join(ROOT, "assets")
    pos = json.load(open(os.path.join(a, "logo_layout.json")))
    sym, word = rgba(os.path.join(a, "symbol.png")), rgba(os.path.join(a, "wordmark.png"))
    div, tag = rgba(os.path.join(a, "divider.png")), rgba(os.path.join(a, "tagline.png"))
    sym_center_y = pos["symbol"][1] + sym.shape[0] / 2
    rise = round(H / 2 - sym_center_y)  # start at frame centre, end at lockup position

    n_total = round(T_END * FPS)
    enc = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", music,
        "-filter_complex",
        f"[1:a]atrim=0:{T_END},asetpts=N/SR/TB,afade=t=out:st={T_END - 0.5}:d=0.5,"
        "loudnorm=I=-14:TP=-1.5:LRA=11[a]",
        "-map", "0:v", "-map", "[a]",
        # RGB -> YUV with the BT.709 matrix the stream is tagged with
        "-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{T_END}", out,
    ], stdin=subprocess.PIPE)

    log = []
    for f in range(n_total):
        t = f / FPS
        if t < T1:
            src, s = build[min(f, len(build) - 1)], 1.0
        elif t < T2:
            src, s = hold_src, zoom_at(t)
        else:
            k = f - round(T2 * FPS)
            src, s = flyin[min(k, k_last)], zoom_at(t)
            m = min(k - k_last, TAIL_N)
            if m > 0:  # eased digital continuation of the camera push
                s *= 1 + TAIL_RATE * (m - m * (m + 1) / (2 * TAIL_N))
        base = zoomed(src, s).astype(np.float32)
        if t >= T2:
            k = f - round(T2 * FPS)
            if k < XFADE_N:
                w = ramp((k + 1) / (XFADE_N + 1), 0.0, 1.0)
                base = (1 - w) * zoomed(hold_src, s).astype(np.float32) + w * base

        # sentences
        over(base, hook, 1.0 - ramp(t, *T_HOOK_OUT))
        over(base, noir, ramp(t, *NOIR_IN) * (1.0 - ramp(t, *NOIR_OUT)))
        # watermark 0-18 s
        over(base, wm, 1.0 - ramp(t, *WM_OUT))

        # ending card
        if t >= T3:
            e = t - T3
            k_black = ramp(e, *E_BLACK)
            if k_black > 0:
                base *= 1 - k_black  # towards #000000
            dy = round(rise * (1 - ramp(e, *E_RISE)))
            over(base, sym, ramp(e, *E_SYM_IN), (pos["symbol"][0], pos["symbol"][1] + dy))
            over(base, word, ramp(e, *E_WORD), tuple(pos["wordmark"]))
            kd = ramp(e, *E_DIV)
            if kd > 0:  # short gold rule drawn from the centre outwards
                w_full = div.shape[1]
                w_now = max(2, round(w_full * (0.25 + 0.75 * kd)))
                xo = (w_full - w_now) // 2
                over(base, div[:, xo:xo + w_now], kd, (pos["divider"][0] + xo, pos["divider"][1]))
            over(base, tag, ramp(e, *E_TAG), tuple(pos["tagline"]))
        enc.stdin.write(np.clip(base + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 30 == 0:
            log.append(f"{t:5.2f}s zoom={s:.4f}")
    enc.stdin.close()
    enc.wait()
    print("\n".join(log[::3]))
    print("rise px", rise, "frames", n_total, "build", len(build), "flyin", len(flyin), "k_last", k_last)


def hold_clip(build_path, out):
    """Clean 'completed room' hold: last build frame with the same slow push-in."""
    last = load_all(build_path)[-1]
    n = round((T2 - T1) * FPS)
    enc = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow",
        "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(zoomed(last, zoom_at(T1 + i / FPS)).tobytes())
    enc.stdin.close()
    enc.wait()


if __name__ == "__main__":
    if sys.argv[1] == "--clean":
        hold_clip(sys.argv[2], sys.argv[3])
    else:
        compose(*sys.argv[1:6])
