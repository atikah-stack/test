"""Render excerpts of the V2 timeline as motion-preview MP4s (real footage, real speed ramps). Not a full render."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import json, os, subprocess, numpy as np
from build import *
from events import all_events
import audio as AU

OUT = "/home/user/test/standard-ht-zuurenawati-v2/preview"
os.makedirs(OUT, exist_ok=True)

class Drone:
    """sequential decoder for the drone clip (30 fps, 240 frames); frame chosen by PTS"""
    def __init__(s, path):
        s.pts = [float(x.strip().rstrip(",")) for x in open(S + "/drone_pts.txt") if x.strip()]
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-fps_mode", "passthrough", "-vf",
                                "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24", "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        s.i = -1; s.fr = None
    LAST = 238   # frame 239 of the delivered clip is pure black (luma 0) -> never shown; frames 0-238 = 239 frames = 7.967 s at 30 fps
    def get(s, td):
        j = max(0, min(s.LAST, int(round(td * 30))))   # drone is 30 fps CFR: one drone frame per output frame, none skipped or repeated
        while s.i < j:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.i += 1
        return s.fr, j

class Outro:
    """supplied outro, decoded once in order; frame j of 100 (24 fps). Pixels untouched (no grade, resize or blend)."""
    def __init__(s, path, n):
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-fps_mode", "passthrough", "-vf",
                                "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24", "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        s.i = -1; s.fr = None; s.n = n
    def get(s, j):
        j = max(0, min(s.n - 1, j))
        while s.i < j:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.i += 1
        return s.fr, s.i

def tour_start(track):
    return [a for a, b, s in track if s.get("kind") == "travel"][0]

def full_mix(opt, ending, teaser, track, dur, dial, path):
    d = AU.dialogue(dial, dur)
    if opt == "dial": m = None
    else:
        tt = tour_start(track)
        m, _ = AU.music(opt, dur, tt, AU.keys_for(tt, dur, tt))
    js = AU.master(path, d, m, dur)
    json.dump(dict(opt=opt, ending=ending, teaser=teaser, loudnorm=js, music=AU.INFO.get(opt)), open(path + ".json", "w"))

def render_range(a, b, name, ending="A", teaser=False, style="s1", mix="M2", safe=False, ev_filter=None, extra_ev=None, crf="18", hud=False, names=None, broll=False, outdir=None, preset="medium"):
    segs, dial, tp, track, dur, ev = all_events(ending, teaser, style)
    if ev_filter: ev = [e for e in ev if ev_filter(e)]
    if extra_ev: ev = ev + extra_ev
    b = min(b, dur); k0, k1 = int(round(a * FPS)), int(round(b * FPS))
    sub = []
    for e in ev:
        if e["t1"] < a or e["t0"] > b: continue
        e2 = dict(e); e2["t0"] = e["t0"] - a; e2["t1"] = e["t1"] - a; sub.append(e2)
    if safe: sub.append(dict(type="safe", t0=0, t1=b - a))
    od, idx = render_overlay(sub, b - a, name) if sub else (None, {})
    src = Source(); tmpv = f"{S}/tmp2_{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p",
                            "-c:v", "libx264", "-preset", preset, "-crf", crf, "-profile:v", "high", "-x264-params", "keyint=60:min-keyint=30",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", tmpv], stdin=subprocess.PIPE)
    log = []
    from plan import broll_window, DRONE, BROLL_DISSOLVE
    bw = broll_window(teaser) if broll else None
    drone = Drone(DRONE) if broll else None
    from plan import OUTRO, OUTRO_FRAMES, OUTRO_FPS
    outro = None
    def frame_of(s, t0, t1, tau, t):
        nonlocal outro
        if s.get("kind") == "outro":
            if outro is None: outro = Outro(OUTRO, OUTRO_FRAMES)
            fr, j = outro.get(int(tau * OUTRO_FPS + 1e-6))
            return -1.0 - j, 1.0, 1, fr.astype(np.float32)
        E, sp = seg_pos(s, tau)
        raw, nb = fetch(src, E, sp, s.get("blur", True))
        g = s["gradeE"](E) if "gradeE" in s else s.get("grade", 1.0)
        f = grade(raw, g)
        z = kf(s.get("zoom", []), tau, (1.0, .5, .5)); f = zoom_frame(f, *z)
        if s.get("dim"): f = f * kf(s["dim"], tau, 1.0)
        if s.get("fade_out"):
            te = t1 - t
            if te < s["fade_out"]: f = f * max(0.0, te / s["fade_out"]) ** 1.5
        return E, sp, nb, f
    for k in range(k0, k1):
        t = k / FPS
        for i, (t0, t1, s) in enumerate(track):
            if t < t1 - 1e-9: break
        E, sp, nb, f = frame_of(s, t0, t1, t - t0, t)
        if s.get("xfade") and t - t0 < s["xfade"]:      # cross-dissolve: previous segment keeps running underneath
            pa, pb, ps = track[i - 1]
            fp = frame_of(ps, pa, 1e9, t - pa, t)[-1]
            w = (t - t0) / s["xfade"]; w = w * w * (3 - 2 * w); f = fp * (1 - w) + f * w
        dj = None
        if bw and bw[0] <= t < bw[1]:
            td = t - bw[0]; dfr, dj = drone.get(td)
            dg = grade(dfr, 0.0)                               # same natural exterior grade as the presenter shot
            w = min(1.0, td / BROLL_DISSOLVE); w = w * w * (3 - 2 * w)
            f = f * (1 - w) + dg * w
        if od: f = composite(f, od, idx, k - k0)
        if s.get("kind") == "outro" and t - t0 >= s.get("xfade", 0): f = outro.fr.astype(np.float32)   # outro exactly as delivered once the dissolve is over
        if hud:   # preview-only readout below the safe zone: source time and playback speed
            txt = f"src {E:6.2f}s   speed {sp:4.2f}x"; f = np.ascontiguousarray(np.clip(f + 0.5, 0, 255).astype(np.uint8))
            cv2.putText(f, txt, (96, 1760), cv2.FONT_HERSHEY_SIMPLEX, 1.25, (0, 0, 0), 7, cv2.LINE_AA)
            cv2.putText(f, txt, (96, 1760), cv2.FONT_HERSHEY_SIMPLEX, 1.25, (255, 213, 74) if sp > 1.05 else (255, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(f, s["tag"][:34], (96, 1815), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 6, cv2.LINE_AA)
            cv2.putText(f, s["tag"][:34], (96, 1815), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
        enc.stdin.write(np.clip(f + 0.5, 0, 255).astype(np.uint8).tobytes())
        log.append(dict(k=k, t=round(t, 3), E=round(E, 3), v=round(sp, 3), blend=nb, seg=s["tag"], drone=dj))
    enc.stdin.close(); enc.wait()
    json.dump(log, open(f"{S}/log2_{name}.json", "w"))
    outs = []
    for mx in (mix if isinstance(mix, (list, tuple)) else [mix]):
        op = f"{outdir or OUT}/{(names or {}).get(mx, name)}.mp4"
        if mx is None:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-c:v", "copy", "-movflags", "+faststart", op], check=True)
        else:
            mixp = f"{S}/mix2_{ending}{'T' if teaser else ''}_{mx}.wav"
            if not os.path.exists(mixp): full_mix(mx, ending, teaser, track, dur, dial, mixp)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", mixp, "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "afade=t=in:d=0.06,afade=t=out:st=%.3f:d=0.3" % max(0, b - a - 0.3),
                            "-movflags", "+faststart", op], check=True)
        outs.append(op)
    os.remove(tmpv)
    print(name, f"{a:.2f}-{b:.2f}", "frames", k1 - k0, "->", outs, flush=True)
    return outs

if __name__ == "__main__":
    a, b, name = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    render_range(a, b, name)
