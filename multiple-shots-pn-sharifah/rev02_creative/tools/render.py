"""Revision 02 renderer. usage: render.py OUT.mp4 F0 F1  |  render.py --stills t1,t2,... OUTDIR"""
import sys, os, glob, subprocess, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, av
from tl import LAYERS, FPS, NF, FPS_SRC, gain, toe, eo3, eio, srcmap
from gr import grade
W = os.path.dirname(os.path.abspath(__file__)); MZ = W + "/mz"
for l in LAYERS:
    l["st"], _ = srcmap(l); l["n"] = len(l["st"]); l["fs"] = FPS_SRC.get(l["clip"], 60)
    if "tout" in l: l["t1"] = round(l["tout"] + (0.55 if l["outdir"] in "UD" else 0.32), 3)
class Reader:
    def __init__(s, clip): s.clip = clip; s.c = None; s.i = -1; s.f = None; s.all = None
    def get(s, idx):
        if s.all is not None: return s.all[min(idx, len(s.all) - 1)]
        if s.c is None or idx < s.i: s.c = av.open(f"{MZ}/{s.clip}.mp4"); s.it = s.c.decode(video=0); s.i = -1
        while s.i < idx:
            try: s.f = next(s.it).to_ndarray(format="rgb24"); s.i += 1
            except StopIteration: break
        return s.f
    def preload(s): s.all = [f.to_ndarray(format="rgb24") for f in av.open(f"{MZ}/{s.clip}.mp4").decode(video=0)]
R = {}
def frame_of(l, t):
    j = min(max(int(np.floor((t - l["t0"]) * FPS + 1e-6)), 0), l["n"] - 1)  # local output frame index
    s = l["st"][j]; idx = int(round(s * l["fs"]))
    key = l["id"]
    if key not in R:
        R[key] = Reader(l["clip"])
        if l["s1"] < l["s0"]: R[key].preload()
    im = R[key].get(idx)
    g = gain(l["clip"]); return (im.astype(np.float32) / 255) if g is None else grade(im, g, toe(l["clip"]))
def zoom_of(l, t):
    z = 1.0; u = (t - l["t0"]) / max(l["t1"] - l["t0"], 1e-6)
    if "push" in l: z *= l["push"][0] + (l["push"][1] - l["push"][0]) * eio(u)
    if l["id"] == "02": z *= 1 + 0.05 * eio((t - 6.80) / 0.20)          # motivated push into the door ...
    if l["id"] == "03": z *= 1 + 0.05 * (1 - eo3((t - 7.00) / 0.30))      # ... continuing through the cut into the living room
    return z
def warp_full(im, l, t):
    z = zoom_of(l, t); M = np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 960]])
    if "ref" in l:  # static reframe (scale about anchor) to minimise the vehicle at bottom-left
        s, ax, ay = l["ref"]; Rm = np.float32([[s, 0, (1 - s) * ax], [0, s, (1 - s) * ay], [0, 0, 1]]); M = (np.vstack([M, [0, 0, 1]]) @ Rm)[:2]
    if np.allclose(M, [[1, 0, 0], [0, 1, 0]]): return im
    return cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def panel(canvas, im, l, t):
    y0, h, w = l["panel"]; z = zoom_of(l, t)
    fy = l["focus"]; M = np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * fy]])
    if z != 1: im = cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    pin = eo3((t - l["tin"]) / 0.38); pout = eio((t - l["tout"]) / (0.55 if l["outdir"] in "UD" else 0.32))
    d = l["pan"]; o = l["outdir"]
    dx = {"L": -1080, "R": 1080}.get(d, 0) * (1 - pin) + {"L": -1080, "R": 1080}.get(o, 0) * pout
    dy = {"T": -h, "B": h}.get(d, 0) * (1 - pin) + {"U": -(y0 + h), "D": 1920 - y0}.get(o, 0) * pout
    par = 0.22  # content lags the panel slightly: subtle parallax
    cy = int(round(fy - h / 2 - par * dy)); cx = int(round(-par * dx))
    src = im[max(cy, 0):max(cy, 0) + h]
    if src.shape[0] < h: src = np.pad(src, ((0, h - src.shape[0]), (0, 0), (0, 0)), mode="edge")
    if cx: src = np.roll(src, cx, axis=1)
    X0, Y0 = int(round(dx)), int(round(y0 + dy)); xa, xb = max(X0, 0), min(X0 + w, 1080); ya, yb = max(Y0, 0), min(Y0 + h, 1920)
    if xb <= xa or yb <= ya: return
    moving = (0 < pin < 1) or (0 < pout < 1)
    if moving:  # soft shadow ahead of the moving panel edge (depth, not a border)
        sh = np.zeros((1920, 1080), np.float32); sh[ya:yb, xa:xb] = 1; sh = cv2.GaussianBlur(sh, (0, 0), 22) * 0.38
        canvas *= (1 - sh)[..., None]
    canvas[ya:yb, xa:xb] = src[ya - Y0:yb - Y0, xa - X0:xb - X0]
OV = {}
def overlay(canvas, k):
    p = f"{W}/ov/o_{k:04d}.png"
    if k < 120: p = f"/tmp/claude-0/s/472480194831/scratchpad/engR1/ov/o_{k:03d}.png"
    if not os.path.exists(p): return canvas
    o = cv2.imread(p, cv2.IMREAD_UNCHANGED); a = o[..., 3:4].astype(np.float32) / 255
    return canvas * (1 - a) + (o[..., 2::-1].astype(np.float32) / 255) * a
def render(k, ov=True):
    t = (k + 0.5) / FPS; canvas = np.zeros((1920, 1080, 3), np.float32)
    for l in LAYERS:
        if not (l["t0"] <= t < l["t1"]): continue
        im = frame_of(l, t)
        if "panel" in l: panel(canvas, im, l, t)
        else: canvas[:] = warp_full(im, l, t)
    return overlay(canvas, k) if ov else canvas
if __name__ == "__main__":
    if sys.argv[1] == "--stills":
        ts = [float(x) for x in sys.argv[2].split(",")]; od = sys.argv[3]; os.makedirs(od, exist_ok=True)
        for tt in ts:
            R.clear(); k = int(tt * FPS); cv2.imwrite(f"{od}/s_{tt:05.2f}.png", (np.clip(render(k, "--noov" not in sys.argv), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8))
        sys.exit()
    out, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-profile:v", "high",
        "-g", "30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", out], stdin=subprocess.PIPE)
    for k in range(f0, f1):
        enc.stdin.write((np.clip(render(k), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait()
