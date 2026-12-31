#!/usr/bin/env python3
"""Hook geometry on all 120 frames: overlay mask = |final - base| (letters + shadow), roof peak = topmost dark pixel in base."""
import sys, json, subprocess
sys.path.insert(0, '/tmp/claude-0/s/224897827119/scratchpad/pylib')
import numpy as np
F = sys.argv[1]
def frames(p, n=121):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080)
fin = frames(F).astype(np.int16); base = frames('work/base.mp4').astype(np.int16)
out = []
for k in range(121):
    d = np.abs(fin[k] - base[k]) > 40
    d[:300] = False; d[800:] = False
    rows = d.sum(1) >= 6; cols = d.sum(0) >= 4
    d &= rows[:, None] & cols[None, :]
    ys, xs = np.nonzero(d)
    roof = base[k][560:1000] < 70
    rr = np.nonzero(roof.any(1))[0]
    roof_y = 560 + int(rr[0]) if len(rr) else None
    if len(ys) < 500: out.append((k, None, None, None, None, roof_y)); continue
    out.append((k, int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), roof_y))
vis = [o for o in out[:120] if o[1] is not None]
x0 = min(o[1] for o in vis); x1 = max(o[2] for o in vis); y0 = min(o[3] for o in vis); y1 = max(o[4] for o in vis)
gap = min(o[5] - o[4] for o in vis if o[5])
res = {'frames_visible': len(vis), 'frame120_visible': out[120][1] is not None, 'bbox': [x0, x1, y0, y1],
       'center': [(x0 + x1) / 2, (y0 + y1) / 2], 'min_gap_to_roof': gap, 'roof_y_range': [min(o[5] for o in vis), max(o[5] for o in vis)],
       'static': bool(np.all(np.abs(np.array([o[1:5] for o in vis]) - np.median(np.array([o[1:5] for o in vis]), 0)) <= 3)),
       'bbox_jitter_px': int(np.abs(np.array([o[1:5] for o in vis]) - np.median(np.array([o[1:5] for o in vis]), 0)).max())}
json.dump(res, open('work/hook_check.json', 'w'), indent=1); print(json.dumps(res))
