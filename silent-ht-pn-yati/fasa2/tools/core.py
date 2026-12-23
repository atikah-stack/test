"""Pn. Yati — Fasa 2 render engine. Single master (HEVC 1080x1920, VFR ~120 fps), PTS-based retime to 30 fps CFR.
Native frames only: nearest frame by PTS for slow/normal speeds; for fast segments (>= 1.25x master) the native frames inside a
180-degree shutter window are averaged (natural motion blur). No optical-flow interpolation. The master is only read."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import json, os, subprocess, numpy as np, cv2
S = "/tmp/claude-0/s/472480194831/scratchpad"
ENG = S + "/engY"
MASTER = S + "/yati_dl/raw silent ht.mov"
W, H, FPS = 1080, 1920, 30
PTS = np.loadtxt(S + "/yati/pts.txt")
BLEND_FROM = 1.25

class Master:
    def __init__(s): s.p = None; s.pos = None; s.cache = {}; s.decoded = 0
    def _start(s, i):
        if s.p: s.p.kill()
        ss = max(0.0, PTS[i] - 0.004)
        vf = f"scale={W}:{H}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=lanczos,format=rgb24"
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}", "-i", MASTER, "-an", "-fps_mode", "passthrough", "-vf", vf, "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        s.pos = i; s.cache = {}
    def get(s, i):
        i = int(max(0, min(len(PTS) - 1, i)))
        if i in s.cache: return s.cache[i]
        if s.p is None or i < s.pos or i - s.pos > 360: s._start(i)
        while s.pos <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: return s.cache[max(s.cache)]
            s.cache[s.pos] = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.pos += 1; s.decoded += 1
        for k in [k for k in s.cache if k < i - 24]: del s.cache[k]
        return s.cache[i]

def frames_for(m, v):
    """native frame indices for master time m at master speed v (output 30 fps)"""
    i = int(np.clip(np.searchsorted(PTS, m), 1, len(PTS) - 1)); i = i - 1 if (m - PTS[i - 1]) < (PTS[i] - m) else i
    if v < BLEND_FROM: return [i]
    shutter = 1.0 if v >= 1.5 else 0.5    # 360-degree shutter for door/corridor passes (less strobing), 180 degrees below 1.5x
    half = 0.5 * (v / FPS) * shutter
    a, b = np.searchsorted(PTS, m - half), np.searchsorted(PTS, m + half, side="right")
    idx = list(range(max(0, a), min(len(PTS), b)))
    return idx or [i]

def fetch(src, m, v):
    idx = frames_for(m, v)
    if len(idx) == 1: return src.get(idx[0]).astype(np.float32), idx
    acc = np.zeros((H, W, 3), np.float32)
    for j in idx: acc += src.get(j)
    return acc / len(idx), idx

# ---- natural warm-neutral architectural grade (gentle contrast, highlights protected, slight saturation) ----
def curve_lut(pts):
    xs, ys = zip(*pts); x = np.arange(256) / 255.0
    y = np.interp(x, xs, ys); y = np.convolve(np.pad(y, 6, mode="edge"), np.ones(13) / 13, mode="valid")
    return np.clip(y * 255, 0, 255).astype(np.float32)
LUT = curve_lut([(0, 0), (.15, .14), (.5, .51), (.85, .865), (1, .99)])
SAT = 1.03
def grade(f, gr=1.0, gb=1.0, wb=True, ex=1.0):
    if wb and (gr != 1.0 or gb != 1.0 or ex != 1.0):
        f = f * np.array([gr, ex, gb], np.float32)
    f = np.clip(f, 0, 255)
    f = LUT[f.astype(np.uint8)]
    Y = f[..., 0:1] * .2126 + f[..., 1:2] * .7152 + f[..., 2:3] * .0722
    return np.clip(Y + SAT * (f - Y), 0, 255)

def zoom_frame(f, z, cx=0.5, cy=0.5):
    if abs(z - 1) < 1e-4: return f
    cw, ch = W / z, H / z
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def render_overlay(events, dur, name):
    od = f"{S}/ovY_{name}"; ev = od + ".json"
    json.dump(events, open(ev, "w"), ensure_ascii=False)
    subprocess.run(["rm", "-rf", od])
    r = subprocess.run(["node", ENG + "/render.js", ev, od, str(dur), str(FPS)], capture_output=True, text=True)
    print(r.stdout.strip()[-3000:], r.stderr.strip()[-800:])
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
