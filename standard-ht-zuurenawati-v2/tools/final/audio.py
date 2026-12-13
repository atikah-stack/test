"""V2 audio: original presenter dialogue (1.0x, no cloning) + 3 licensed music options. No additional SFX before approval."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import subprocess, numpy as np, json, os, re
S = "/tmp/claude-0/s/472480194831/scratchpad"
SR = 48000
SRC = S + "/v2b/src.mov"
# opt: (file, musical event to land on the tour start (s) or None, title, genre, BPM, loop (P, D0) for extension)
MUSIC = {"M1": (S + "/music_dl/Werq.mp3", 93.14, "Werq", "Upbeat Lifestyle", 125, (150.0, 46.08)),
         "M2": (S + "/music_dl/Chill_Wave.mp3", 152.72, "Chill Wave", "Chill House", 100, (200.6, 38.4)),
         "M3": (S + "/music_dl/Inspired.mp3", None, "Inspired", "Modern Architectural", 117.5, None)}

def load(path, ss=0.0, t=None, ch=1, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}"] + (["-t", f"{t:.4f}"] if t else []) + ["-i", path, "-vn"]
    if af: cmd += ["-af", af]
    cmd += ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.float32)
    return a.reshape(-1, ch) if ch > 1 else a

# light dialogue treatment: rumble HPF, gentle NR, small mud cut, small presence lift
VOICE_AF = "highpass=f=85,afftdn=nr=6:nf=-48:tn=1,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,equalizer=f=9000:t=h:w=0.7:g=1"
_voice = None
def voice():
    global _voice
    if _voice is None: _voice = load(SRC, 0, 23.0, 1, VOICE_AF)
    return _voice

def dialogue(pieces, dur, xf=0.012):
    """pieces: (out_t, src_a, src_b); short equal-power fades at every edit"""
    v = voice(); out = np.zeros(int(dur * SR) + SR, np.float32); n = int(xf * SR)
    for (t, a, b) in pieces:
        seg = v[int(a * SR):int(b * SR)].copy()
        fade = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
        seg[:n] *= fade; seg[-n:] *= fade[::-1]
        i = int(t * SR); out[i:i + len(seg)] += seg
    return out[:int(dur * SR)]

def env_from_keys(keys, dur):
    tt = np.arange(int(dur * SR)) / SR
    ks = sorted(keys)
    return (10 ** (np.interp(tt, [k[0] for k in ks], [k[1] for k in ks]) / 20)).astype(np.float32)

INFO = {}
def extended(opt):
    """track with one musical phrase repeated (x[:P] + x[P-D:]); D refined by waveform correlation; 30 ms crossfade"""
    path, _, _, _, _, loop = MUSIC[opt]
    full = load(path, 0.0, None, 2)
    if not loop: INFO[opt] = dict(length=len(full) / SR); return full
    P0, D0s = loop; mono = full.mean(1); P = int(P0 * SR); D0 = int(D0s * SR); w = int(1.5 * SR); a = mono[P:P + w]; best = (-2, D0)
    for D in range(D0 - 480, D0 + 481, 4):
        b = mono[P - D:P - D + w]; c = float(np.dot(a, b) / np.sqrt(np.dot(a, a) * np.dot(b, b) + 1e-12)); best = max(best, (c, D))
    D = best[1]; xf = int(0.03 * SR); r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    ext = np.concatenate([full[:P - xf], full[P - xf:P] * (1 - r) + full[P - D - xf:P - D] * r, full[P - D:]])
    INFO[opt] = dict(P=P0, D=round(D / SR, 4), corr=round(best[0], 4), length=round(len(ext) / SR, 2), orig=round(len(full) / SR, 2))
    return ext

def music(opt, dur, t_tour, keys):
    """music bed; the track's own section change lands on the start of the house tour"""
    ext = extended(opt); ev = MUSIC[opt][1]
    start = (ev - t_tour) if ev is not None else 0.0
    i0 = int(start * SR); m = ext[i0:i0 + int(dur * SR)]
    if len(m) < int(dur * SR): raise SystemExit(f"music {opt} too short: {len(m)/SR:.1f} < {dur:.1f}")
    INFO[opt]["start"] = round(start, 2); INFO[opt]["end_in_track"] = round(start + dur, 2)
    return m * env_from_keys(keys, dur)[:, None], start

def keys_for(t_tour, dur, t_speech_end):
    """music under dialogue -22 dB, opens up to -9 dB on the tour, fades with the picture"""
    return [(0, -22), (t_speech_end - 0.3, -22), (t_tour + 0.4, -9), (dur - 3.0, -9), (dur - 0.3, -40), (dur, -60)]

def master(path, dial=None, mus=None, dur=None, lufs=-14.0, tp=-1.5):
    n = int(dur * SR); mix = np.zeros((n, 2), np.float32)
    if dial is not None: mix += np.repeat(dial[:n, None], 2, 1)
    if mus is not None: mix += mus[:n]
    raw = path + ".raw.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", raw], input=mix.tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", f"loudnorm=I={lufs}:TP={tp}:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    js = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
    af = (f"loudnorm=I={lufs}:TP={tp}:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
          f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample={SR}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-t", f"{dur:.4f}", path], check=True)
    os.remove(raw)
    return js

if __name__ == "__main__":
    for o in MUSIC: extended(o)
    print(INFO)
