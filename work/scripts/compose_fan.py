"""Finish the ceiling-fan reel: watermark, ending card over the still-turning fan, music.

usage: python compose_fan.py <fan_clip.mp4> <music.mp3> <out.mp4>
"""
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as cp  # noqa: E402
import overlays as ov  # noqa: E402

W, H, FPS = 1080, 1920, 30
T_END_CARD, T_END = 12.0, 15.0
MUSIC_OFFSET = 0.5          # skip the generated track's leading silence
WM_OUT = (T_END_CARD - 0.35, T_END_CARD)


def main(clip, music, out):
    frames = cp.load_all(clip)
    wm = cp.rgba(os.path.join(ov.ROOT, "layers", "watermark.png"))
    a = os.path.join(ov.ROOT, "assets")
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
    for f in range(round(T_END * FPS)):
        t = f / FPS
        base = frames[min(f, len(frames) - 1)].astype(np.float32)
        cp.over(base, wm, 1.0 - cp.ramp(t, *WM_OUT))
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
    main(*sys.argv[1:4])
