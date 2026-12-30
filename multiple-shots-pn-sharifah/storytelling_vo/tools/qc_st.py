"""QC for the storytelling preview: frames, black frames, true duplicates (same source frame twice in a layer), near-identical frames,
luma per segment, collage panel luma, loop seam PSNR. usage: qc3.py PREVIEW.mp4 OUT.json LOG1.json [LOG2 ...]"""
import sys, json, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engST")
import av
from tl_st import LAYERS
p = sys.argv[1]; c = av.open(p); Lm = []; prev = None; near = []; blk = []; f0 = fl = None; diffs = []
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="rgb24")[::4, ::4].astype(np.float32)
    if i == 0: f0 = a
    y = a @ [0.2126, 0.7152, 0.0722]; Lm.append(float(y.mean()))
    if y.mean() < 8: blk.append(i)
    if prev is not None:
        d = float(np.abs(a - prev).mean()); diffs.append(d)
        if d < 0.15: near.append(i)
    prev = a; fl = a
psnr = 10 * np.log10(255 ** 2 / max(((f0 - fl) ** 2).mean(), 1e-9))
# typical frame-to-frame PSNR inside the closing drone layer, for comparison with the seam
log = {}
for lp in sys.argv[3:]:
    for k, ent in json.load(open(lp)): log[k] = ent
dups = []
for k in sorted(log):
    if k - 1 in log:
        a = {i: s for i, s in log[k - 1]}; b = {i: s for i, s in log[k]}
        for lid in set(a) & set(b):
            if a[lid] == b[lid]: dups.append((k, lid, a[lid]))
seg = {}
for l in LAYERS:
    if "panel" in l: continue
    a, b = int(round(l["t0"] * 30)), int(round(l["t1"] * 30)); seg[f'{l["id"]} {l["clip"]}'] = round(float(np.mean(Lm[a:b])), 1)
cuts = sorted(set(int(round(l["t0"] * 30)) for l in LAYERS if l["t0"] > 0))
cutd = {k: round(diffs[k - 1], 1) for k in cuts if 0 < k <= len(diffs)}
out = dict(frames=len(Lm), duration_s=len(Lm) / 30, black_frames=blk, true_duplicate_frames=dups, near_identical_frames=near,
           loop_seam_psnr_db=round(float(psnr), 2), luma_mean=round(float(np.mean(Lm)), 1), luma_per_segment=seg, frame_diff_at_cuts=cutd,
           frame_diff_median=round(float(np.median(diffs)), 2), frames_checked_in_log=len(log))
json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
