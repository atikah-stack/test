"""v3: per-frame local removal for objects standing against a plain wall.
mask: carried by optical flow from the reference mask, refined each frame by object colour (relative to surrounding wall)
structure: straight lines (skirting top, wall/floor line, wall corner) predicted by background flow and re-detected in
every frame from their visible parts on both sides of the object; hole filled per plane from that frame's own pixels."""
import sys, pickle; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from clean import *
from objects import OBJ
SC = 2; h2, w2 = H // SC, W // SC
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
GX, GY = np.meshgrid(np.arange(w2, dtype=np.float32), np.arange(h2, dtype=np.float32))
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
dil = lambda m, r: cv2.dilate(m.astype(np.uint8), K(r)) > 0
ero = lambda m, r: cv2.erode(m.astype(np.uint8), K(r)) > 0

def objmask(f, o, roi, keep, prev=None):
    hsv = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_RGB2HSV).astype(np.float32) / np.array([180, 255, 255], np.float32), (5, 5), 0)
    ring = dil(roi, 30) & ~roi & ~keep
    ms, mv = (np.median(hsv[..., 1][ring]), np.median(hsv[..., 2][ring])) if ring.sum() > 50 else (0.1, 0.85)
    col = ((hsv[..., 1] > ms + o.get("dsat", 0.2)) | (hsv[..., 2] < mv - o.get("dval", 0.25))) & roi
    sh = (hsv[..., 2] < mv - o.get("dshadow", 0.07)) & dil(col, o.get("shadow_r", 30)) & roi
    m = col | sh
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, K(o.get("close", 9))) > 0
    m = fill_holes(m) & roi
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] < 120: m[lab == k] = False
    return dil(m, o.get("dil2", 7)) & ~keep

def detect_line(gray, a, b, hole, polarity, band=14, side=150, step=3):
    """re-detect a near-straight edge predicted by segment a-b, sampling only visible pixels (outside hole)"""
    g = cv2.GaussianBlur(gray.astype(np.float32), (5, 5), 1.2)
    d = b - a; L = np.linalg.norm(d) + 1e-6; u = d / L; nrm = np.array([-u[1], u[0]])
    grad = None
    gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3); gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)
    pts = []
    for t in np.arange(-side, L + side, step):
        c = a + u * t; best, bv = None, 0
        for s in range(-band, band + 1):
            p = c + nrm * s; x, y = int(round(p[0])), int(round(p[1]))
            if not (2 <= x < W - 2 and 2 <= y < H - 2) or hole[y, x]: continue
            v = (gx[y, x] * nrm[0] + gy[y, x] * nrm[1]) * polarity
            if v > bv: bv, best = v, p
        if best is not None and bv > 6: pts.append(best)
    if len(pts) < 10: return None
    pts = np.array(pts); bestinl = None
    for _ in range(80):
        i, j = np.random.choice(len(pts), 2, replace=False); dd = pts[j] - pts[i]
        if np.linalg.norm(dd) < 30: continue
        nn = np.array([-dd[1], dd[0]]) / np.linalg.norm(dd); inl = np.abs((pts - pts[i]) @ nn) < 1.6
        if bestinl is None or inl.sum() > bestinl.sum(): bestinl = inl
    if bestinl is None or bestinl.sum() < 8: return None
    P = pts[bestinl]; c = P.mean(0); _, _, vt = np.linalg.svd(P - c); dirv = vt[0]
    ta, tb = (a - c) @ dirv, (b - c) @ dirv
    return c + dirv * ta, c + dirv * tb

def ext(a, b, k=6.0):
    d = b - a; return a - d * k, b + d * k

def build_regions(o, L):
    """regions from the frame's lines; L: dict name -> (a, b)"""
    regs = []
    BIG = 4000
    st_a, st_b = ext(*L["skirt_top"]); fl_a, fl_b = ext(*L["floor"])
    if "corner" in L:
        ca, cb = ext(*L["corner"], 10)
        def cut(poly_left):
            return poly_left
        # left of the corner line = wall A, right = wall B (B regions use their own skirt lines if given)
        side = lambda pts: pts
    regs.append([[tuple(st_a), tuple(st_b), (st_b[0], -BIG), (st_a[0], -BIG)]])                 # wall
    regs.append([[tuple(st_a), tuple(st_b), tuple(fl_b), tuple(fl_a)]])                         # skirting band
    regs.append([[tuple(fl_a), tuple(fl_b), (fl_b[0], BIG), (fl_a[0], BIG)]])                   # floor
    return regs

def run(name):
    o = OBJ[name]; src = Master()
    i0, i1, iref = idx_of(o["t0"]), idx_of(o["t1"]), idx_of(o["tref"])
    f_ref = src.get(iref)
    hull = polymask(o["hull"]); keep_ref = polymask(o["keep"]) if o.get("keep") else np.zeros((H, W), bool)
    M_ref = objmask(f_ref, o, hull, keep_ref) | (hull if o.get("hull_all") else False)
    fr = {i: cv2.resize(src.get(i), (w2, h2), interpolation=cv2.INTER_AREA) for i in range(i0, i1 + 1)}
    st = {iref: dict(M=M_ref, lines={k: (np.array(v[0], float), np.array(v[1], float)) for k, v in o["lines"].items()}, keep=keep_ref)}
    for direction in (1, -1):
        M = M_ref.copy(); lines = dict(st[iref]["lines"]); keep = keep_ref.copy()
        rng = range(iref + 1, i1 + 1) if direction == 1 else range(iref - 1, i0 - 1, -1)
        for i in rng:
            j = i - direction
            F = dis.calc(cv2.cvtColor(fr[i], cv2.COLOR_RGB2GRAY), cv2.cvtColor(fr[j], cv2.COLOR_RGB2GRAY), None)
            Mh = cv2.resize(M.astype(np.uint8), (w2, h2), interpolation=cv2.INTER_NEAREST) > 0
            Mp = cv2.remap(Mh.astype(np.float32), GX + F[..., 0], GY + F[..., 1], cv2.INTER_LINEAR) > 0.5
            Fbg = membrane(F, ~dil(Mp, 6))
            kh = cv2.resize(keep.astype(np.uint8), (w2, h2), interpolation=cv2.INTER_NEAREST).astype(np.float32)
            keep = cv2.resize((cv2.remap(kh, GX + Fbg[..., 0], GY + Fbg[..., 1], cv2.INTER_LINEAR) > 0.5).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
            Mp_f = cv2.resize(Mp.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
            f = src.get(i); g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
            roi = dil(Mp_f, o.get("roi_grow", 18))
            M = objmask(f, o, roi, keep) | ero(Mp_f, 3)
            M &= ~keep
            # move line endpoints with background flow, then re-detect
            def mv(p):
                q = p / SC; x, y = int(np.clip(q[0], 0, w2 - 1)), int(np.clip(q[1], 0, h2 - 1))
                return p - Fbg[y, x] * SC
            new = {}
            for k, (a, b) in lines.items():
                a2, b2 = mv(a), mv(b)
                pol = o["line_pol"][k]
                r = detect_line(g, a2, b2, dil(M, 4), pol, band=o.get("band", 8))
                if r is not None:          # accept only small corrections of the flow prediction
                    da, db = np.linalg.norm(r[0] - a2), np.linalg.norm(r[1] - b2)
                    ang = abs(np.degrees(np.arctan2(*(r[1] - r[0])[::-1]) - np.arctan2(*(b2 - a2)[::-1])))
                    if max(da, db) > 6 or ang > 1.5: r = None
                new[k] = r if r is not None else (a2, b2)
            if "skirt_top" in new and "floor" in new:     # keep the skirting band height consistent with the reference
                (sa, sb), (fa, fb) = new["skirt_top"], new["floor"]
                g0 = st[iref]["lines"]["floor"][0][1] - st[iref]["lines"]["skirt_top"][0][1]
                Lr = np.linalg.norm(st[iref]["lines"]["floor"][1] - st[iref]["lines"]["floor"][0])
                scale = np.linalg.norm(fb - fa) / max(Lr, 1)
                gap = np.clip(((fa[1] - sa[1]) + (fb[1] - sb[1])) / 2, 0.6 * g0 * scale, 1.6 * g0 * scale)
                new["skirt_top"] = (fa - np.array([0, gap]), fb - np.array([0, gap]))
            lines = new
            st[i] = dict(M=M, lines=lines, keep=keep)
            if (i - iref) % 30 == 0: print(" ", i, int(M.sum()), {k: np.round(v[0]).tolist() for k, v in lines.items()}, flush=True)
    pickle.dump(st, open(f"{OUT}/{name}_v3.pkl", "wb"))
    patches(name, st)

def patches(name, st=None):
    o = OBJ[name]; st = st or pickle.load(open(f"{OUT}/{name}_v3.pkl", "rb")); src = Master(); out = {}
    tex = o.get("tex3")
    for i in sorted(st):
        M = st[i]["M"]
        if M.sum() < 80: continue
        f = src.get(i)
        ys, xs = np.nonzero(dil(M, 90)); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        sub = f[y0:y1, x0:x1].astype(np.float32); ms = M[y0:y1, x0:x1]
        regs = build_regions(o, st[i]["lines"])
        shp = lambda polys: [[(x - x0, y - y0) for x, y in p] for p in polys]
        fill = plane_fill(sub, ms, [shp(p) for p in regs])
        if tex:   # floor texture from the same frame, copied from beside the hole along the floor line direction
            fl = polymask(shp(regs[2]), ms.shape) & ms
            a, b = st[i]["lines"]["floor"]; u = (b - a) / (np.linalg.norm(b - a) + 1e-6)
            for sgn in (-1, 1):
                off = u * sgn * (xs.max() - xs.min() + 40)
                Mt = np.float32([[1, 0, off[0]], [0, 1, off[1]]])
                full = f.astype(np.float32); hp = full - cv2.GaussianBlur(full, (0, 0), 8.0)
                hps = cv2.warpAffine(hp, np.float32([[1, 0, -off[0]], [0, 1, -off[1]]]), (W, H), borderMode=cv2.BORDER_REFLECT)[y0:y1, x0:x1]
                srcmask = cv2.warpAffine(M.astype(np.uint8), np.float32([[1, 0, -off[0]], [0, 1, -off[1]]]), (W, H))[y0:y1, x0:x1] == 0
                okp = fl & srcmask
                if okp.sum() > 0.6 * fl.sum():
                    fill[okp] += np.clip(hps[okp], -15, 10) * tex; break
        a = cv2.GaussianBlur(dil(ms, 2).astype(np.float32), (0, 0), 2.5); a = np.maximum(a, ero(ms, 2).astype(np.float32))
        out[i] = (y0, x0, np.clip(fill, 0, 255).astype(np.uint8), (a * 255).astype(np.uint8))
    pickle.dump(out, open(f"{OUT}/{name}_patches.pkl", "wb"), protocol=4); print("patches", name, len(out))

if __name__ == "__main__":
    if "--patch-only" in sys.argv: patches(sys.argv[1])
    else: run(sys.argv[1])
