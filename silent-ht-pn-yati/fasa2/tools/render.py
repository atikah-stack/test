"""Render any excerpt [a, b) of the output timeline (silent). Options: overlays, safe-zone guide, reflection crop, WB on/off."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import json, subprocess, numpy as np
from core import *
from plan import *
from events import events

# camera-reflection crop test: eased 1.00 -> Z -> 1.00 around REFL, anchored to the frame side away from the reflection
CROP = dict(z=1.08, cx=0.62, cy=0.5, a=56.0, b=58.65, rin=0.85, rout=0.5)   # master s: rises over the 1.0x turn (~0.85 s output), eases out into BA2 (~0.6 s)
def crop_at(m, cfg):
    a, b = cfg["a"], cfg["b"]
    if m <= a or m >= b: return 1.0
    u = min(1, (m - a) / cfg["rin"], (b - m) / cfg["rout"]); s = u * u * (3 - 2 * u)
    return 1 + (cfg["z"] - 1) * s

def push_at(m):
    a, b, z0, z1 = END_PUSH
    if m <= a: return 1.0
    u = min(1, (m - a) / (b - a)); return z0 + (z1 - z0) * (u * u * (3 - 2 * u))

def render(a, b, name, out_dir, overlays=True, safe=False, crop=False, wb=True, crf="17", ev_extra=None, log_name=None, silent_audio=True):
    b = min(b, TOTAL); k0, k1 = int(round(a * FPS)), int(round(b * FPS))
    sub = []
    if overlays:
        for e in events(safe) + (ev_extra or []):
            if e["t1"] < a or e["t0"] > b: continue
            e2 = dict(e); e2["t0"] = e["t0"] - a; e2["t1"] = e["t1"] - a; sub.append(e2)
    elif safe: sub.append(dict(type="safe", t0=0, t1=b - a))
    od, idx = render_overlay(sub, b - a, name) if sub else (None, {})
    src = Master(); tmpv = f"{S}/tmpY_{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", crf,
                            "-profile:v", "high", "-x264-params", "keyint=60:min-keyint=30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            "-color_range", "tv", "-r", str(FPS), tmpv], stdin=subprocess.PIPE)
    log = []
    for k in range(k0, k1):
        t = (k + 0.5) / FPS                       # sample at frame centre
        m = m_of_o(t); v = vmaster(m)
        f, used = fetch(src, m, v)
        gr, gb, ex = wb_gain(m)
        f = grade(f, gr, gb, wb, ex)
        z = push_at(m) * (crop_at(m, CROP) if crop else 1.0)
        f = zoom_frame(f, z, CROP["cx"] if crop and crop_at(m, CROP) > 1 else 0.5, 0.5)
        te = TOTAL - t
        if te < FADE_OUT: f = f * max(0.0, te / FADE_OUT) ** 1.6
        if od: f = composite(f, od, idx, k - k0)
        enc.stdin.write(np.clip(f + 0.5, 0, 255).astype(np.uint8).tobytes())
        log.append(dict(k=k, t=round(t, 4), m=round(m, 4), v=round(v, 4), n=len(used), i0=used[0], i1=used[-1], gr=round(gr, 4), gb=round(gb, 4), z=round(z, 4)))
    enc.stdin.close(); enc.wait()
    json.dump(log, open(f"{S}/yati/log_{log_name or name}.json", "w"))
    os.makedirs(out_dir, exist_ok=True); op = f"{out_dir}/{name}.mp4"
    if silent_audio:   # silent stereo track for platform compatibility (no music, no SFX)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", op], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-c", "copy", "-movflags", "+faststart", op], check=True)
    os.remove(tmpv)
    print(name, f"{a:.2f}-{b:.2f}", "frames", k1 - k0, "decoded", src.decoded, "->", op, flush=True)
    return op

if __name__ == "__main__":
    a, b, name = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    render(a, b, name, sys.argv[4] if len(sys.argv) > 4 else S + "/yati/p2", safe="--safe" in sys.argv, crop="--crop" in sys.argv,
           wb="--nowb" not in sys.argv, overlays="--noov" not in sys.argv)
