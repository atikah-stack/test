"""Aziz Demam — render core: multi-source decode, speed pieces, natural grade, overlay compositing."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import json, os, subprocess, numpy as np, cv2
S = "/tmp/claude-0/s/472480194831/scratchpad"
ENG = S + "/engA"
D = S + "/aziz_dl"
W, H, FPS = 1080, 1920, 30

# ---------------- sources (raw files are only read, never modified) ----------------
# gain = per-clip exposure / white-balance match to the main footage (measured: median luma, R/G, B/G)
SRC = {
    "M":  dict(path=D + "/copy_4E1415B1-B728-43B6-94F1-6F01E80BAE3A.mov", fps=25, n=6180, vf="", gain=(1.0, 1.0, 1.0),
               name="Raw footage (presenter + house tour)"),
    "X1": dict(path=D + "/IMG_1384.mov", fps=25, n=55, vf="crop=1212:2156:{x}:0,", x=690, gain=(1.045, 1.04, 1.06),
               name="Exterior IMG_1384 (sudut hadapan + anjung)"),
    "X2": dict(path=D + "/IMG_1402.MOV", fps=25, n=165, vf="crop=1215:2160:{x}:0,", x=1100, gain=(0.965, 0.965, 0.975),
               name="Exterior IMG_1402 (sisi rumah + pintu sisi)"),
    "BT": dict(path=D + "/IMG_1324.mov", fps=60, n=112, vf="", gain=(1.11, 1.11, 1.13), name="Bilik tidur IMG_1324"),
    "BA": dict(path=D + "/IMG_1327.mov", fps=60, n=228, vf="", gain=(1.04, 1.06, 1.09), name="Bilik air IMG_1327"),
}

class Clip:
    """Sequential decoder by frame index (original frames only, no interpolation)."""
    def __init__(s, key):
        s.k = key; s.c = SRC[key]; s.p = None; s.pos = None; s.cache = {}
    def _start(s, i):
        if s.p: s.p.kill()
        ss = max(0.0, i / s.c["fps"] - 0.5 / s.c["fps"])
        vf = s.c["vf"].format(x=s.c.get("x", 0)) + f"scale={W}:{H}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=lanczos,format=rgb24"
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}", "-i", s.c["path"], "-an", "-fps_mode", "passthrough", "-vf", vf, "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        s.pos = i
    def get(s, i):
        i = max(0, min(s.c["n"] - 1, i))
        if i in s.cache: return s.cache[i]
        if s.p is None or i < s.pos or i - s.pos > 200: s._start(i)
        while s.pos <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3:   # end of clip: hold last decoded frame
                s.c["n"] = s.pos; return s.cache[max(s.cache)]
            s.cache[s.pos] = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.pos += 1
        if len(s.cache) > 30:
            for k in sorted(s.cache)[:-30]: del s.cache[k]
        return s.cache[i]

# ---------------- speed pieces (R = source seconds) ----------------
def piece_T(L, v0, v1): return 2.0 * L / (v0 + v1)
def seg_dur(seg): return sum(piece_T(*p) for p in seg["pieces"])
def seg_pos(seg, tau):
    R = seg["R0"]
    for (L, v0, v1) in seg["pieces"]:
        T = piece_T(L, v0, v1)
        if tau <= T + 1e-9:
            x = max(0.0, tau / T); e = 3 * x * x - 2 * x ** 3
            return R + T * (v0 * x + (v1 - v0) * (x ** 3 - x ** 4 / 2)), v0 + (v1 - v0) * e
        R += L; tau -= T
    L, v0, v1 = seg["pieces"][-1]
    return R + v1 * max(0.0, tau), v1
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

# ---------------- natural architectural grade ----------------
def curve_lut(pts):
    xs, ys = zip(*pts); x = np.arange(256) / 255.0
    y = np.interp(x, xs, ys); y = np.convolve(np.pad(y, 6, mode="edge"), np.ones(13) / 13, mode="valid")
    return np.clip(y * 255, 0, 255).astype(np.float32)
LUT = curve_lut([(0, 0), (.15, .14), (.5, .515), (.85, .87), (1, .99)])   # gentle contrast, highlights kept below clip
SAT = 1.04
def grade(f, gain=(1, 1, 1)):
    f = np.clip(f.astype(np.float32) * np.array(gain, np.float32), 0, 255)
    f = LUT[f.astype(np.uint8)]
    Y = f[..., 0:1] * .2126 + f[..., 1:2] * .7152 + f[..., 2:3] * .0722
    return np.clip(Y + SAT * (f - Y), 0, 255)

def fetch(clip, R, speed):
    fps = clip.c["fps"]; fi = R * fps
    step = abs(speed) * fps / FPS; span = step * 0.5           # 180-degree shutter from real frames
    if span < 1.2: return clip.get(int(round(fi))).astype(np.float32)
    n = min(6, int(round(span)) + 1)
    idx = sorted(set(int(round(fi - span + k * span / (n - 1))) for k in range(n)))
    acc = np.zeros((H, W, 3), np.float32)
    for j in idx: acc += clip.get(j)
    return acc / len(idx)

def zoom_frame(f, z, cx=0.5, cy=0.5):
    if abs(z - 1) < 1e-4: return f
    cw, ch = W / z, H / z
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- overlay (HTML -> transparent PNG per frame) ----------------
def render_overlay(events, dur, name):
    od = f"{S}/ovA_{name}"; ev = od + ".json"
    json.dump(events, open(ev, "w"), ensure_ascii=False)
    subprocess.run(["rm", "-rf", od])
    r = subprocess.run(["node", ENG + "/render.js", ev, od, str(dur), str(FPS)], capture_output=True, text=True)
    print(r.stdout.strip()[-1500:], r.stderr.strip()[-800:])
    if r.returncode: raise SystemExit("overlay failed")
    return od, json.load(open(od + "/index.json"))
def composite(f, od, idx, k):
    e = idx.get(str(k))
    if not e: return f
    im = cv2.imread(os.path.join(od, e[0]), cv2.IMREAD_UNCHANGED)
    x, y = e[1], e[2]; h, w = im.shape[:2]; h = min(h, H - y); w = min(w, W - x); im = im[:h, :w]
    a = im[..., 3:4].astype(np.float32) / 255.0
    f[y:y + h, x:x + w] = im[..., :3][..., ::-1].astype(np.float32) * a + f[y:y + h, x:x + w] * (1 - a)
    return f
