import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
import json, subprocess, os, numpy as np, cv2, math
from src import Source, PTS, idx_of_E, R_of_E, S
FPS = 30
W, H = 1080, 1920
ENG = S + "/eng"

# ---------------- speed pieces ----------------
# segment: dict(R0=start real-time sec, pieces=[(len_R, v0, v1), ...], grade=0..1 or (g0,g1), zoom=[(t,z,cx,cy)...] local times)
def piece_T(L, v0, v1): return 2.0 * L / (v0 + v1)
def seg_dur(seg): return sum(piece_T(*p) for p in seg["pieces"])
def seg_pos(seg, tau):
    """returns (R, speed) at local output time tau"""
    R = seg["R0"]
    for (L, v0, v1) in seg["pieces"]:
        T = piece_T(L, v0, v1)
        if tau <= T + 1e-9:
            x = max(0.0, tau / T)
            e = 3 * x * x - 2 * x ** 3
            return R + T * (v0 * x + (v1 - v0) * (x ** 3 - x ** 4 / 2)), v0 + (v1 - v0) * e
        R += L; tau -= T
    L, v0, v1 = seg["pieces"][-1]
    return R + v1 * max(0.0, tau), v1      # extrapolate past the end (used by cross-dissolves)

def build_track(segs):
    t = 0.0; out = []
    for s in segs:
        d = seg_dur(s); out.append((t, t + d, s)); t += d
    return out, t

def eased(a, b, x):
    x = min(1, max(0, x)); e = 3 * x * x - 2 * x ** 3; return a + (b - a) * e

def kf(keys, t, default):
    """keys: list of (t, value) ; smoothstep between keys"""
    if not keys: return default
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            x = (t - t0) / max(1e-6, t1 - t0)
            if isinstance(v0, (tuple, list)): return tuple(eased(a, b, x) for a, b in zip(v0, v1))
            return eased(v0, v1, x)
    return keys[-1][1]

# ---------------- grade ----------------
def curve_lut(pts):
    xs, ys = zip(*pts); x = np.arange(256) / 255.0
    y = np.interp(x, xs, ys)
    y = np.convolve(np.pad(y, 6, mode="edge"), np.ones(13) / 13, mode="valid")  # smooth knees
    return np.clip(y * 255, 0, 255).astype(np.float32)
LUT_EXT = curve_lut([(0, 0), (.18, .215), (.5, .55), (.85, .88), (1, .985)])
LUT_INT = curve_lut([(0, 0), (.2, .225), (.5, .56), (.85, .9), (1, .985)])
GAIN_EXT = np.array([1.022, 1.0, 0.962], np.float32); GAIN_INT = np.array([1.0, 1.0, 1.0], np.float32)
SAT_EXT, SAT_INT = 1.07, 1.12
def grade(fr, w, on=True):
    f = fr.astype(np.float32)
    if not on: return f
    g = GAIN_EXT * (1 - w) + GAIN_INT * w
    f = np.clip(f * g, 0, 255)
    lut = LUT_EXT * (1 - w) + LUT_INT * w
    fi = f.astype(np.uint8)
    f = lut[fi]
    Y = f[..., 0:1] * .2126 + f[..., 1:2] * .7152 + f[..., 2:3] * .0722
    s = SAT_EXT * (1 - w) + SAT_INT * w
    return np.clip(Y + s * (f - Y), 0, 255)

# ---------------- frame fetch with real-frame motion blur ----------------
def fetch(src, R, speed, blur=True):
    fi = R * 25.0
    i = int(round(fi)); i = max(0, min(len(PTS) - 1, i))
    step = abs(speed) * 25.0 / FPS          # source frames per output frame
    span = step * 0.5 if blur else 0         # 180-degree shutter
    if span < 1.2: return src.get(i).astype(np.float32), 1
    n = min(8, int(round(span)) + 1)
    idxs = sorted(set(max(0, min(len(PTS) - 1, int(round(fi - span + k * span / (n - 1))))) for k in range(n)))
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
    od = f"{S}/ov_{name}"
    ev = f"{od}.json"; json.dump(events, open(ev, "w"), ensure_ascii=False)
    subprocess.run(["rm", "-rf", od]); r = subprocess.run(["node", ENG + "/render.js", ev, od, str(dur), str(FPS)], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-500:])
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

# ---------------- main video render ----------------
def render_video(track_segs, out_path, events=None, audio=None, name="clip", label=None, grade_on=True, blur=True, log=None, split_label=None):
    track, dur = build_track(track_segs)
    n = int(round(dur * FPS))
    od, idx = (None, {})
    if events: od, idx = render_overlay(events, dur, name)
    src = Source()
    tmpv = f"{S}/tmp_{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            "-color_range", "tv", "-movflags", "+faststart", tmpv], stdin=subprocess.PIPE)
    used = []
    for k in range(n):
        t = k / FPS
        for (t0, t1, s) in track:
            if t < t1 - 1e-9: break
        tau = t - t0
        R, sp = seg_pos(s, tau)
        f, nb = fetch(src, R, sp, blur and s.get("blur", True))
        g = s["gradeR"](R) if "gradeR" in s else s.get("grade", 1.0)
        f = grade(f, g, grade_on and s.get("grade_on", True))
        z = kf(s.get("zoom", []), tau, (1.0, .5, .5))
        if isinstance(z, (int, float)): z = (z, .5, .5)
        f = zoom_frame(f, *z)
        if s.get("fade_out"):
            fo = s["fade_out"]; t_end = t1 - t
            if t_end < fo: f = f * max(0.0, t_end / fo) ** 1.5
        if s.get("dim"): f = f * kf(s["dim"], tau, 1.0)
        if split_label: f = split_label(f, k, t)
        if od: f = composite(f, od, idx, k)
        enc.stdin.write(np.clip(f + 0.5, 0, 255).astype(np.uint8).tobytes())
        used.append((k, round(t, 3), round(R, 3), round(sp, 3), nb))
    enc.stdin.close(); enc.wait()
    if log: json.dump(used, open(log, "w"))
    if audio:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", out_path], check=True)
        os.remove(tmpv)
    else:
        os.replace(tmpv, out_path)
    return dur
