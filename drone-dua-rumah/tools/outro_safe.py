"""Outro A, full screen, with the CTA block raised into the safe zone (no scaling of any element).

The map band between the Gong Badak pin and the heading (y 1035-1155 in the 1080x1920 image) is removed by moving
everything below it up by SHIFT px; the join is feathered. The SHIFT rows left at the bottom are filled with a mirror
of the rows just above (continuous sea texture). Every element keeps its original size and proportion.
usage: python3 tools/outro_safe.py assets/outro/outro-khas-1080.jpg assets/outro/outro-khas-1080-safe.jpg
"""
import sys
import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
H = a.shape[0]
CUT, SHIFT, FEATHER = 1035, 120, 48
res = a.copy()
low = a[CUT + SHIFT:]                                   # heading + CTA + bottom, moved up
res[CUT:H - SHIFT] = low
# feathered join: blend the original map rows into the moved block across FEATHER rows
w = np.linspace(0, 1, FEATHER)[:, None, None]
w = w * w * (3 - 2 * w)                                  # smoothstep
res[CUT:CUT + FEATHER] = a[CUT:CUT + FEATHER] * (1 - w) + low[:FEATHER] * w
# bottom fill: mirror of the rows above the new bottom edge
res[H - SHIFT:] = res[H - SHIFT - 1:H - 2 * SHIFT - 1:-1]
Image.fromarray(res.clip(0, 255).astype(np.uint8)).save(out, quality=97, subsampling=0)
print("saved", out, "CTA bottom now", 1645 - SHIFT)
