"""Fasa 2B test render: the Fasa 2 engine (same ramp, grade, labels) with object-removal patches applied to native frames."""
import sys, pickle; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
import render as R
import core
from plan import o_of_m
OUT = "/tmp/claude-0/s/472480194831/scratchpad/yati2b/patch"
class PatchedMaster(core.Master):
    def __init__(s, names):
        super().__init__(); s.P = [pickle.load(open(f"{OUT}/{n}_patches.pkl", "rb")) for n in names]; s.pc = {}
    def get(s, i):
        f = super().get(i)
        hit = [P[i] for P in s.P if i in P]
        if not hit: return f
        if i in s.pc: return s.pc[i]
        g = f.astype(core.np.float32).copy()
        for (y0, x0, comp, a) in hit:
            h, w = a.shape; al = a[..., None].astype(core.np.float32) / 255
            g[y0:y0 + h, x0:x0 + w] = g[y0:y0 + h, x0:x0 + w] * (1 - al) + comp * al
        g = core.np.clip(g + 0.5, 0, 255).astype(core.np.uint8)
        s.pc = {k: v for k, v in s.pc.items() if abs(k - i) < 30}; s.pc[i] = g
        return g
if __name__ == "__main__":
    ma, mb, name, outdir = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
    names = sys.argv[5].split(",") if len(sys.argv) > 5 and sys.argv[5] else []
    a, b = o_of_m(ma), o_of_m(mb)
    if names: R.Master = lambda: PatchedMaster(names)
    R.render(a, b, name, outdir, overlays=True)
