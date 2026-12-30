"""Storytelling version audio: VO timeline (ElevenLabs narration split at silences + inserted pauses), original synthesized
playful instrumental bed (120 BPM, I–V–vi–IV, marimba/pluck bass/claps), selective SFX, VO-keyed ducking. 48 kHz.
usage: audio_st.py VO48.wav OUTDIR"""
import sys, json, wave, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engST")
from tl_st import VOSEG, T, DUR
SR = 48000; N = int(DUR * SR); rng = np.random.default_rng(11)
src = open("/tmp/claude-0/s/472480194831/scratchpad/engR2/sfx.py").read().split("cues = []")[0].replace("DUR = 44.0", f"DUR = {DUR}")
G = {}; exec(src, G)                                            # reuse the Revision 02 synth helpers (impact, whoosh, click, shimmer, ...)
for k in ["impact", "reverb", "whoosh", "riser", "click", "shimmer", "swish", "lowpass", "env_exp", "norm", "stft_band"]: globals()[k] = G[k]
def db(x): return 10 ** (x / 20)
def rd(p):
    w = wave.open(p); n = w.getnframes(); b = w.readframes(n); sw = w.getsampwidth()
    a = np.frombuffer(b, np.int16).astype(np.float64) / 32768 if sw == 2 else np.frombuffer(b, np.float32).astype(np.float64)
    return a.reshape(-1, w.getnchannels()).mean(1)
def wr(p, x):
    x = np.atleast_2d(x.T).T if x.ndim == 1 else x
    w = wave.open(p, "wb"); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
# ---------------- VO ----------------
vo_src = rd(sys.argv[1]); vo = np.zeros(N)
for a, b, o in VOSEG:
    seg = vo_src[int(a * SR):int(b * SR)].copy(); f = int(0.008 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    i = int((a + o) * SR); vo[i:i + len(seg)] += seg
# ---------------- music (original synthesis) ----------------
BPM = 120; BEAT = 60 / BPM
def mhz(m): return 440 * 2 ** ((m - 69) / 12)
def marimba(f, d=0.7, v=1.0):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for r, a_, tau in [(1, 1, 0.32), (3.93, 0.32, 0.07), (9.0, 0.10, 0.025)]: s += a_ * np.sin(2 * np.pi * f * r * t) * np.exp(-t / tau)
    s[:40] *= np.linspace(0, 1, 40); return s * v
def pluck_bass(f, d=0.45, v=1.0):
    n = int(d * SR); t = np.arange(n) / SR; s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 for k in range(1, 9))
    e = np.exp(-t / 0.22); e[:60] *= np.linspace(0, 1, 60); return s * e * v
def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR; f = 45 + 85 * np.exp(-t / 0.04); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13)
def clap():
    n = int(0.25 * SR); s = np.zeros(n); nz = stft_band(rng.standard_normal(n), lambda u: 1600, 0.9)
    for o in (0, 0.011, 0.022): i = int(o * SR); s[i:] += nz[: n - i] * np.exp(-np.arange(n - i) / (0.012 * SR if o < 0.02 else 0.08 * SR))
    return s
def shaker():
    n = int(0.06 * SR); x = rng.standard_normal(n); x = x - lowpass(x, 5000); return x * np.exp(-np.arange(n) / (0.014 * SR))
def wood(f=1100):
    n = int(0.08 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.7 * t)) * np.exp(-t / 0.018)
def crash(d=2.2):
    n = int(d * SR); x = rng.standard_normal(n); x = x - lowpass(x, 3500); return x * np.exp(-np.arange(n) / (0.65 * SR))
mus = np.zeros((N, 2))
def put(sig, t, g=0.0, pan=0.0, buf=None):
    buf = mus if buf is None else buf; i = int(round(t * SR))
    if i >= N or i + len(sig) <= 0: return
    j = min(N, i + len(sig)); L_, R_ = np.sqrt((1 - pan) / 2) * np.sqrt(2), np.sqrt((1 + pan) / 2) * np.sqrt(2)
    s = sig[: j - i] * db(g); buf[i:j, 0] += s * L_; buf[i:j, 1] += s * R_
CH = [(48, [60, 64, 67]), (43, [55, 59, 62]), (45, [57, 60, 64]), (41, [53, 57, 60])]       # C  G  Am  F
ARP = [0, 2, 1, 2, 0, 2, 1, 2]
def groove(t0, t1, mode="full"):
    b = 0; t = t0
    while t < t1 - 1e-6:
        bar = int(round((t - 0) / (4 * BEAT))) % 4; root, tri = CH[bar]
        for k in range(8):                                  # eighth notes
            te = t + k * BEAT / 2
            if te >= t1: break
            beat = k // 2; off = k % 2
            if mode == "full":
                n = tri[ARP[k]] + 12 + (12 if k in (0, 4) else 0) * 0; put(marimba(mhz(n + 12 * (k == 6)), 0.6, 0.9 if off == 0 else 0.6), te, -6, -0.3 if k % 2 else 0.3)
                if off == 0: put(pluck_bass(mhz(root), 0.42 if beat % 2 == 0 else 0.3), te, -4)
                if off == 0 and beat in (0, 2): put(kick(), te, -3)
                if off == 0 and beat in (1, 3): put(clap(), te, -9, 0.1)
                put(shaker(), te, -20 if off == 0 else -16, 0.4); put(shaker(), te + BEAT / 4, -24, 0.4)
                if k == 7 and bar == 3: put(marimba(mhz(tri[2] + 24), 0.5, 0.7), te + BEAT / 4, -10, -0.2)
            elif mode == "sneaky":                          # tip-toe: staccato bass on 1&3, woodblocks, pizzicato marimba offbeats
                if off == 0 and beat in (0, 2): put(pluck_bass(mhz(root), 0.16), te, -3)
                put(wood(1100 if k % 2 == 0 else 1500), te, -14, -0.4 if k % 2 else 0.4)
                if off == 1: put(marimba(mhz(tri[(k // 2) % 3] + 12), 0.18, 0.8), te, -8)
        t += 4 * BEAT
def chord_stab(t, g=-2):
    for m in [60, 64, 67, 72, 76]: put(marimba(mhz(m), 1.6, 1.0), t, g - 4)
    put(pluck_bass(mhz(36), 1.2), t, g); put(kick(), t, g); put(crash(2.4), t, g - 8)
C_ = dict(pantun=19.033, stop=T(23.20), resume=24.033, roll=T(36.43), reveal=39.733, end=46.4)
groove(0.0, C_["pantun"]); groove(C_["pantun"], C_["stop"], "sneaky")
groove(C_["resume"], C_["roll"]); put(kick(), C_["resume"], -2)
# drum roll + held pad (anticipation)
d = C_["reveal"] - C_["roll"]; n = int(d * SR); t = np.arange(n) / SR; u = t / d
pad = sum(np.sin(2 * np.pi * mhz(m) * t) for m in [55, 59, 62]) * (0.3 + 0.7 * u) * (1 + 0.15 * np.sin(2 * np.pi * 6 * t)); put(pad, C_["roll"], -22)
for k in range(int(d * 16)):
    tt = C_["roll"] + k / 16 * (1 + 0.0 * k); g = -24 + 16 * (k / (d * 16)) ** 1.3
    if tt < C_["reveal"] - 0.02: put(clap()[: int(0.06 * SR)] * 0.8, tt, g, 0.0)
chord_stab(C_["reveal"], -1); groove(C_["reveal"] + 4 * BEAT / 4 * 0 + 0.001, C_["end"])
chord_stab(C_["end"], -3)
fe = int((DUR - C_["end"]) * SR); mus[-fe:] *= np.linspace(1, 0, fe)[:, None] ** 1.5
# ---------------- SFX ----------------
sfx = np.zeros((N, 2)); cues = []
def S_(t, name, sig, g, pan=0.0):
    put(norm(sig if np.ndim(sig) == 1 else sig.mean(1)), t, g, pan, sfx); cues.append((round(t, 3), name, g))
def bloop(f0=900, f1=380, d=0.18):
    n = int(d * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / 0.04); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.06)
def boing(d=0.35):
    n = int(d * SR); tt = np.arange(n) / SR; f = 300 + 180 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt / 0.15); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.12)
def scratch(d=0.32):
    n = int(d * SR); tt = np.arange(n) / SR; u = tt / d; x = stft_band(rng.standard_normal(n), lambda v: 2400 * (0.25 + 0.75 * abs(np.sin(np.pi * 2.2 * v))), 0.6)
    tone = np.sin(2 * np.pi * np.cumsum(500 * (1 - 0.7 * u)) / SR) * 0.5; return (norm(x) + tone) * np.sin(np.pi * np.minimum(u * 1.3, 1)) ** 0.5
def bell(f=1318.5, d=1.6):
    n = int(d * SR); tt = np.arange(n) / SR; s = np.zeros(n)
    for r, a_, tau in [(1, 1, 0.9), (2.76, 0.5, 0.4), (5.4, 0.25, 0.2), (8.93, 0.12, 0.1)]: s += a_ * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / tau)
    return s
def thump(): return impact(0.5, 90, 45, 0.12, 0.6)
S_(2.98, "Punch BILIK SOLAT!", thump(), -15); S_(3.26, "Kilauan BILIK SOLAT!", shimmer(0.9), -27)
S_(3.82, "Whoosh hook → lokasi", whoosh(0.45, 0.6), -21)
S_(6.04, "Pin jatuh (bloop)", bloop(), -18); S_(6.36, "Pin mendarat", click(2000, 0.05), -24)
for i in range(14):
    u = i / 13; S_(9.76 + 1.84 * (1 - (1 - u) ** 2.2), "tik kiraan", click(3600, 0.02), -33 + 5 * u)
S_(11.60, "Kiraan 2,324 mendarat", bell(1760, 0.6), -24)
S_(12.45, "Whoosh masuk ruang tamu", whoosh(0.5, 0.6, 300, 2400), -20)
S_(14.92, "LUAS – regangan", whoosh(0.45, 0.8, 500, 3800), -20)
S_(17.78, "Kilauan chandelier", shimmer(1.3), -17)
S_(18.95, "Swish ke pantun", swish(), -26)
S_(T(23.18), "Record scratch (jeda lucu)", scratch(), -15)
for i, tt in enumerate([23.26, 23.38, 23.50]): S_(tt, "Pop tanda soal", bloop(700 + 120 * i, 420, 0.12), -22, -0.3 + 0.3 * i)
S_(23.92, "Whoosh reveal dapur", whoosh(0.55, 0.65, 250, 2600), -18)
S_(T(25.48), "Boing SUKA!", boing(), -21)
S_(T(26.96), "Punch PENUH", thump(), -19); S_(28.86, "Swish kaunter", swish(), -26)
S_(T(30.56), "Punch EMPAT (bilik tidur)", impact(0.7, 80, 40, 0.18, 0.8), -14)
for i in range(6): S_(T(32.2) + i * 0.06, "Taip EMPAT!", click(2900, 0.025), -25)
S_(T(32.2) + 0.38, "Ding EMPAT!", bell(2093, 0.5), -27)
S_(33.50, "Swish rain shower", swish(), -26)
S_(T(36.08), "Boing BERAPA?", boing(0.3), -22)
S_(T(36.45), "Riser jangkaan", riser(2.0), -24)
S_(39.733, "Ding dedah harga", bell(1318.5, 2.0), -11); S_(39.733, "Ding dedah harga (oktaf)", bell(2637, 1.2), -20)
for i in range(6): S_(39.78 + 0.07 * i + 0.02 * (i % 2), "Pop konfeti", click(1500 + 300 * i, 0.04), -29, (-1) ** i * 0.5)
for i, tt in enumerate([42.93, 43.06, 43.19, 43.32]): S_(tt, "Swish panel penutup", swish(), -23, -0.5 if i % 2 == 0 else 0.5)
S_(T(41.6), "Pop RUANG MANA?", bloop(820, 500, 0.14), -21)
# ---------------- ducking + mix ----------------
w = int(0.03 * SR); e = np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")); act = (e > db(-42)).astype(float)
k = np.zeros(N); a_att, a_rel = 1 - np.exp(-1 / (0.04 * SR)), 1 - np.exp(-1 / (0.30 * SR)); g_ = 0.0
idx = np.arange(0, N, 48); ak = act[::48]; out = np.zeros(len(idx))
for i, v in enumerate(ak):
    g_ += (v - g_) * (1 - np.exp(-1 / (0.04 * 1000)) if v > g_ else 1 - np.exp(-1 / (0.30 * 1000))); out[i] = g_
k = np.interp(np.arange(N), idx, out)
duck = db(-11 * k)                                              # music sits 11 dB lower whenever the narrator speaks
vo2 = np.stack([vo, vo], 1)
wr(f"{sys.argv[2]}/vo_tl.wav", vo); wr(f"{sys.argv[2]}/music.wav", mus / (np.max(np.abs(mus)) + 1e-9) * 0.9); wr(f"{sys.argv[2]}/sfx.wav", sfx)
np.save(f"{sys.argv[2]}/duck.npy", duck.astype(np.float32))
json.dump(cues, open(f"{sys.argv[2]}/sfx_cues.json", "w"), ensure_ascii=False, indent=0)
print("cues", len(cues), "vo peak", np.max(np.abs(vo)))
