"""Revision 03 renderer. usage: render.py OUT.mp4 F0 F1 [LOG.json] | render.py --stills t1,t2,... OUTDIR [--noov]
Changes vs Revision 02: correct HLG->709 mezzanine (mz3), 4K sources (mzhi3) for crops / push-ins / collage 02,
geometry first then grade, panel expansion, per-clip true fps and source-frame logging (duplicate check)."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, av
from tl import LAYERS, FPS, NF, HI, FPS_SRC, gain, toe, vib, eo3, eio, srcmap
from gr import grade
W = os.path.dirname(os.path.abspath(__file__))
def path_of(clip, hi):
    for p in ([f"{W}/mzhi3/{clip}.mp4"] if hi else []) + [f"{W}/mz3/{clip}.mp4", f"{W}/mz/{clip}.mp4"]:
        if os.path.exists(p): return p
    raise FileNotFoundError(clip)
META = {}
def meta(p):
    if p not in META:
        c = av.open(p); s = c.streams.video[0]; n = s.frames or sum(1 for _ in c.decode(video=0)); META[p] = (float(s.average_rate), n)
    return META[p]
for l in LAYERS:
    l["st"], _ = srcmap(l); l["n"] = len(l["st"]); l["hi"] = l["clip"] in HI; l["path"] = path_of(l["clip"], l["hi"])
    l["fs"], l["nsrc"] = meta(l["path"]); l["fs"] = FPS_SRC.get(l["clip"], l["fs"]);   # plates keep their true 25 fps timing
    l["sc"] = 2 if "mzhi3" in l["path"] else 1
    if "tout" in l and l["tout"] < 90: l["t1"] = round(l["tout"] + (0.50 if l["outdir"] in "UD" else 0.32), 3)
class Reader:
    def __init__(s, p): s.p = p; s.c = None; s.i = -1; s.f = None; s.all = None
    def get(s, idx):
        if s.all is not None: return s.all[min(idx, len(s.all) - 1)]
        if s.c is None or idx < s.i: s.c = av.open(s.p); s.it = s.c.decode(video=0); s.i = -1
        while s.i < idx:
            try: s.f = next(s.it).to_ndarray(format="rgb24"); s.i += 1
            except StopIteration: break
        return s.f
    def preload(s): s.all = [f.to_ndarray(format="rgb24") for f in av.open(s.p).decode(video=0)]
R = {}; LOG = []
def raw_of(l, t):
    j = min(max(int(np.floor((t - l["t0"]) * FPS + 1e-6)), 0), l["n"] - 1)
    idx = int(np.floor(l["st"][j] * l["fs"] + 0.5 + 1e-6));   # round half up (no banker's rounding -> no alternating repeats) idx = min(max(idx, 0), l["nsrc"] - 1)
    if l["id"] not in R:
        R[l["id"]] = Reader(l["path"])
        if l["s1"] < l["s0"]: R[l["id"]].preload()
    LOG.append((l["id"], idx)); return R[l["id"]].get(idx)
def zoom_of(l, t):
    z = 1.0; u = (t - l["t0"]) / max(l["t1"] - l["t0"], 1e-6)
    if "push" in l: z *= l["push"][0] + (l["push"][1] - l["push"][0]) * eio(u)
    if l["id"] == "02": z *= 1 + 0.06 * eio((t - 6.85) / 0.25)            # motivated push into the main door ...
    if l["id"] == "03": z *= 1 + 0.05 * (1 - eo3((t - l["t0"]) / 0.30))     # ... landing inside on the band entry
    return z
def geom(l, t, cy=None):
    """affine (in 1080 output coords) applied to the frame: zoom about zc (or focus) then optional static reframe."""
    z = zoom_of(l, t); cx, cyy = l.get("zc", (540, 960 if cy is None else cy))
    M = np.array([[z, 0, (1 - z) * cx], [0, z, (1 - z) * cyy], [0, 0, 1]], np.float64)
    if "ref" in l:
        s, ax, ay = l["ref"]; M = M @ np.array([[s, 0, (1 - s) * ax], [0, s, (1 - s) * ay], [0, 0, 1]])
    return M
def warp(im, l, M):
    sc = l["sc"]; M = M @ np.diag([1 / sc, 1 / sc, 1]); f = M[0, 0]
    if np.allclose(M[:2], [[1, 0, 0], [0, 1, 0]]): out = im
    elif abs(M[0, 1]) < 1e-9 and abs(f - 0.5) < 1e-9 and abs(M[0, 2]) < 1e-9 and abs(M[1, 2]) < 1e-9: out = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_AREA)
    else:
        if f < 0.8: im = cv2.GaussianBlur(im, (0, 0), 0.45 * (1 / f - 1))      # anti-alias before downscaling 4K
        out = cv2.warpAffine(im, M[:2].astype(np.float32), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return out
def graded(l, im8):
    g = gain(l["clip"]); return (im8.astype(np.float32) / 255) if g is None else grade(im8, g, toe(l["clip"]), vib(l["clip"]))
def panel(canvas, l, t):
    y0, h, w = l["panel"]; fy = l["focus"]
    if "expand" in l:                                   # panel grows to full screen; its crop window grows with it (no scaling, no stretch)
        e = float(eio((t - l["expand"][0]) / (l["expand"][1] - l["expand"][0])))
        y0 = y0 * (1 - e); h = h + (1920 - h) * e; fy = fy * (1 - e) + 960 * e
    h = int(round(h)); y0 = int(round(y0))
    im = graded(l, warp(raw_of(l, t), l, geom(l, t, fy)))
    pin = eo3((t - l["tin"]) / 0.38); pout = eio((t - l["tout"]) / (0.50 if l["outdir"] in "UD" else 0.32))
    d = l["pan"]; o = l["outdir"]
    dx = {"L": -1080, "R": 1080}.get(d, 0) * (1 - pin) + {"L": -1080, "R": 1080}.get(o, 0) * pout
    dy = {"T": -h, "B": h}.get(d, 0) * (1 - pin) + {"U": -(y0 + h), "D": 1920 - y0}.get(o, 0) * pout
    par = 0.22
    cy = int(round(fy - h / 2 - par * dy)); cx = int(round(-par * dx)); cy = min(max(cy, 0), 1920 - h)
    src = im[cy:cy + h]
    if cx: src = np.roll(src, cx, axis=1)
    X0, Y0 = int(round(dx)), int(round(y0 + dy)); xa, xb = max(X0, 0), min(X0 + w, 1080); ya, yb = max(Y0, 0), min(Y0 + h, 1920)
    if xb <= xa or yb <= ya: return
    if (0 < pin < 1) or (0 < pout < 1):
        sh = np.zeros((1920, 1080), np.float32); sh[ya:yb, xa:xb] = 1; sh = cv2.GaussianBlur(sh, (0, 0), 22) * 0.38
        canvas *= (1 - sh)[..., None]
    canvas[ya:yb, xa:xb] = src[ya - Y0:yb - Y0, xa - X0:xb - X0]
def overlay(canvas, k):
    p = f"{W}/ovh/o_{k:03d}.png" if k < 120 else f"{W}/ov/o_{k:04d}.png"
    if not os.path.exists(p): return canvas
    o = cv2.imread(p, cv2.IMREAD_UNCHANGED); a = o[..., 3:4].astype(np.float32) / 255
    return canvas * (1 - a) + (o[..., 2::-1].astype(np.float32) / 255) * a
def render(k, ov=True):
    t = (k + 0.5) / FPS; canvas = np.zeros((1920, 1080, 3), np.float32)
    for l in LAYERS:
        if not (l["t0"] <= t < l["t1"]): continue
        if "panel" in l: panel(canvas, l, t)
        else: canvas[:] = graded(l, warp(raw_of(l, t), l, geom(l, t)))
    return overlay(canvas, k) if ov else canvas
if __name__ == "__main__":
    if sys.argv[1] == "--stills":
        ts = [float(x) for x in sys.argv[2].split(",")]; od = sys.argv[3]; os.makedirs(od, exist_ok=True)
        for tt in ts:
            R.clear(); k = int(round(tt * FPS)); cv2.imwrite(f"{od}/s_{tt:05.2f}.png", (np.clip(render(k, "--noov" not in sys.argv), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8))
        sys.exit()
    out, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-profile:v", "high",
        "-g", "30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", out], stdin=subprocess.PIPE)
    fr = []
    for k in range(f0, f1):
        LOG.clear(); enc.stdin.write((np.clip(render(k), 0, 1) * 255 + .5).astype(np.uint8).tobytes()); fr.append([k, list(LOG)])
    enc.stdin.close(); enc.wait()
    if len(sys.argv) > 4: json.dump(fr, open(sys.argv[4], "w"))
