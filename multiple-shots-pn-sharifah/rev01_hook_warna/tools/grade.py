"""Revision 01 hook grade: global natural lift + soft tracked facade mask. Usage: grade.py CLIP START_FRAME VERSION OUT.mp4 [--noov] [--stats stats.json]"""
import sys, json, subprocess, glob, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); import cv2, av
W = "/tmp/claude-0/s/472480194831/scratchpad/engR1"; D = "/tmp/claude-0/s/472480194831/scratchpad/shf_dl/drone"
clip, f0, ver, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; NOOV = "--noov" in sys.argv
N = 120
POLY = {"C6A86F1B": [(90,850),(300,700),(430,690),(560,630),(720,760),(960,860),(975,1225),(70,1225)],
        "88972FAB": [(0,830),(120,770),(500,755),(900,755),(1000,775),(1080,815),(1080,1265),(900,1245),(500,1205),(0,1160)]}[clip]
P = {  # gain = global exposure (linear), fx = extra facade gain on dark pixels, toe = shadow/mid lift, vib = vibrance
 "A": dict(gain=1.60, fx=2.30, toe=0.45, vib=0.14, sc=0.00, warm=0.000, vig=0.00, sky=0.0),
 "B": dict(gain=1.50, fx=2.10, toe=0.34, vib=0.18, sc=0.10, warm=0.014, vig=0.06, sky=1.0),
 "O": None}[ver]
import os
if P and os.environ.get("GP"): P.update(json.loads(os.environ["GP"]))
STILL=int(sys.argv[sys.argv.index("--still")+1]) if "--still" in sys.argv else None
# ---- decode the 120 source frames (25 fps source, 1.20x -> 1 source frame per output frame at 30 fps)
c = av.open(glob.glob(f"{D}/copy_{clip}*.mov")[0]); fr = []
for i, f in enumerate(c.decode(video=0)):
    if i >= f0: fr.append(f.to_ndarray(format="rgb24"))
    if len(fr) == N: break
assert len(fr) == N, len(fr)
H, Wd = fr[0].shape[:2]
# ---- track the facade polygon: chained similarity transform from LK features inside the (dilated) mask, half resolution
m0 = np.zeros((H, Wd), np.uint8); cv2.fillPoly(m0, [np.array(POLY, np.int32)], 255)
A = np.eye(3); masks = []; prev = None
for k, im in enumerate(fr):
    g = cv2.cvtColor(cv2.resize(im, (Wd // 2, H // 2)), cv2.COLOR_RGB2GRAY)
    if prev is not None:
        sm = cv2.dilate(cv2.warpAffine(m0, A[:2], (Wd, H)), np.ones((61, 61), np.uint8))[::2, ::2]
        pts = cv2.goodFeaturesToTrack(prev, 500, 0.01, 7, mask=sm)
        nx, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, winSize=(25, 25), maxLevel=3)
        a, b = pts[st[:, 0] == 1] * 2, nx[st[:, 0] == 1] * 2
        M, _ = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=2.0)
        A = np.vstack([M, [0, 0, 1]]) @ A
    prev = g
    mk = cv2.warpAffine(m0, A[:2], (Wd, H)).astype(np.float32) / 255
    masks.append(cv2.GaussianBlur(mk, (0, 0), 38))
ss = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
yy, xx = np.mgrid[0:H, 0:Wd]; vig = 1 - ((((xx - Wd / 2) / (Wd / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2) ** 1.5
def grade(im, mk):
    x = im.astype(np.float32) / 255
    if P is None: return x
    lin = x ** 2.2; Y = lin @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # global exposure, fading out on bright pixels (protects sky / white walls)
    g = 1 + (P["gain"] - 1) * (1 - ss(0.28, 0.80, Y))
    # facade: extra exposure on the dark parts only (porch shadow, entrance, windows, dark trims) inside the soft tracked mask
    g *= 1 + (P["fx"] - 1) * mk * (1 - ss(0.04, 0.32, Y))
    Y2 = Y * g
    k = 0.72; Y3 = np.where(Y2 > k, k + (1 - k) * np.tanh((Y2 - k) / (1 - k)), Y2)   # soft highlight shoulder
    lin = lin * (Y3 / np.maximum(Y, 1e-5))[..., None]
    d = np.clip(lin, 0, 1) ** (1 / 2.2)
    L = d @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    L2 = L + P["toe"] * L * (1 - L) ** 2                                  # lift shadows + mids, keep black and white points
    if P["sc"]: L2 = L2 + P["sc"] * (L2 - 0.5) * (1 - np.abs(2 * L2 - 1))  # gentle midtone S (cinematic)
    d = d * (L2 / np.maximum(L, 1e-5))[..., None]
    s = d.max(-1) - d.min(-1); mu = d.mean(-1, keepdims=True)
    d = mu + (d - mu) * (1 + P["vib"] * (1 - np.clip(s, 0, 1)))[..., None]  # vibrance (more on muted colours)
    if P["warm"]:
        w = (L2 ** 2)[..., None]; c_ = ((1 - L2) ** 2)[..., None]
        d = d + P["warm"] * w * np.array([1, 0.35, -0.8], np.float32) + P["warm"] * 0.6 * c_ * np.array([-0.4, 0.1, 0.6], np.float32)
    if P["sky"]:  # cinematic: slightly deeper, richer blue sky (bright bluish pixels only)
        wb = (ss(0.02, 0.10, x[..., 2] - np.maximum(x[..., 0], x[..., 1])) * ss(0.45, 0.70, L))[..., None] * P["sky"]
        mu = d.mean(-1, keepdims=True); d = d * (1 - 0.06 * wb); d = d + (d - mu) * 0.22 * wb
    if P["vig"]: d = d * (1 - P["vig"] * (1 - vig))[..., None]
    return np.clip(d, 0, 1)
ov = sorted(glob.glob(f"{W}/ov/o_*.png"))
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{Wd}x{H}", "-r", "30", "-i", "-",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-profile:v", "high",
    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
if STILL is not None:
    cv2.imwrite(out, (grade(fr[STILL], masks[STILL])[..., ::-1] * 255 + .5).astype(np.uint8)); cv2.imwrite(out.replace(".png","_mask.png"), (masks[STILL]*255).astype(np.uint8)); sys.exit()
st = []; LW = np.array([0.2126, 0.7152, 0.0722], np.float32)
for k in range(N):
    d = grade(fr[k], masks[k]); L = d @ LW; mk = masks[k] > 0.5
    sky = (fr[k][..., 2].astype(int) > fr[k][..., 0] + 15) & (fr[k].mean(-1) > 150)
    st.append(dict(f=k, facade=float(L[mk].mean() * 255), facade_p10=float(np.percentile(L[mk], 10) * 255), all=float(L.mean() * 255),
                   crush=float((L < 0.03).mean() * 100), clip=float((d.max(-1) > 0.995).mean() * 100), sky=float(L[sky].mean() * 255) if sky.any() else None,
                   sky_sat=float((d[sky].max(-1) - d[sky].min(-1)).mean()) if sky.any() else None))
    if not NOOV:
        o = cv2.imread(ov[k], cv2.IMREAD_UNCHANGED); a = o[..., 3:4].astype(np.float32) / 255; o = o[..., 2::-1].astype(np.float32) / 255
        d = d * (1 - a) + o * a
    enc.stdin.write((d * 255 + 0.5).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
if "--stats" in sys.argv: json.dump(st, open(sys.argv[sys.argv.index("--stats") + 1], "w"))
s = lambda key: [x[key] for x in st if x[key] is not None]
print(f"{clip} {ver}: facade mean {np.mean(s('facade')):.1f} (min {min(s('facade')):.1f} max {max(s('facade')):.1f}) p10 {np.mean(s('facade_p10')):.1f} | frame {np.mean(s('all')):.1f} | crush<3% {np.mean(s('crush')):.2f}% | clip {np.mean(s('clip')):.3f}% | sky {np.mean(s('sky')) if s('sky') else float('nan'):.1f} sat {np.mean(s('sky_sat')) if s('sky_sat') else float('nan'):.3f}")
