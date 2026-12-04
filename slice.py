#!/usr/bin/env python3
"""Slice the 4x4 clay sheet into 16 transparent mark PNGs."""
import numpy as np
from PIL import Image

SRC = "g4.png"
N = 4
im = Image.open(SRC).convert("RGB")
W, H = im.size
cw, ch = W // N, H // N
arr = np.asarray(im).astype(np.float32)

# page colour = median of the four corner patches
patches = [arr[:20, :20], arr[:20, -20:], arr[-20:, :20], arr[-20:, -20:]]
bg = np.median(np.concatenate([p.reshape(-1, 3) for p in patches]), axis=0)
print("paper", bg)

out = []
for r in range(N):
    for c in range(N):
        cell = arr[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
        d = np.linalg.norm(cell - bg, axis=2)
        a = np.clip((d - 3.0) / 9.0, 0, 1)
        rgba = np.dstack([cell, a * 255]).astype(np.uint8)
        img = Image.fromarray(rgba, "RGBA")

        # trim to content
        m = (a > 0.08)
        ys, xs = np.where(m)
        box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        img = img.crop(box)

        # pad to square, then scale to 480 tall
        s = max(img.size)
        pad = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        pad.paste(img, ((s - img.width) // 2, (s - img.height) // 2))
        pad = pad.resize((480, 480), Image.LANCZOS)
        name = f"m{r}{c}.png"
        pad.save(name)
        out.append(name)

        # monochrome variant for the diagram band
        a2 = np.asarray(pad).astype(np.float32)
        lum = a2[..., :3].mean(axis=2, keepdims=True) / 255.0
        tone = np.array([176, 168, 150], dtype=np.float32) / 255.0
        rgb = 1.0 - (1.0 - tone) * (lum ** 0.85)
        mono = np.dstack([np.clip(rgb * 255, 0, 255), a2[..., 3:4]]).astype(np.uint8)
        Image.fromarray(mono, "RGBA").save(f"b{r}{c}.png")
print("wrote", len(out), "marks", out[:4])