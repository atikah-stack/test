"""Carry the clean plate to every native frame of the object's window and write per-frame patches (ROI + alpha)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from clean import *
from objects import OBJ
SC = 2                                   # flow / mask work at half resolution
h2, w2 = H // SC, W // SC
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
GX, GY = np.meshgrid(np.arange(w2, dtype=np.float32), np.arange(h2, dtype=np.float32))
def remap(img, F, interp=cv2.INTER_LINEAR, border=cv2.BORDER_REPLICATE):
    return cv2.remap(img, GX + F[..., 0], GY + F[..., 1], interp, borderMode=border)
def gray(f): return cv2.cvtColor(cv2.resize(f, (w2, h2), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
def objcolor(fh, o):
    hsv = cv2.cvtColor(fh, cv2.COLOR_RGB2HSV).astype(np.float32) / np.array([180, 255, 255], np.float32)
    m = (hsv[..., 1] > o["sat"]) | (hsv[..., 2] < o["dark_v"])
    if o.get("hue"):                       # restrict to the object's hue band (e.g. exclude green grass)
        h = hsv[..., 0] * 360; a, b = o["hue"]
        m &= ((h >= a) & (h <= b)) if a <= b else ((h >= a) | (h <= b))
    return m
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
dil = lambda m, r: cv2.dilate(m.astype(np.uint8), K(r)) > 0
ero = lambda m, r: cv2.erode(m.astype(np.uint8), K(r)) > 0

def run(name, debug_every=0):
    o = OBJ[name]; d = np.load(f"{OUT}/{name}_plate.npz"); plate = d["plate"]; Mref = d["mask"]; iref = int(d["iref"])
    keep = polymask(o["keep"]) if o.get("keep") else np.zeros((H, W), bool)
    i0, i1 = idx_of(o["t0"]), idx_of(o["t1"])
    src = Master(); fr = {}
    for i in range(i0, i1 + 1): fr[i] = cv2.resize(src.get(i), (w2, h2), interpolation=cv2.INTER_AREA)
    print(name, "frames", i0, i1, len(fr), flush=True)
    plate_h = cv2.resize(plate, (w2, h2), interpolation=cv2.INTER_AREA).astype(np.float32)
    Mref_h = cv2.resize(Mref.astype(np.uint8), (w2, h2), interpolation=cv2.INTER_NEAREST) > 0
    keep_h = cv2.resize(keep.astype(np.uint8), (w2, h2), interpolation=cv2.INTER_NEAREST).astype(np.float32)
    Mref_f = Mref_h.astype(np.float32)
    C0 = np.dstack([GX, GY]).astype(np.float32)            # maps frame pixel (half res) -> reference pixel (half res)
    state = {iref: (C0.copy(), Mref_h.copy())}
    for direction in (1, -1):
        C, M = C0.copy(), Mref_h.copy()
        rng = range(iref + 1, i1 + 1) if direction == 1 else range(iref - 1, i0 - 1, -1)
        for n, i in enumerate(rng):
            j = i - direction
            g_i, g_j = cv2.cvtColor(fr[i], cv2.COLOR_RGB2GRAY), cv2.cvtColor(fr[j], cv2.COLOR_RGB2GRAY)
            F = dis.calc(g_i, g_j, None)                            # g_i(x) ~ g_j(x + F)
            Mp = remap(M.astype(np.float32), F) > 0.5
            Fbg = membrane(F, ~dil(Mp, 6))
            C = cv2.remap(C, GX + Fbg[..., 0], GY + Fbg[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            pw = cv2.remap(plate_h, C[..., 0], C[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if n % 3 == 0:                                          # re-anchor the plate to the real frame around the hole
                R = dis.calc(g_i, cv2.cvtColor(np.clip(pw, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), None)
                okR = ~dil(Mp, 10)
                Rf = membrane(R, okR)
                C = cv2.remap(C, GX + Rf[..., 0], GY + Rf[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                pw = cv2.remap(plate_h, C[..., 0], C[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            fi = fr[i].astype(np.float32)
            ring = dil(Mp, 30) & ~dil(Mp, 5)
            corr = membrane(fi - pw, ring)
            diff = np.abs(cv2.GaussianBlur(fi, (5, 5), 0) - cv2.GaussianBlur(pw + corr, (5, 5), 0)).max(2)
            Mr = cv2.remap(Mref_f, C[..., 0], C[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) > 0.5
            kp = cv2.remap(keep_h, C[..., 0], C[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) > 0.5
            cand = (diff > 16) & dil(Mp, 10) & dil(objcolor(fr[i], o), 5) & dil(Mr, o.get("mr_grow", 32))
            cand = cv2.morphologyEx(cand.astype(np.uint8), cv2.MORPH_CLOSE, K(4)) > 0
            M = (fill_holes(cand | ero(Mp, 2)) & dil(Mr, o.get("mr_grow", 32))) & ~kp
            state[i] = (C.copy(), M.copy())
            if n % 40 == 0: print(" ", direction, i, int(M.sum()), flush=True)
    np.savez_compressed(f"{OUT}/{name}_track.npz", idx=np.array(sorted(state)), C=np.stack([state[k][0] for k in sorted(state)]).astype(np.float16),
                        M=np.stack([state[k][1] for k in sorted(state)]))
    print("track saved", len(state))

def patches(name):
    """full-res composite for each native frame -> ROI patch + alpha"""
    o = OBJ[name]; d = np.load(f"{OUT}/{name}_plate.npz"); plate = d["plate"].astype(np.float32)
    t = np.load(f"{OUT}/{name}_track.npz"); idxs = t["idx"]; Cs = t["C"]; Ms = t["M"]
    src = Master(); out = {}
    for k, i in enumerate(idxs):
        f = src.get(int(i)).astype(np.float32)
        M = cv2.resize(Ms[k].astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
        if not M.any(): continue
        M = dil(M, 5)
        ys, xs = np.nonzero(dil(M, 40)); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        C = cv2.resize(Cs[k].astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR) * SC + (SC - 1) / 2.0
        mx, my = C[y0:y1, x0:x1, 0], C[y0:y1, x0:x1, 1]
        pw = cv2.remap(plate, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        fs, ms = f[y0:y1, x0:x1], M[y0:y1, x0:x1]
        ring = dil(ms, 36) & ~dil(ms, 4)
        small = lambda a: cv2.resize(a, ((x1 - x0) // 4 + 1, (y1 - y0) // 4 + 1), interpolation=cv2.INTER_AREA)
        corr = membrane(small(fs - pw), small(ring.astype(np.float32)) > 0.99)
        corr = cv2.resize(corr, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
        comp = np.clip(pw + corr, 0, 255)
        a = cv2.GaussianBlur(dil(ms, 3).astype(np.float32), (0, 0), 3.0)
        a = np.maximum(a, ms.astype(np.float32))
        out[int(i)] = (y0, x0, comp.astype(np.uint8), (a * 255).astype(np.uint8))
    import pickle; pickle.dump(out, open(f"{OUT}/{name}_patches.pkl", "wb"), protocol=4)
    print("patches", name, len(out))

if __name__ == "__main__":
    name = sys.argv[1]
    if "--patch-only" not in sys.argv: run(name)
    patches(name)
