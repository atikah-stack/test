"""Bounding boxes of every graphic on a magenta, footage-free frame: horizontal centre must be x=540."""
import sys, glob, re, numpy as np
from PIL import Image
D = sys.argv[1]; bad = 0
for f in sorted(glob.glob(D + '/frame-*.png'), key=lambda f: float(re.search(r'at-([0-9.]+)s', f).group(1))):
    t = float(re.search(r'at-([0-9.]+)s', f).group(1))
    a = np.asarray(Image.open(f).convert('RGB')).astype(int)
    if a.shape[1] != 1080: a = np.asarray(Image.open(f).convert('RGB').resize((1080, 1920))).astype(int)
    # "solid" = clearly not magenta (ignore soft shadows / gradients: need G channel well above magenta's 0)
    solid = (a[:, :, 1] > 90) | (np.abs(a[:, :, 0] - a[:, :, 2]) > 60)
    if len(sys.argv) > 2:   # box mode: anything clearly not magenta (dark pills included)
        solid = (np.abs(a - np.array([255, 0, 255])).max(2) > 110)
    rows = solid.sum(1) > 3
    bands, y = [], 0
    while y < 1920:
        if rows[y]:
            y0 = y
            while y < 1920 and rows[y]: y += 1
            if y - y0 > 12: bands.append((y0, y))
        y += 1
    out = []
    for y0, y1 in bands:
        cols = np.where(solid[y0:y1].sum(0) > 1)[0]
        x0, x1 = cols.min(), cols.max(); c = (x0 + x1) / 2
        ok = abs(c - 540) <= 3 and x1 <= 918
        bad += not ok
        out.append(f"y{y0}-{y1} x{x0}-{x1} c={c:.1f}{'' if ok else ' <<'}")
    print(f"t={t:7.2f} " + " | ".join(out))
print("NOT CENTRED/OUTSIDE SAFE:", bad)
