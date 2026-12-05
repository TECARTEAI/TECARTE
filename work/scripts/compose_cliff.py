"""All-black cliff house reel: Seedance 2.5 1080p clip with its long glass-pane hold
compressed to a split-second ramp, then the TECARTE ending card.

usage: python compose_cliff.py <clip_60fps.mp4> <music.mp3|none> <out.mp4> <segments_json>
  clip_60fps.mp4: the 1080p clip conformed to 60 fps (motion-interpolated) so the remap
                  can sample between the original 24 fps frames.
  segments_json:  [[src_start, src_end, speed], ...] — speed > 1 shortens that span.
"""
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as cp  # noqa: E402
import overlays as ov  # noqa: E402

W, H, FPS, SRC_FPS = 1080, 1920, 30, 60
CARD_LEN = 3.2


def time_map(segments, src_len):
    """Return a function out_t -> src_t for piecewise constant speeds, and the output length."""
    pts = [(0.0, 0.0)]
    t_out, t_src = 0.0, 0.0
    for a, b, speed in sorted(segments):
        if a > t_src:
            t_out += a - t_src
            t_src = a
            pts.append((t_out, t_src))
        t_out += (b - a) / speed
        t_src = b
        pts.append((t_out, t_src))
    t_out += src_len - t_src
    pts.append((t_out, src_len))
    xs, ys = zip(*pts)
    return (lambda t: float(np.interp(t, xs, ys))), t_out


def main(clip, music, out, seg_json, card_at=None):
    frames = cp.load_all(clip)
    src_len = len(frames) / SRC_FPS
    spec = json.loads(open(seg_json).read() if os.path.isfile(seg_json) else seg_json)
    if isinstance(spec, dict) and "points" in spec:  # precomputed (out_t, src_t) map
        xs, ys = zip(*spec["points"])
        fmap, footage_len = (lambda t: float(np.interp(t, xs, ys))), xs[-1]
    else:
        fmap, footage_len = time_map(spec, src_len)
    t_card = float(card_at) if card_at else footage_len
    t_end = t_card + CARD_LEN
    print(f"source {src_len:.2f}s -> footage {footage_len:.2f}s, card at {t_card:.2f}s, total {t_end:.2f}s")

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
                f"[1:a]atrim=0:{t_end},asetpts=N/SR/TB,afade=t=out:st={t_end - 0.7}:d=0.7,"
                "loudnorm=I=-14:TP=-1.5:LRA=11[a]", "-map", "0:v", "-map", "[a]",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += ["-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", "-t", f"{t_end}", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    used = []
    for f in range(round(t_end * FPS)):
        t = f / FPS
        ts = fmap(min(t, footage_len))
        k = min(int(round(ts * SRC_FPS)), len(frames) - 1)
        used.append(k)
        base = frames[k].astype(np.float32)
        cp.over(base, wm, 1 - cp.ramp(t, t_card - 0.35, t_card))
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
    steps = np.diff(used)
    print("source-frame step per output frame: min", steps.min(), "max", steps.max())


if __name__ == "__main__":
    main(*sys.argv[1:5], card_at=sys.argv[5] if len(sys.argv) > 5 else None)
