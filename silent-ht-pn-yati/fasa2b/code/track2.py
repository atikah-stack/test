"""Per-frame structured fill (no reference plate warping for walls):
 - floor plane homography ref->frame from tracked floor veins (LK, RANSAC)
 - plane boundaries (floor lines, skirting, column edge) carried by that homography; the column edge's top point and the
   protected door are tracked by their own features
 - each frame's hole is filled from that same frame's visible wall/floor pixels (plane_fill), floor texture added from the
   reference plate warped by the floor homography. Only the object's mask is replaced."""
import sys, pickle; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from clean import *
from objects import OBJ
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
dil = lambda m, r: cv2.dilate(m.astype(np.uint8), K(r)) > 0
ero = lambda m, r: cv2.erode(m.astype(np.uint8), K(r)) > 0
LK = dict(winSize=(21, 21), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))

def hmap(Hm, pts):
    p = np.asarray(pts, np.float32).reshape(-1, 1, 2); return cv2.perspectiveTransform(p, Hm).reshape(-1, 2)

class Tracker:
    """tracks a planar region ref->frame with LK features and RANSAC; mode 'H' homography or 'S' similarity"""
    def __init__(s, gray_ref, region, mode="H", feat_img=None, nmin=50, maxc=400):
        s.mode, s.region, s.nmin, s.maxc = mode, region, nmin, maxc
        s.Hm = np.eye(3, dtype=np.float64); s.prev = gray_ref
        s.ref_pts = s._detect(gray_ref if feat_img is None else feat_img, region)
        s.cur = s.ref_pts.copy()
    def _detect(s, g, region):
        p = cv2.goodFeaturesToTrack(g, s.maxc, 0.005, 7, mask=region.astype(np.uint8) * 255, blockSize=7)
        return np.zeros((0, 2), np.float32) if p is None else p.reshape(-1, 2)
    def step(s, g, region_now=None, feat_img=None):
        if len(s.cur):
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(s.prev, g, s.cur.reshape(-1, 1, 2), None, **LK)
            back, st2, _ = cv2.calcOpticalFlowPyrLK(g, s.prev, nxt, None, **LK)
            ok = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm(back.reshape(-1, 2) - s.cur, axis=1) < 0.7)
            s.cur, s.ref_pts = nxt.reshape(-1, 2)[ok], s.ref_pts[ok]
        if len(s.cur) >= 8:
            if s.mode == "H": Hm, inl = cv2.findHomography(s.ref_pts, s.cur, cv2.RANSAC, 2.0)
            else:
                A, inl = cv2.estimateAffinePartial2D(s.ref_pts, s.cur, method=cv2.RANSAC, ransacReprojThreshold=2.0)
                Hm = None if A is None else np.vstack([A, [0, 0, 1]])
            if Hm is not None:
                s.Hm = Hm; inl = inl.ravel() > 0; s.cur, s.ref_pts = s.cur[inl], s.ref_pts[inl]
        if len(s.cur) < s.nmin and region_now is not None:
            new = s._detect(g if feat_img is None else feat_img, region_now)
            if len(new):
                if len(s.cur):
                    dd = np.min(np.linalg.norm(new[:, None] - s.cur[None], axis=2), axis=1); new = new[dd > 6]
                if len(new):
                    s.ref_pts = np.vstack([s.ref_pts, hmap(np.linalg.inv(s.Hm), new)]); s.cur = np.vstack([s.cur, new])
        s.prev = g
        return s.Hm

def blackhat(g): return cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, K(5))

def track(name):
    o = OBJ[name]; G = o["geo"]; d = np.load(f"{OUT}/{name}_plate.npz"); Mref = d["mask"]; iref = int(d["iref"])
    i0, i1 = idx_of(o["t0"]), idx_of(o["t1"]); src = Master()
    fr = {i: cv2.cvtColor(src.get(i), cv2.COLOR_RGB2GRAY) for i in range(i0, i1 + 1)}
    gref = fr[iref]
    floor_reg = polymask(G["floor_track"]) & ~dil(Mref, 25) & (cv2.GaussianBlur(gref, (9, 9), 0) < 245)
    res = {iref: dict(Hf=np.eye(3), Ht=np.eye(3), Hd=np.eye(3))}
    for direction in (1, -1):
        tf = Tracker(gref, floor_reg, "H", blackhat(gref), nmin=60)
        tt = Tracker(gref, polymask(G["edge_track"]) & ~dil(Mref, 15), "S", nmin=12, maxc=120)
        td = Tracker(gref, polymask(G["door_track"]) & ~dil(Mref, 15), "S", nmin=12, maxc=150)
        rng = range(iref + 1, i1 + 1) if direction == 1 else range(iref - 1, i0 - 1, -1)
        for i in rng:
            g = fr[i]
            Mi = cv2.warpPerspective(Mref.astype(np.uint8), tf.Hm, (W, H)) > 0
            regf = (cv2.warpPerspective(polymask(G["floor_track"]).astype(np.uint8), tf.Hm, (W, H)) > 0) & ~dil(Mi, 60) & (cv2.GaussianBlur(g, (9, 9), 0) < 245)
            Hf = tf.step(g, regf, blackhat(g))
            Ht = tt.step(g, (cv2.warpPerspective(polymask(G["edge_track"]).astype(np.uint8), tt.Hm, (W, H)) > 0) & ~dil(Mi, 40))
            Hd = td.step(g, (cv2.warpPerspective(polymask(G["door_track"]).astype(np.uint8), td.Hm, (W, H)) > 0) & ~dil(Mi, 40))
            res[i] = dict(Hf=Hf.copy(), Ht=Ht.copy(), Hd=Hd.copy(), nf=len(tf.cur))
            if (i - iref) % 40 == 0: print(" ", i, len(tf.cur), len(tt.cur), len(td.cur), flush=True)
    pickle.dump(res, open(f"{OUT}/{name}_geo.pkl", "wb")); print("geo saved", len(res))

def detect_edge(gray, x_pred, y_a, y_b, half=45):
    """vertical step edge (darker left -> brighter right) near x_pred between rows y_a..y_b -> (top_pt, bottom_pt) or None"""
    g = cv2.GaussianBlur(gray.astype(np.float32), (5, 5), 1.5); gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)
    xs, ys = [], []
    for y in range(max(0, int(y_a)), min(H, int(y_b)), 4):
        x0, x1 = int(max(2, x_pred - half)), int(min(W - 2, x_pred + half))
        if x1 - x0 < 10: continue
        row = gx[y, x0:x1]; k = int(np.argmax(row))
        if row[k] > 12: xs.append(x0 + k); ys.append(y)
    if len(xs) < 8: return None
    xs, ys = np.array(xs, float), np.array(ys, float)
    best = None
    for _ in range(60):
        a, b = np.random.choice(len(xs), 2, replace=False)
        if ys[a] == ys[b]: continue
        s = (xs[b] - xs[a]) / (ys[b] - ys[a]); inl = np.abs(xs - (xs[a] + s * (ys - ys[a]))) < 2.5
        if best is None or inl.sum() > best.sum(): best = inl
    if best.sum() < 6: return None
    p = np.polyfit(ys[best], xs[best], 1)
    return np.array([np.polyval(p, y_a), y_a]), np.array([np.polyval(p, y_b + 400), y_b + 400])

def regions_at(G, r, gray=None, hole=None):
    """plane regions (polygons) in this frame from the reference geometry"""
    Hf, Ht = r["Hf"], r["Ht"]; out = []
    P = {k: hmap(Hf, [v])[0] for k, v in G["floor_pts"].items()}
    top = hmap(Ht, [G["edge_top"]])[0]; bot = P["c0"]
    if gray is not None and hole is not None and hole.any():
        ys_h = np.nonzero(hole[:, int(np.clip(top[0], 0, W - 1))])[0]
        ytop = ys_h.min() if len(ys_h) else top[1] + 60
        e = detect_edge(gray, top[0], max(0, min(top[1], ytop) - 200), ytop - 8)
        if e is not None: top, bot = e
    if G.get("soft_column"):
        e_hi = top + (top - bot) * 5; e_lo = bot + (bot - top) * 5; BIG = 3000
        def along(a, b, y): t = (y - a[1]) / (b[1] - a[1] + 1e-6); return a + t * (b - a)
        lo = along(top, bot, P["fw_c"][1])
        out.append(("farwall", [[tuple(e_hi), (-BIG, e_hi[1]), (-BIG, P["fwL_t"][1]), tuple(P["fwL_t"]), tuple(along(top, bot, P["fw_ct"][1]))]]))
        out.append(("farskirt", [[tuple(P["fwL_t"]), tuple(along(top, bot, P["fw_ct"][1])), tuple(lo), tuple(P["fwL"])]]))
        out.append(("floor", [[(-BIG, P["fwL"][1]), tuple(P["fwL"]), tuple(lo), tuple(e_lo), (-BIG, BIG)]]))
        out.append(("column", [[tuple(e_hi), (BIG, e_hi[1]), (BIG, BIG), tuple(e_lo)]]))
        return out
    def along(a, b, y):      # point on line a-b at height y
        t = (y - a[1]) / (b[1] - a[1] + 1e-6); return a + t * (b - a)
    e_hi = along(bot, top, -600)
    BIG = 3000
    out.append(("farwall", [[tuple(e_hi), (-BIG, -600), (-BIG, P["fwL_t"][1]), tuple(P["fwL_t"]), tuple(P["fw_ct"])]]))
    out.append(("farskirt", [[tuple(P["fwL_t"]), tuple(P["fw_ct"]), tuple(P["fw_c"]), tuple(P["fwL"])]]))
    out.append(("column", [[tuple(e_hi), (BIG, -600), (BIG, P["r1_t"][1]), tuple(P["r1_t"]), tuple(P["c1_t"]), tuple(P["c0_ct"])]]))
    out.append(("colskirt", [[tuple(P["c0_ct"]), tuple(P["c1_t"]), tuple(P["r1_t"]), tuple(P["r1"]), tuple(P["c1"]), tuple(P["c0"])]]))
    out.append(("floor", [[(-BIG, P["fwL"][1]), tuple(P["fwL"]), tuple(P["fw_c"]), tuple(P["c0"]), tuple(P["c1"]), tuple(P["r1"]), (BIG, P["r1"][1]), (BIG, BIG), (-BIG, BIG)]]))
    return out

def obj_mask(f, o, roi, keep):
    hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV).astype(np.float32) / np.array([180, 255, 255], np.float32)
    hsv = cv2.GaussianBlur(hsv, (5, 5), 0)
    ring = dil(roi, 40) & ~roi & ~keep
    ms, mv = (np.median(hsv[..., 1][ring]), np.median(hsv[..., 2][ring])) if ring.any() else (0.1, 0.85)
    col = (hsv[..., 1] > ms + o.get("dsat", 0.2)) | (hsv[..., 2] < mv - o.get("dval", 0.3))
    col &= roi
    shadow = (hsv[..., 2] < mv - 0.06) & dil(col, 40) & roi
    m = col | shadow
    if o.get("red_refl"):        # faint red reflections of the basket in the glossy floor
        hh = hsv[..., 0]; red = ((hh < 0.045) | (hh > 0.93)) & (hsv[..., 1] > ms + 0.05) & roi
        m |= red
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, K(9)) > 0
    m = fill_holes(m) & roi
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    for k in range(1, n):
        if stats[k, cv2.CC_STAT_AREA] < 150: m[lab == k] = False
    return dil(m, o.get("dil2", 7)) & ~keep

def patches(name, only=None):
    o = OBJ[name]; G = o["geo"]; d = np.load(f"{OUT}/{name}_plate.npz"); plate = d["plate"].astype(np.float32); Mref = d["mask"]
    geo = pickle.load(open(f"{OUT}/{name}_geo.pkl", "rb")); src = Master(); out = {}
    hp_ref = plate - cv2.GaussianBlur(plate, (0, 0), 10.0)
    keep_ref = polymask(o["keep"]) if o.get("keep") else np.zeros((H, W), bool)
    for i in sorted(geo):
        if only is not None and i not in only: continue
        r = geo[i]; f = src.get(i)
        roi = cv2.warpPerspective(dil(Mref, o.get("roi_pad", 60)).astype(np.uint8), r["Hf"], (W, H)) > 0
        roi |= cv2.warpPerspective(dil(Mref, o.get("roi_pad", 60)).astype(np.uint8), r["Ht"], (W, H)) > 0
        keep = cv2.warpPerspective(keep_ref.astype(np.uint8), r["Hd"], (W, H)) > 0
        M = obj_mask(f, o, roi, keep)
        if M.sum() < 100: continue
        ys, xs = np.nonzero(dil(M, 70)); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        regs = regions_at(G, r, cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), M)
        sub = f[y0:y1, x0:x1].astype(np.float32); ms = M[y0:y1, x0:x1]
        sh = lambda polys: [[(x - x0, y - y0) for x, y in p] for p in polys]
        fill = plane_fill(sub, ms, [sh(p) for _, p in regs])
        fl = polymask(sh(dict(regs)["floor"]), ms.shape) & ms
        if G.get("tex_col_y"):       # floor texture on the column side only well below the far-wall line, faded in
            colside = polymask(sh(dict(regs)["column"]), ms.shape) & ms
            yy = np.arange(ms.shape[0])[:, None] + y0
            fl = fl | (colside & (yy > G["tex_col_y"](r)))
        hp = cv2.warpPerspective(hp_ref, r["Hf"], (W, H), flags=cv2.INTER_LINEAR)[y0:y1, x0:x1]
        fill[fl] += np.clip(hp[fl], -18, 12)
        a = cv2.GaussianBlur(dil(ms, 2).astype(np.float32), (0, 0), 2.5); a = np.maximum(a, ero(ms, 2).astype(np.float32))
        out[i] = (y0, x0, np.clip(fill, 0, 255).astype(np.uint8), (a * 255).astype(np.uint8))
    pickle.dump(out, open(f"{OUT}/{name}_patches.pkl", "wb"), protocol=4); print("patches", name, len(out))

if __name__ == "__main__":
    name = sys.argv[1]
    if "--patch-only" not in sys.argv: track(name)
    patches(name)
