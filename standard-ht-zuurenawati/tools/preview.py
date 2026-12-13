import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
import json, os, subprocess, numpy as np, cv2
from build import *
from events import all_events, sfx_events
from plan import SHIFT
import audio as AU

OUT = "/home/user/test/standard-ht-zuurenawati/preview"
os.makedirs(OUT, exist_ok=True)

def full_mix(variant, opt, track, dur, ev, dial, path):
    t_drop = [a for a, b, s in track if s.get("tag", "").startswith("Laluan → PORCH")][0]
    d = AU.dialogue(dial, dur)
    keys = [(0, -22), (25.6 + SHIFT, -21), (27.6 + SHIFT, -13), (t_drop, -9), (dur - 4.5, -9), (dur - 0.2, -40), (dur, -60)]
    if opt == "N": m, start = None, None       # no background music (dialogue + SFX only)
    else: m, start = AU.music(opt, dur, t_drop_out=t_drop if AU.MUSIC[opt][1] else None, keys=keys)
    sfx = np.zeros((int(dur * AU.SR), 2), np.float32)
    AU.add_sfx(sfx, sfx_events(track, ev, t_drop))
    js = AU.master(path, d, m, sfx, dur)
    return start, t_drop, js

def render_range(variant, a, b, name, opt="A", only_confirmed=True, split=False, safe=False, mixes=("A",), extra_ev=None, font="A", out_dir=None, ev_filter=None, crf="18", preset="medium", names=None, video_only=False):
    segs, dial, tp, track, dur, ev = all_events(variant, only_confirmed, font)
    if extra_ev: ev = ev + extra_ev
    if ev_filter: ev = [e for e in ev if ev_filter(e)]
    b = min(b, dur)
    k0, k1 = int(round(a * FPS)), int(round(b * FPS))
    # overlay for the excerpt (times shifted)
    sub = []
    for e in ev:
        if e["t1"] < a or e["t0"] > b: continue
        e2 = dict(e); e2["t0"] = e["t0"] - a; e2["t1"] = e["t1"] - a; sub.append(e2)
    if safe: sub.append(dict(type="safe", t0=0, t1=b - a))
    od, idx = render_overlay(sub, b - a, name) if sub else (None, {})
    src = Source()
    tmpv = f"{S}/tmp_{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p",
                            "-c:v", "libx264", "-preset", preset, "-crf", crf, "-profile:v", "high", "-x264-params", "keyint=60:min-keyint=30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            "-color_range", "tv", "-movflags", "+faststart", tmpv], stdin=subprocess.PIPE)
    log = []
    for k in range(k0, k1):
        t = k / FPS
        for (t0, t1, s) in track:
            if t < t1 - 1e-9: break
        tau = t - t0
        def frame_of(s, t0, t1, tau):
            R, sp = seg_pos(s, tau)
            raw, nb = fetch(src, R, sp, s.get("blur", True))
            g = s["gradeR"](R) if "gradeR" in s else s.get("grade", 1.0)
            z = kf(s.get("zoom", []), tau, (1.0, .5, .5))
            def post(f):
                f = zoom_frame(f, *z)
                if s.get("fade_out"):
                    te = t1 - (t0 + tau)
                    if te < s["fade_out"]: f = f * max(0.0, te / s["fade_out"]) ** 1.5
                if s.get("dim"): f = f * kf(s["dim"], tau, 1.0)
                return f
            return R, sp, nb, raw, post, post(grade(raw, g))
        R, sp, nb, raw, post, f = frame_of(s, t0, t1, tau)
        if s.get("xfade") and tau < s["xfade"]:       # cross-dissolve from the previous segment (which keeps running)
            ip = [i for i, x in enumerate(track) if x[2] is s][0]
            pa, pb, ps = track[ip - 1]
            fp = frame_of(ps, pa, 1e9, t - pa)[-1]
            w = tau / s["xfade"]; w = w * w * (3 - 2 * w)
            f = fp * (1 - w) + f * w
        if split:
            o = post(raw.copy()); xm = W // 2
            f[:, :xm] = o[:, :xm]; f[:, xm - 2:xm + 2] = 255
            from PIL import Image, ImageDraw, ImageFont
            im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
            fnt = ImageFont.truetype("/home/user/test/standard-ht-zuurenawati/assets/fonts/Poppins-SemiBold.ttf", 40)
            for txt, x in (("ASAL", 70), ("SELEPAS GRED", xm + 50)):
                dr.text((x, 1640), txt, font=fnt, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
            f = np.asarray(im).astype(np.float32)
        if od: f = composite(f, od, idx, k - k0)
        enc.stdin.write(np.clip(f + 0.5, 0, 255).astype(np.uint8).tobytes())
        log.append(dict(k=k, t=round(t, 3), R=round(R, 3), E=round(PTS[min(len(PTS) - 1, int(round(R * 25)))], 3), v=round(sp, 3), blend=nb, seg=s["tag"]))
    enc.stdin.close(); enc.wait()
    json.dump(log, open(f"{S}/log_{name}.json", "w"))
    if video_only: return tmpv
    outs = []
    for opt in mixes:
        mixp = f"{S}/mix_{variant}_{opt}_fix2.wav"
        if not os.path.exists(mixp): full_mix(variant, opt, track, dur, ev, dial, mixp)
        suffix = "" if len(mixes) == 1 else f"_muzik{opt}"
        op = f"{out_dir or OUT}/{name}{suffix}.mp4" if not names else f"{out_dir or OUT}/{names[opt]}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", mixp, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "afade=t=in:d=0.08,afade=t=out:st=%.3f:d=0.25" % max(0, b - a - 0.25),
                        "-movflags", "+faststart", op], check=True)
        outs.append(op)
    os.remove(tmpv)
    json.dump(log, open(f"{S}/log_{name}.json", "w"))
    print(name, f"{a:.2f}-{b:.2f}", "frames", k1 - k0, "->", outs)
    return outs

if __name__ == "__main__":
    a, b, name = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    render_range(sys.argv[4] if len(sys.argv) > 4 else "A", a, b, name)
