"""Ceiling-fan wipe (format of reference #8): overhead room stills under a rotating fan;
the room changes only where a blade has passed, so every change is hidden under a blade.

usage: python fan_wipe.py <fan.png> <out.mp4> <seconds> <room_1.png> [<room_2.png> ...]
       (writes a silent clip; music/ending are added by the reel script)
"""
import math
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

W, H, FPS = 1080, 1920, 30
HUB = (540.0, -260.0)        # hub centre above the frame: only the lower part of the gold hub shows
TIP_REACH = 2320.0           # blade tip radius in output px (bottom corners are ~2236 px away)
OMEGA = 120.0 / 2.8          # deg/s: a new blade enters every 2.8 s
SUBSAMPLES, SHUTTER = 8, 0.5  # motion blur: 8 samples over half a frame
DEFOCUS = 2.2                # the fan is close to the camera
BLADE_TONE = 0.86            # blades sit in shade under an evening-lit room
SHADOW_OFFSET, SHADOW_BLUR, SHADOW_OPACITY = (70, 55), 45, 0.20
RIM_SHIFT, RIM_STRENGTH, RIM_COLOUR = (9, 5), 0.55, (236, 196, 140)  # edge highlight (px left/down)
FRAME_ANG = (26.0, 154.0)    # angular span of the frame seen from the hub (deg, 0 = right, 90 = down)
FIRST_SWITCH = 0.9           # s: first blade that enters after this time performs the first change


def load_fan(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    a[..., 3] = np.clip(a[..., 3] / 254.0, 0, 1) * 255
    rgba = a
    # hub = centroid of gold, saturated pixels; blade directions from alpha mass per angle
    r, g, b, al = rgba[..., 0], rgba[..., 1], rgba[..., 2], rgba[..., 3]
    gold = (al > 200) & (r > 150) & (g > 120) & (b < 120) & (r - b > 60)
    ys, xs = np.nonzero(gold)
    cx, cy = xs.mean(), ys.mean()
    hub_r = math.sqrt(gold.sum() / math.pi)
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    ang = (np.degrees(np.arctan2(yy - cy, xx - cx)) + 360) % 360
    rad = np.hypot(xx - cx, yy - cy)
    wood = (al > 128) & ~gold
    hist, edges = np.histogram(ang[wood & (rad > hub_r * 2)], bins=360, range=(0, 360))
    hist = np.convolve(np.r_[hist[-15:], hist, hist[:15]], np.ones(31) / 31, "valid")
    peaks = []
    for i in np.argsort(hist)[::-1]:
        if all(min(abs(i - p), 360 - abs(i - p)) > 60 for p in peaks):
            peaks.append(int(i))
        if len(peaks) == 3:
            break
    tip = rad[wood].max()
    return rgba, (cx, cy), hub_r, sorted(peaks), tip, ang, rad


def blade_layers(rgba, centre, peaks, ang):
    """Split the fan into hub+blades (full) and per-blade alpha masks by angular sector."""
    layers = []
    for p in peaks:
        d = np.abs(((ang - p) + 180) % 360 - 180)
        layers.append((d < 60).astype(np.float32))
    return layers


def affine(theta_deg, scale, src_centre):
    t = math.radians(theta_deg)
    c, s = math.cos(t), math.sin(t)
    hx, hy = HUB
    cx, cy = src_centre
    return (c / scale, s / scale, cx - (c * hx + s * hy) / scale,
            -s / scale, c / scale, cy - (-s * hx + c * hy) / scale)


def render(fan_path, out, seconds, rooms):
    rgba, centre, hub_r, peaks, tip, ang, rad = load_fan(fan_path)
    scale = TIP_REACH / tip
    fan_img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
    sector = blade_layers(rgba, centre, peaks, ang)
    sector_imgs = [Image.fromarray((m * rgba[..., 3]).astype(np.uint8), "L") for m in sector]
    rooms = [np.asarray(fit(r)).astype(np.float32) for r in rooms]
    yy, xx = np.mgrid[0:H, 0:W]
    phi = np.degrees(np.arctan2(yy - HUB[1], xx - HUB[0]))  # 0 right, 90 down, 180 left
    print(f"fan: centre {centre[0]:.0f},{centre[1]:.0f} hub_r {hub_r:.0f} tip {tip:.0f} "
          f"blade dirs {peaks} scale {scale:.2f}")

    # blade b's direction on screen at time t (deg): peak_b + OMEGA * t (+ offset)
    # offset puts one blade just outside the right edge of the frame at FIRST_SWITCH
    off = (FRAME_ANG[0] - 30.0) - (peaks[0] + OMEGA * FIRST_SWITCH)

    def blade_dir(b, t):
        return peaks[b] + OMEGA * t + off

    # passes: each time a blade's direction crosses FRAME_ANG[0] - 30 deg after FIRST_SWITCH
    passes = []  # (blade index, cycle number) in order of entry
    for k in range(int(seconds * OMEGA / 120) + 3):
        for b in range(3):
            # time when blade b's (unwrapped) direction equals entry angle + 360*cyc
            for cyc in range(-1, 6):
                t_enter = ((FRAME_ANG[0] - 30.0) + 360 * cyc - peaks[b] - off) / OMEGA
                if FIRST_SWITCH - 1e-6 <= t_enter <= seconds:
                    passes.append((t_enter, b, cyc))
    passes = sorted(set(passes))[:len(rooms) - 1]
    print("layout changes start at", [round(p[0], 2) for p in passes])

    layout = np.zeros((H, W), np.int16)  # index into rooms per pixel
    enc = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-",
        "-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-colorspace", "bt709",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out,
    ], stdin=subprocess.PIPE)
    for f in range(round(seconds * FPS)):
        t = f / FPS
        acc = np.zeros((H, W, 4), np.float32)
        for s_i in range(SUBSAMPLES):
            ts = t + (s_i / SUBSAMPLES - 0.5) * SHUTTER / FPS
            theta = OMEGA * ts + off
            data = affine(theta, scale, centre)
            layer = np.asarray(fan_img.transform((W, H), Image.AFFINE, data, Image.BILINEAR)).astype(np.float32)
            layer[..., :3] *= layer[..., 3:4] / 255.0  # premultiply
            acc += layer
            # sweep: the blade of each active pass switches the pixels it covers
            for idx, (t_enter, b, cyc) in enumerate(passes):
                if ts >= t_enter:
                    m = np.asarray(sector_imgs[b].transform((W, H), Image.AFFINE, data, Image.BILINEAR))
                    layout = np.where((m > 200) & (layout < idx + 1), idx + 1, layout)
        acc /= SUBSAMPLES
        alpha = acc[..., 3:4] / 255.0
        col = np.where(alpha > 1e-4, acc[..., :3] / np.maximum(alpha, 1e-4), 0) * BLADE_TONE
        a_img = Image.fromarray(np.clip(alpha[..., 0] * 255, 0, 255).astype(np.uint8))
        a_img = a_img.filter(ImageFilter.GaussianBlur(DEFOCUS))
        alpha = np.asarray(a_img, np.float32)[..., None] / 255.0
        col = np.stack([np.asarray(Image.fromarray(np.clip(col[..., c], 0, 255).astype(np.uint8))
                                   .filter(ImageFilter.GaussianBlur(DEFOCUS)), np.float32) for c in range(3)], -1)
        # warm rim light on the blade edges facing the window side (light comes from the right)
        a2 = np.asarray(a_img, np.float32) / 255.0
        shifted = np.zeros_like(a2)
        shifted[RIM_SHIFT[1]:, :W - RIM_SHIFT[0]] = a2[:H - RIM_SHIFT[1], RIM_SHIFT[0]:]
        rim = np.clip(a2 - shifted, 0, 1)
        rim = np.asarray(Image.fromarray((rim * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)),
                         np.float32)[..., None] / 255.0
        col = col + rim * RIM_STRENGTH * (np.array(RIM_COLOUR, np.float32) - col)
        base = np.choose(layout[..., None], rooms) if len(rooms) > 1 else rooms[0].copy()
        # soft shadow of the fan on the room
        sh = a_img.transform((W, H), Image.AFFINE, (1, 0, -SHADOW_OFFSET[0], 0, 1, -SHADOW_OFFSET[1]))
        sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(SHADOW_BLUR)), np.float32)[..., None] / 255.0
        base = base * (1 - SHADOW_OPACITY * sh)
        out_f = base * (1 - alpha) + col * alpha
        enc.stdin.write(np.clip(out_f + 0.5, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    enc.wait()


def fit(path):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:])
