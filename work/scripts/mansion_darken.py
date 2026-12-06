#!/usr/bin/env python3
"""Darken sunlit concrete in a still so the facade reads black (0 credits).
usage: mansion_darken.py in.png out.png k "x1,y1 x2,y2 ..."   (k = brightness factor inside mask)"""
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
src, out, k, pts = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
poly = [tuple(map(int, p.split(','))) for p in pts.split()]
im = Image.open(src).convert('RGB'); a = np.asarray(im, dtype=float) / 255
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(-1), a.min(-1); sat = (mx - mn) / (mx + 1e-6)
lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
# concrete-like pixels: low saturation, warm-neutral (not blue sky), not lamp highlights
c = np.clip((0.55 - sat) / 0.2, 0, 1) * np.clip((r - b + 0.02) / 0.06, 0, 1) * np.clip((0.85 - lum) / 0.15, 0, 1)
m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(6)), dtype=float) / 255
M = np.asarray(Image.fromarray((m * c * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), dtype=float)[..., None] / 255
o = a * (1 - M * (1 - k))
gray = (0.2126 * o[..., 0] + 0.7152 * o[..., 1] + 0.0722 * o[..., 2])[..., None]
o = o * (1 - 0.35 * M) + gray * 0.35 * M
Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out)
