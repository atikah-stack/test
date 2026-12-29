"""Builds ov3.html: icons (Lucide), font path, and the door track re-timed from Revision 02 to the Revision 03 layer 02 timing."""
import sys, re, json, numpy as np
sys.path.insert(0, "."); S = "/tmp/claude-0/s/472480194831/scratchpad"
from tl import LAYERS, srcmap
old = dict(t0=4.00, t1=7.00, s0=2.50, s1=9.00, curve=[2.5, 2.25, 1.6]); new = [l for l in LAYERS if l["id"] == "02"][0]
so, _ = srcmap(dict(old)); sn, _ = srcmap(dict(new))
to = old["t0"] + (np.arange(len(so)) + 0.5) / 30; tn = new["t0"] + (np.arange(len(sn)) + 0.5) / 30
tr = json.load(open(f"{S}/engR2/track_loc.json"))
src = np.interp(tr["t"], to, so); t_new = np.interp(src, sn, tn)
trk = dict(t=[round(float(v), 4) for v in t_new], x=tr["x"], y=tr["y"])
s = open("ov3_tpl.html").read().replace("__E__", f"{S}/engS").replace("__TRK__", json.dumps(trk))
for name in set(re.findall(r"__([a-z-]+)__", s)):
    svg = open(f"{S}/lucide/package/icons/{name}.svg").read(); inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    s = s.replace(f"__{name}__", inner)
open("ov3.html", "w").write(s); print("track", trk["t"][0], "->", trk["t"][-1], len(trk["t"]))
