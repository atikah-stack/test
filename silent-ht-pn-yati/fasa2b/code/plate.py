import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from clean import *
from objects import OBJ
def ref_mask(o, f):
    hull = polymask(o["hull"] + o.get("hull_add", [])); keep = polymask(o.get("keep", [])) if o.get("keep") else np.zeros_like(hull)
    hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV).astype(np.float32) / np.array([180, 255, 255], np.float32)
    hsvb = cv2.GaussianBlur(hsv, (5, 5), 0)
    obj = ((hsvb[..., 1] > o["sat"]) | (hsvb[..., 2] < o["dark_v"])) & hull
    obj = cv2.morphologyEx(obj.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)) > 0
    obj = fill_holes(obj) & hull
    d = o["dil"]; obj = cv2.dilate(obj.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * d + 1, 2 * d + 1))) > 0
    if o.get("hullonly"):
        g = o.get("grow", 0)
        near = cv2.dilate(hull.astype(np.uint8), np.ones((2 * g + 1, 2 * g + 1), np.uint8)) > 0 if g else hull
        col = ((hsvb[..., 1] > o["sat"]) | (hsvb[..., 2] < o["dark_v"])) & near
        col = cv2.dilate(col.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        obj = hull | col
    return obj & ~keep
if __name__ == "__main__":
    name = sys.argv[1]; o = OBJ[name]; os.makedirs(OUT, exist_ok=True)
    src = Master(); ir = idx_of(o["tref"]); f = src.get(ir).copy()
    m = ref_mask(o, f)
    pad = 140; ys, xs = np.nonzero(m); y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad); x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad)
    keep = polymask(o["keep"]) if o.get("keep") else np.zeros_like(m)
    if o.get("fill") == "plane":
        plate = plane_fill(f, m, o["regions"], o.get("tex"))
    else:
        sub = criminisi(f[y0:y1, x0:x1], m[y0:y1, x0:x1], log=True)
        plate = f.astype(np.float32).copy(); plate[y0:y1, x0:x1] = sub
    np.savez_compressed(f"{OUT}/{name}_plate.npz", plate=np.clip(plate, 0, 255).astype(np.uint8), mask=m, iref=ir)
    vis = f.copy(); vis[m] = (0.5 * vis[m] + [0, 127, 0]).astype(np.uint8)
    cv2.imwrite(f"{OUT}/{name}_plate_vis.jpg", cv2.cvtColor(np.hstack([vis[y0:y1, x0:x1], np.clip(plate[y0:y1, x0:x1], 0, 255).astype(np.uint8)]), cv2.COLOR_RGB2BGR))
    print("plate", name, ir, m.sum())
