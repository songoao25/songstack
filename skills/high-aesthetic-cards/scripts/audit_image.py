#!/usr/bin/env python3
"""高审美图文自审量测：尺寸/墨迹边距/缩略图/主色计数。用法 audit_image.py img.png"""
import sys, json
from PIL import Image
import numpy as np

p = sys.argv[1]
im = Image.open(p).convert("RGB")
a = np.asarray(im).astype(int)
bg = a[0, 0]
mask = np.abs(a - bg).sum(axis=2) > 60
ys, xs = np.where(mask)
thumb = p.rsplit(".", 1)[0] + "-thumb270.png"
im.resize((270, round(270 * im.height / im.width)), Image.LANCZOS).save(thumb)
colors, counts = np.unique(a.reshape(-1, 3), axis=0, return_counts=True)
top = sorted(zip(counts.tolist(), [tuple(c) for c in colors]), reverse=True)[:6]
print(json.dumps({
    "size": im.size, "bg": tuple(bg.tolist()),
    "ink_bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
    "margins_lr": [int(xs.min()), int(im.width - 1 - xs.max())],
    "ink_ratio": round(float(mask.mean()), 4),
    "top_colors": [([int(v) for v in c], int(n)) for n, c in top],
    "thumb270": thumb,
}, ensure_ascii=False, indent=1))
