import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import subprocess, numpy as np, json, os, re
S = "/tmp/claude-0/s/472480194831/scratchpad"
SR = 48000
MUSIC = {"A": (S + "/music_dl/Chill_Wave.mp3", 152.72, "Chill Wave"),
         "B": (S + "/music_dl/Werq.mp3", 92.78, "Werq"),
         "C": (S + "/music_dl/Wallpaper.mp3", None, "Wallpaper")}

def load(path, ss=0.0, t=None, ch=1, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}"] + (["-t", f"{t:.4f}"] if t else []) + ["-i", path, "-vn"]
    if af: cmd += ["-af", af]
    cmd += ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.float32)
    return a.reshape(-1, ch) if ch > 1 else a

# Light dialogue treatment: rumble HPF, gentle broadband NR, small mud cut, small presence lift. No "restoration" claims.
VOICE_AF = "highpass=f=85,afftdn=nr=6:nf=-48:tn=1,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,equalizer=f=9000:t=h:w=0.7:g=1"
_voice = None
def voice():
    global _voice
    if _voice is None: _voice = load(S + "/src.mov", 0, 31.5, 1, VOICE_AF)
    return _voice

def dialogue(pieces, dur, xf=0.012):
    """pieces: list of (out_t, src_a, src_b). Short equal-power crossfades at every edit."""
    v = voice(); out = np.zeros(int(dur * SR) + SR, np.float32)
    n = int(xf * SR)
    for (t, a, b) in pieces:
        seg = v[int(a * SR):int(b * SR)].copy()
        fade = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
        seg[:n] *= fade; seg[-n:] *= fade[::-1]
        i = int(t * SR); out[i:i + len(seg)] += seg
    return out[:int(dur * SR)]

def env_from_keys(keys, dur):
    """keys: [(t, dB)], linear-in-dB interpolation"""
    tt = np.arange(int(dur * SR)) / SR
    ks = sorted(keys); xs = [k[0] for k in ks]; ys = [k[1] for k in ks]
    return (10 ** (np.interp(tt, xs, ys) / 20)).astype(np.float32)

MUSIC_SPLICE = {}
def music(opt, dur, t_drop_out=None, keys=None, start=None):
    path, drop, _ = MUSIC[opt]
    if start is None:
        start = (drop - t_drop_out) if (drop and t_drop_out is not None) else 0.0
    pre = max(0.0, -start)  # silence if needed
    if opt == "A":
        # Chill Wave is 240.07 s; aligned to the drop it would end at video 1:55.6. Extend it by repeating one
        # 16-bar phrase (100 BPM -> 38.4 s): x[:P] + x[P-D:], P = 200.6 s, D refined to the sample (corr 0.98); the song's own outro then lands after the video, which fades with the picture.
        full = load(path, 0.0, 241, 2); mono = full.mean(1)
        P = int(200.6 * SR); D0 = int(38.4 * SR); w = int(1.5 * SR); best = (-2, D0)
        a = mono[P:P + w]
        for D in range(D0 - 240, D0 + 241, 4):
            b = mono[P - D:P - D + w]; c = float(np.dot(a, b) / np.sqrt(np.dot(a, a) * np.dot(b, b) + 1e-12)); best = max(best, (c, D))
        D = best[1]; xf = int(0.03 * SR); r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
        ext = np.concatenate([full[:P - xf], full[P - xf:P] * (1 - r) + full[P - D - xf:P - D] * r, full[P - D:]])
        MUSIC_SPLICE.update(P=P / SR, D=D / SR, corr=best[0], length=len(ext) / SR)
        i0 = int(max(0.0, start) * SR); m = ext[i0:i0 + int((dur + 1) * SR)]
    else:
        m = load(path, max(0.0, start), dur + 1, 2)
    m = np.concatenate([np.zeros((int(pre * SR), 2), np.float32), m])[:int(dur * SR)]
    if len(m) < int(dur * SR): m = np.pad(m, ((0, int(dur * SR) - len(m)), (0, 0)))
    if keys: m = m * env_from_keys(keys, dur)[:, None]
    return m, start

# --------------- synthesized SFX (generated here; no third-party samples) ---------------
rng = np.random.default_rng(7)
def _band_noise(dur, f0, f1, bw=0.6):
    n = int(dur * SR); x = rng.standard_normal(n).astype(np.float32)
    hop = 512; win = 2048; out = np.zeros(n + win, np.float32); w = np.hanning(win).astype(np.float32)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    for i in range(0, n, hop):
        fr = x[i:i + win]
        if len(fr) < win: fr = np.pad(fr, (0, win - len(fr)))
        p = i / max(1, n); fc = f0 * (f1 / f0) ** p
        mask = np.exp(-0.5 * (np.log2(np.maximum(freqs, 1) / fc) / bw) ** 2)
        out[i:i + win] += np.fft.irfft(np.fft.rfft(fr * w) * mask) * w
    return out[:n] / (np.abs(out).max() + 1e-9)

def whoosh(dur=0.55, f0=500, f1=2600, peak=0.62):
    s = _band_noise(dur, f0, f1, 0.7); t = np.linspace(0, 1, len(s))
    env = np.where(t < peak, (t / peak) ** 2.2, ((1 - t) / (1 - peak)) ** 1.6)
    return (s * env).astype(np.float32)

def riser(dur=1.6):
    s = _band_noise(dur, 300, 4200, 0.9); t = np.linspace(0, 1, len(s))
    return (s * t ** 2.5).astype(np.float32)

def pop(f0=880, f1=620, dur=0.09):
    t = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * t / dur
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 45) * (1 - np.exp(-t * 900))).astype(np.float32)

def impact(dur=0.5):
    t = np.arange(int(dur * SR)) / SR
    thump = np.sin(2 * np.pi * (70 - 25 * t / dur) * t) * np.exp(-t * 9)
    nz = _band_noise(dur, 1800, 900, 1.0) * np.exp(-t * 28) * 0.35
    return (thump + nz).astype(np.float32)

SFX = {"whoosh": whoosh, "whoosh_s": lambda: whoosh(0.4, 700, 2200), "riser": riser, "pop": pop, "impact": impact}

def add_sfx(bus, events):
    """events: list of (t_peak_or_start, kind, gain_db). whoosh/riser are aligned so their end/peak lands at t."""
    for (t, kind, g) in events:
        s = SFX[kind]() * 10 ** (g / 20)
        if kind.startswith("whoosh"): t0 = t - 0.62 * len(s) / SR
        elif kind == "riser": t0 = t - len(s) / SR
        else: t0 = t
        i = max(0, int(t0 * SR)); j = min(len(bus), i + len(s)); bus[i:j] += s[:j - i, None] if bus.ndim == 2 else s[:j - i]
    return bus

def master(path, dial=None, mus=None, sfx=None, dur=None, lufs=-14.0):
    n = int(dur * SR); mix = np.zeros((n, 2), np.float32)
    if dial is not None: mix += np.repeat(dial[:n, None], 2, 1)
    if mus is not None: mix += mus[:n]
    if sfx is not None: mix += sfx[:n]
    raw = path + ".raw.wav"
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", raw], input=mix.tobytes())
    # two-pass loudnorm to -14 LUFS, TP -1.5
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    js = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
    af = (f"loudnorm=I={lufs}:TP=-1.5:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
          f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample={SR}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-t", f"{dur:.4f}", path], check=True)
    os.remove(raw)
    return js
