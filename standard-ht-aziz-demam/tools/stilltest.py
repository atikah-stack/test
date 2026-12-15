import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
import numpy as np, cv2, json
from core import *
from events import all_events
segs, track, dur, ev = all_events()
def still(t, types, name):
    sub = []
    for e in ev:
        if e["type"] in types and e["t0"] <= t <= e["t1"]:
            e2 = dict(e); e2["t0"] -= t; e2["t1"] -= t; sub.append(e2)
    od, idx = render_overlay(sub, 1 / 30, "_still_" + name)
    for (t0, t1, s) in track:
        if t < t1 - 1e-9: break
    tau = t - t0; R, sp = seg_pos(s, tau); c = Clip(s["src"])
    f = grade(c.get(int(round(R * c.c["fps"]))).astype(np.float32), SRC[s["src"]]["gain"])
    f = zoom_frame(f, *kf(s.get("zoom", []), tau, (1.0, .5, .5)))
    f = composite(f, od, idx, 0)
    cv2.imwrite(f"{S}/az2/still_{name}.png", np.clip(f + .5, 0, 255).astype(np.uint8)[..., ::-1])
    a = cv2.imread(f"{od}/{idx['0'][0]}", cv2.IMREAD_UNCHANGED); return a, idx['0']
for arg in sys.argv[1:]:
    name, t, types = arg.split(":"); a, meta = still(float(t), types.split(","), name)
    if name.startswith("hook") or name.startswith("end"):
        # ink rows: text pixels = near-white or yellow & opaque
        al = a[..., 3]; rgb = a[..., :3].astype(int)
        ink = (al > 200) & (rgb.max(axis=2) > 200)
        rows = np.where(ink.any(axis=1))[0] + meta[2]
        runs = np.split(rows, np.where(np.diff(rows) > 1)[0] + 1)
        print(name, "ink row runs:", [(int(r[0]), int(r[-1])) for r in runs if len(r) > 3])
        cols = np.where(ink.any(axis=0))[0] + meta[1]; print(name, "ink x", int(cols[0]), int(cols[-1]))
