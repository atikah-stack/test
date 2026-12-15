"""Aziz Demam — render any excerpt of the master timeline (video + clean dialogue). No music, no SFX at this stage."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
import json, os, subprocess, numpy as np
from core import *
from events import all_events
from plan import KEEP

OUT = "/home/user/test/standard-ht-aziz-demam/preview2"
SR = 48000

def dialogue(path, dur):
    """Clean-cut presenter audio: original voice only, 12 ms equal-power crossfade at each edit, light denoise/EQ, -14 LUFS."""
    if os.path.exists(path): return path
    raw = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", SRC["M"]["path"], "-t", "23", "-ac", "1", "-ar", str(SR),
                                        "-af", "highpass=f=80,afftdn=nr=10:nf=-42:tn=1,equalizer=f=3200:t=q:w=1.2:g=2,equalizer=f=250:t=q:w=1.0:g=-1.5,acompressor=threshold=-22dB:ratio=2:attack=8:release=120:makeup=1",
                                        "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    n = int(0.012 * SR); res = np.zeros(0, np.float32)
    for a, b in KEEP:
        x = raw[int(a * SR):int(b * SR)].copy()
        if len(res):
            t = np.linspace(0, np.pi / 2, n); res[-n:] = res[-n:] * np.cos(t) + x[:n] * np.sin(t); x = x[n:]
        res = np.concatenate([res, x])
    tail = raw[int(KEEP[-1][1] * SR):int((KEEP[-1][1] + 0.35) * SR)] * np.linspace(1, 0, int(0.35 * SR)) ** 2
    res = np.concatenate([res, tail])     # room tone after the last "jom!" fades over 0.35 s (raw audio ends at 22 s)
    full_ = np.zeros(int(dur * SR) + SR, np.float32); full_[:len(res)] = res
    tmp = path + ".raw.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", tmp], input=full_.tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-t", "20", "-af", "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    import re; js = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
    gain = -14.0 - float(js["input_i"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=2:release=40:level=disabled", "-t", f"{dur:.4f}", path], check=True)
    os.remove(tmp); return path

def render_range(a, b, name, out_dir=OUT, ev_filter=None, extra_ev=None, safe=False, crf="18", preset="medium", audio=True, video_only=False):
    segs, track, dur, ev = all_events()
    if ev_filter: ev = [e for e in ev if ev_filter(e)]
    if extra_ev: ev = ev + extra_ev
    b = min(b, dur); k0, k1 = int(round(a * FPS)), int(round(b * FPS))
    sub = []
    for e in ev:
        if e["t1"] < a or e["t0"] > b: continue
        e2 = dict(e); e2["t0"] = e["t0"] - a; e2["t1"] = e["t1"] - a; sub.append(e2)
    if safe: sub.append(dict(type="safe", t0=0, t1=b - a))
    od, idx = render_overlay(sub, b - a, name) if sub else (None, {})
    clips = {}
    tmpv = f"{S}/tmpA_{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", preset, "-crf", crf,
                            "-profile:v", "high", "-x264-params", "keyint=60:min-keyint=30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            "-color_range", "tv", "-movflags", "+faststart", tmpv], stdin=subprocess.PIPE)
    log = []
    for k in range(k0, k1):
        t = k / FPS
        for (t0, t1, s) in track:
            if t < t1 - 1e-9: break
        tau = t - t0
        R, sp = seg_pos(s, tau)
        c = clips.get(s["src"]) or clips.setdefault(s["src"], Clip(s["src"]))
        f = fetch(c, R, sp) if s.get("blur", True) else c.get(int(round(R * c.c["fps"]))).astype(np.float32)
        f = grade(f, SRC[s["src"]]["gain"])
        z = kf(s.get("zoom", []), tau, (1.0, .5, .5)); f = zoom_frame(f, *z)
        if s.get("fade_out"):
            te = t1 - t
            if te < s["fade_out"]: f = f * max(0.0, te / s["fade_out"]) ** 1.5
        if od: f = composite(f, od, idx, k - k0)
        enc.stdin.write(np.clip(f + 0.5, 0, 255).astype(np.uint8).tobytes())
        log.append(dict(k=k, t=round(t, 3), src=s["src"], R=round(R, 3), v=round(sp, 3), seg=s["tag"]))
    enc.stdin.close(); enc.wait()
    json.dump(log, open(f"{S}/logA_{name}.json", "w"))
    if video_only: return tmpv
    os.makedirs(out_dir, exist_ok=True); op = f"{out_dir}/{name}.mp4"
    if audio:
        mix = dialogue(f"{S}/azizA_dialog_v2_{dur:.2f}.wav", dur)   # same clean-cut audio as Preview 1, padded to the new duration
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", op], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-c", "copy", "-movflags", "+faststart", op], check=True)
    os.remove(tmpv)
    print(name, f"{a:.2f}-{b:.2f}", "frames", k1 - k0, "->", op)
    return op

if __name__ == "__main__":
    render_range(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
