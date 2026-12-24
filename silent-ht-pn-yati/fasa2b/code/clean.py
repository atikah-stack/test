"""Fasa 2B — local object removal (no generative model, no full-frame regeneration).
Per object: one clean plate made at a reference frame by exemplar inpainting (pixels copied from the same frame's own
wall/floor), then carried to every native frame by background optical flow (flow inside the hole interpolated from the
surrounding background). Only pixels inside the object's own mask are replaced; colour/exposure is matched per frame
from the ring around the mask. Everything outside the mask stays original."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import os, json, numpy as np, cv2
from core import Master, PTS, W, H
S = "/tmp/claude-0/s/472480194831/scratchpad"; OUT = S + "/yati2b/patch"

def idx_of(t): return int(np.argmin(np.abs(PTS - t)))

def membrane(D, known, levels=None):
    """smooth push-pull interpolation of D (HxWxC float) from known pixels into unknown ones"""
    D = D.astype(np.float32)
    if D.ndim == 2: D = D[..., None]
    w = known.astype(np.float32)[..., None]; Dw = D * w
    pyr = [(Dw, w)]
    while min(Dw.shape[:2]) > 2:
        Dw = cv2.pyrDown(Dw); w = cv2.pyrDown(w)
        if Dw.ndim == 2: Dw = Dw[..., None]
        if w.ndim == 2: w = w[..., None]
        pyr.append((Dw, w))
    Dw, w = pyr[-1]
    tot = max(float(w.sum()), 1e-6); mean = Dw.reshape(-1, Dw.shape[2]).sum(0) / tot
    out = np.where(w > 1e-6, Dw / np.maximum(w, 1e-6), mean)
    for Dw, w in reversed(pyr[:-1]):
        up = cv2.resize(out, (Dw.shape[1], Dw.shape[0]), interpolation=cv2.INTER_LINEAR)
        if up.ndim == 2: up = up[..., None]
        wc = np.clip(w, 0, 1)
        val = np.where(w > 1e-6, Dw / np.maximum(w, 1e-6), up)
        out = wc * val + (1 - wc) * up
    return out

def criminisi(img, hole, src_ok=None, ps=15, search=160, log=False):
    """exemplar inpainting (Criminisi et al. 2004) inside `hole`; patches only copied from src_ok pixels of the same image"""
    img = img.astype(np.float32).copy(); hole = hole.copy().astype(bool)
    h2 = ps // 2; Hh, Ww = hole.shape
    src = (~hole) if src_ok is None else (src_ok & ~hole)
    conf = (~hole).astype(np.float32)
    valid_src = cv2.erode(src.astype(np.uint8), np.ones((ps, ps), np.uint8)) > 0   # patch centres fully inside source
    it = 0
    while hole.any():
        it += 1
        hm = hole.astype(np.uint8)
        front = (hm - cv2.erode(hm, np.ones((3, 3), np.uint8))) > 0
        ys, xs = np.nonzero(front)
        g = cv2.GaussianBlur(cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32), (5, 5), 1.2)
        g[hole] = 0
        gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
        gx[cv2.dilate(hm, np.ones((3, 3), np.uint8)) > 0] = 0; gy[cv2.dilate(hm, np.ones((3, 3), np.uint8)) > 0] = 0
        gxm = cv2.dilate(np.abs(gx), np.ones((ps, ps), np.uint8)); gym = cv2.dilate(np.abs(gy), np.ones((ps, ps), np.uint8))
        mf = cv2.GaussianBlur(hm.astype(np.float32), (7, 7), 2)
        nx = cv2.Sobel(mf, cv2.CV_32F, 1, 0, ksize=3); ny = cv2.Sobel(mf, cv2.CV_32F, 0, 1, ksize=3)
        nn = np.sqrt(nx ** 2 + ny ** 2) + 1e-6
        cs = cv2.boxFilter(conf, -1, (ps, ps), normalize=True)
        P = cs[ys, xs] * (np.abs(-gym[ys, xs] * nx[ys, xs] / nn[ys, xs] + gxm[ys, xs] * ny[ys, xs] / nn[ys, xs]) / 255.0 + 0.001)
        k = int(np.argmax(P)); y, x = ys[k], xs[k]
        y = min(max(y, h2), Hh - h2 - 1); x = min(max(x, h2), Ww - h2 - 1)
        tp = img[y - h2:y + h2 + 1, x - h2:x + h2 + 1]; tm = (~hole[y - h2:y + h2 + 1, x - h2:x + h2 + 1]).astype(np.float32)
        y0, y1 = max(0, y - search), min(Hh, y + search + 1); x0, x1 = max(0, x - search), min(Ww, x + search + 1)
        reg = img[y0:y1, x0:x1]
        r = cv2.matchTemplate(reg, tp, cv2.TM_SQDIFF, mask=np.repeat(tm[..., None], 3, 2))
        vs = valid_src[y0 + h2:y1 - h2, x0 + h2:x1 - h2][:r.shape[0], :r.shape[1]]
        r = np.where(vs, r, np.inf)
        if not np.isfinite(r).any():          # widen search
            r2 = cv2.matchTemplate(img, tp, cv2.TM_SQDIFF, mask=np.repeat(tm[..., None], 3, 2)); vs2 = valid_src[h2:Hh - h2, h2:Ww - h2]
            r2 = np.where(vs2, r2, np.inf); by, bx = np.unravel_index(np.argmin(r2), r2.shape); sy, sx = by + h2, bx + h2
        else:
            by, bx = np.unravel_index(np.argmin(r), r.shape); sy, sx = y0 + by + h2, x0 + bx + h2
        sp = img[sy - h2:sy + h2 + 1, sx - h2:sx + h2 + 1]
        hp = hole[y - h2:y + h2 + 1, x - h2:x + h2 + 1]
        img[y - h2:y + h2 + 1, x - h2:x + h2 + 1][hp] = sp[hp]
        conf[y - h2:y + h2 + 1, x - h2:x + h2 + 1][hp] = cs[y, x]
        hole[y - h2:y + h2 + 1, x - h2:x + h2 + 1] = False
        if log and it % 200 == 0: print("  criminisi", it, int(hole.sum()), flush=True)
    return img

def polymask(polys, shape=(H, W)):
    m = np.zeros(shape, np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], 1)
    return m > 0

def fill_holes(m):
    m8 = m.astype(np.uint8) * 255; ff = m8.copy(); h, w = m8.shape
    cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 255)
    return (m8 > 0) | (ff == 0)

def plane_fill(img, hole, regions, tex=None):
    """Structure-aware fill for walls/floors: each region (polygon list) is filled by smooth interpolation from that
    region's own visible pixels only, so edges between planes (wall corner, skirting, floor line) stay crisp.
    tex: list of (region_polys, dx, dy, sigma) -> adds fine texture (high-pass) copied from the same image at offset."""
    img = img.astype(np.float32); out = img.copy(); Hh, Ww = hole.shape
    for polys in regions:
        R = polymask(polys, hole.shape)
        known = R & ~hole
        if not (R & hole).any(): continue
        ys, xs = np.nonzero(R); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        fill = membrane(img[y0:y1, x0:x1], known[y0:y1, x0:x1])
        sel = (R & hole)[y0:y1, x0:x1]
        out[y0:y1, x0:x1][sel] = fill[sel]
    for polys, dx, dy, sg in (tex or []):
        R = polymask(polys, hole.shape) & hole
        hp = img - cv2.GaussianBlur(img, (0, 0), sg)
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        hp_s = cv2.warpAffine(hp, M, (Ww, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        out[R] += np.clip(hp_s[R], -18, 12)
    return np.clip(out, 0, 255)
