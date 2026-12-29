"""Per-clip gain so the correctly converted (HLG->709) footage keeps the approved Revision 02 brightness.
reference = Revision 02 mezzanine (direct decode) graded with the Revision 02 gain / vibrance 0.12; new = mz3 graded with vibrance 0.06."""
import sys, json, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, sys.argv[1])
import av
from gr import grade
W = sys.argv[1]; S = "/tmp/claude-0/s/472480194831/scratchpad"
OLD = {"IMG_4164": 1.00, "IMG_4167": 1.50, "IMG_4195": 1.40, "IMG_4163": 1.18, "IMG_4165": 1.05, "IMG_4169": 1.30, "IMG_4173": 1.18}
def frames(p, k=6):
    c = av.open(p); fr = [f.to_ndarray(format="rgb24")[::4, ::4] for f in c.decode(video=0)]; idx = np.linspace(len(fr) * 0.1, len(fr) * 0.9, k).astype(int); return [fr[i] for i in idx]
def med(fs, g, v): return float(np.median(np.concatenate([(grade(f, g, 0.34, v) @ [0.2126, 0.7152, 0.0722]).ravel() for f in fs])))
out = {}; rep = {}
for c in sys.argv[2:]:
    oldp = f"{S}/engR2/mz/{c}.mp4" if c not in ("IMG_4169", "IMG_4173", "IMG_4190", "IMG_4193") else f"{W}/mz/{c}.mp4"
    tgt = med(frames(oldp), OLD.get(c, 1.0), 0.12); nf = frames(f"{W}/mz3/{c}.mp4")
    lo, hi = 0.8, 2.6
    for _ in range(18):
        g = (lo + hi) / 2; m = med(nf, g, 0.06); lo, hi = (g, hi) if m < tgt else (lo, g)
    out[c] = round(g, 3); rep[c] = dict(target=round(tgt * 255, 1), new_raw=round(med(nf, 1.0, 0.06) * 255, 1), gain=round(g, 3), old_gain=OLD.get(c, 1.0))
    print(c, rep[c], flush=True)
json.dump(out, open(f"{W}/gain3.json", "w"), indent=1); json.dump(rep, open(f"{W}/gain3_report.json", "w"), indent=1)
