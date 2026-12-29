import sys, json, numpy as np, subprocess; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, ".")
import av
from tl import LAYERS
p = sys.argv[1]; c = av.open(p); L = []; prev = None; dup = []; blk = []; fr0 = None; frl = None
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="rgb24")[::4, ::4].astype(np.float32)
    if i == 0: fr0 = a
    y = a @ [0.2126, 0.7152, 0.0722]; L.append(float(y.mean()))
    if y.mean() < 8: blk.append(i)
    if prev is not None and np.abs(a - prev).mean() < 0.15: dup.append(i)
    prev = a; frl = a
mse = ((fr0 - frl) ** 2).mean(); psnr = 10 * np.log10(255 ** 2 / max(mse, 1e-9))
L = np.array(L); seg = {}
for l in LAYERS:
    if "panel" in l: continue
    a, b = int(l["t0"] * 30), int(l["t1"] * 30); seg[l["id"] + " " + l["clip"]] = round(float(L[a:b].mean()), 1)
out = dict(frames=len(L), black_frames=blk, near_duplicate_frames=dup, loop_seam_psnr_db=round(float(psnr), 2), luma_mean=round(float(L.mean()), 1), luma_per_segment=seg)
json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
