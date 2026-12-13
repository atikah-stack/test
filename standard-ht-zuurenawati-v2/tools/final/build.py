import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import json, subprocess, os, numpy as np, cv2
from src import Source, PTS, N, idx_of_E, SFPS, S
FPS = 30
W, H = 1080, 1920
ENG = S + "/eng2"

# segment: dict(E0=source start (s), pieces=[(len_E, v0, v1), ...], zoom=[(tau,(z,cx,cy))], grade=0..1 or gradeE=fn)
def piece_T(L, v0, v1): return 2.0 * L / (v0 + v1)
def seg_dur(seg): return sum(piece_T(*p) for p in seg["pieces"])
def seg_pos(seg, tau):
    """(E, speed) at local output time tau; speed follows smoothstep between v0 and v1 inside a piece"""
    E = seg["E0"]
    for (L, v0, v1) in seg["pieces"]:
        T = piece_T(L, v0, v1)
        if tau <= T + 1e-9:
            x = max(0.0, tau / T)
            e = 3 * x * x - 2 * x ** 3
            return E + T * (v0 * x + (v1 - v0) * (x ** 3 - x ** 4 / 2)), v0 + (v1 - v0) * e
        E += L; tau -= T
    L, v0, v1 = seg["pieces"][-1]
    return E + v1 * max(0.0, tau), v1

def seg_end(seg): return seg["E0"] + sum(p[0] for p in seg["pieces"])

def build_track(segs):
    t = 0.0; out = []
    for s in segs:
        d = seg_dur(s); out.append((t, t + d, s)); t += d
    return out, t

def eased(a, b, x):
    x = min(1, max(0, x)); e = 3 * x * x - 2 * x ** 3; return a + (b - a) * e

def kf(keys, t, default):
    if not keys: return default
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            x = (t - t0) / max(1e-6, t1 - t0)
            if isinstance(v0, (tuple, list)): return tuple(eased(a, b, x) for a, b in zip(v0, v1))
            return eased(v0, v1, x)
    return keys[-1][1]

# ---------------- Natural Architectural grade ----------------
def curve_lut(pts):
    xs, ys = zip(*pts); x = np.arange(256) / 255.0
    y = np.interp(x, xs, ys)
    y = np.convolve(np.pad(y, 6, mode="edge"), np.ones(13) / 13, mode="valid")
    return np.clip(y * 255, 0, 255).astype(np.float32)
# exterior: footage is already well exposed -> only a gentle S-curve, highlights protected (sky stays natural)
LUT_EXT = curve_lut([(0, 0), (.2, .205), (.5, .51), (.82, .835), (1, .985)])
# interior: slightly brighter mids, highlights kept below clipping
LUT_INT = curve_lut([(0, 0), (.2, .215), (.5, .53), (.85, .875), (1, .985)])
GAIN_EXT = np.array([1.0, 1.0, 1.0], np.float32)
GAIN_INT = np.array([0.988, 1.0, 1.012], np.float32)   # neutralises the warm cast measured on interior walls (R/B 1.05 -> ~1.03)
SAT_EXT, SAT_INT = 1.03, 1.03
def grade(fr, w, on=True):
    f = fr.astype(np.float32)
    if not on: return f
    g = GAIN_EXT * (1 - w) + GAIN_INT * w
    f = np.clip(f * g, 0, 255)
    lut = LUT_EXT * (1 - w) + LUT_INT * w
    f = lut[f.astype(np.uint8)]
    Y = f[..., 0:1] * .2126 + f[..., 1:2] * .7152 + f[..., 2:3] * .0722
    s = SAT_EXT * (1 - w) + SAT_INT * w
    return np.clip(Y + s * (f - Y), 0, 255)

def ss(a, b, x):
    x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def gradeE(E):
    """0 = exterior, 1 = interior; smooth at doorways"""
    w = ss(39.0, 42.0, E)                               # main door -> Ruang Tamu
    w -= ss(224.5, 226.5, E) * (1 - ss(236.5, 238.5, E))  # side door -> car porch -> Bilik Kucing
    return max(0.0, min(1.0, w))

# ---------------- frame fetch: only original frames; real-frame blending at high speed ----------------
def fetch(src, E, speed, blur=True):
    i = idx_of_E(E)
    step = abs(speed) * SFPS / FPS          # source frames per output frame
    span = step * 0.5 if blur else 0         # 180-degree shutter
    if span < 1.5: return src.get(i).astype(np.float32), 1
    n = min(8, int(round(span)) + 1)
    idxs = sorted(set(max(0, min(N - 1, int(round(i - span + k * span / (n - 1))))) for k in range(n)))
    acc = np.zeros((H, W, 3), np.float32)
    for j in idxs: acc += src.get(j)
    return acc / len(idxs), len(idxs)

def zoom_frame(f, z, cx=0.5, cy=0.5):
    if abs(z - 1) < 1e-4: return f
    cw, ch = W / z, H / z
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- overlay ----------------
def render_overlay(events, dur, name):
    od = f"{S}/ov2_{name}"
    ev = f"{od}.json"; json.dump(events, open(ev, "w"), ensure_ascii=False)
    subprocess.run(["rm", "-rf", od]); r = subprocess.run(["node", ENG + "/render.js", ev, od, str(dur), str(FPS)], capture_output=True, text=True)
    print(r.stdout.strip()[-800:], r.stderr.strip()[-500:])
    if r.returncode: raise SystemExit("overlay failed")
    return od, json.load(open(od + "/index.json"))

def composite(f, od, idx, k):
    e = idx.get(str(k))
    if not e: return f
    im = cv2.imread(os.path.join(od, e[0]), cv2.IMREAD_UNCHANGED)
    x, y = e[1], e[2]; h, w = im.shape[:2]
    h = min(h, H - y); w = min(w, W - x); im = im[:h, :w]
    a = im[..., 3:4].astype(np.float32) / 255.0
    rgb = im[..., :3][..., ::-1].astype(np.float32)
    f[y:y + h, x:x + w] = rgb * a + f[y:y + h, x:x + w] * (1 - a)
    return f
