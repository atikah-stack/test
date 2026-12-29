"""Revision 03 selective sound design (original synthesis, no samples). Layered under the supplied music; the music drives most transitions."""
import numpy as np, wave, json, sys
SR = 48000; DUR = 40.0; N = int(SR * DUR); rng = np.random.default_rng(7)
mix = np.zeros((N, 2), np.float64)
def db(x): return 10 ** (x / 20)
def stft_band(x, centers, width_oct=0.9):
    """time-varying band-pass of noise: centers = function u->Hz (u in 0..1)."""
    n = len(x); F = 2048; H = 512; win = np.hanning(F); out = np.zeros(n + F); norm = np.zeros(n + F)
    f = np.fft.rfftfreq(F, 1 / SR); xp = np.pad(x, (0, F))
    for s in range(0, n, H):
        c = centers(s / max(n - 1, 1)); X = np.fft.rfft(xp[s:s + F] * win)
        g = np.exp(-0.5 * (np.log2(np.maximum(f, 1) / c) / width_oct) ** 2)
        out[s:s + F] += np.fft.irfft(X * g) * win; norm[s:s + F] += win ** 2
    return (out / np.maximum(norm, 1e-6))[:n]
def lowpass(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))
def norm(x): return x / (np.max(np.abs(x)) + 1e-9)
def place(sig, t, gain_db, pan=0.0):
    if sig.ndim == 1: sig = np.stack([sig * np.sqrt((1 - pan) / 2), sig * np.sqrt((1 + pan) / 2)], 1) * np.sqrt(2)
    i = int(t * SR); j = min(N, i + len(sig)); mix[i:j] += norm(sig)[: j - i] * db(gain_db)
def env_exp(n, tau): return np.exp(-np.arange(n) / (tau * SR))
def impact(d=1.8, f0=72, f1=36, tau=0.5, punch=0.8):
    n = int(d * SR); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / 0.18); ph = 2 * np.pi * np.cumsum(f) / SR
    sub = np.sin(ph) * env_exp(n, tau); nz = lowpass(rng.standard_normal(n), 1800) * env_exp(n, 0.05) * punch
    clk = np.zeros(n); clk[:240] = rng.standard_normal(240) * np.linspace(1, 0, 240) * 0.6
    return sub + 0.5 * norm(nz) + clk
def reverb(x, d=1.8, wet=0.35):
    n = int(d * SR); ir = rng.standard_normal(n) * env_exp(n, d / 5.5); ir = lowpass(ir, 3500); L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); return np.concatenate([x, np.zeros(n)]) * (1 - wet) + norm(y) * wet * np.max(np.abs(x))
def whoosh(d=0.6, peak=0.6, lo=350, hi=2800, stereo=True):
    n = int(d * SR); u = np.arange(n) / n; e = np.where(u < peak, (u / peak) ** 2.2, ((1 - u) / (1 - peak)) ** 1.6)
    c = lambda v: lo * (hi / lo) ** (np.sin(np.pi * min(v / peak, 1) / 2) if v < peak else 1 - 0.5 * (v - peak) / (1 - peak))
    s = stft_band(rng.standard_normal(n), c, 0.8) * e
    if not stereo: return s
    p = np.linspace(-0.6, 0.6, n); return np.stack([s * np.sqrt((1 - p) / 2), s * np.sqrt((1 + p) / 2)], 1)
def riser(d=1.1):
    n = int(d * SR); u = np.arange(n) / n; nz = stft_band(rng.standard_normal(n), lambda v: 300 * (4500 / 300) ** v, 0.7)
    tone = np.sin(2 * np.pi * np.cumsum(220 * (4 ** u)) / SR) * 0.25; return (norm(nz) + tone) * u ** 2.4
def click(f=2300, d=0.05):
    n = int(d * SR); t = np.arange(n) / SR; s = np.sin(2 * np.pi * f * t) * env_exp(n, 0.008); s[:96] += rng.standard_normal(96) * np.linspace(.5, 0, 96); return s
def ticks(t0, d, n0=16):
    for i in range(n0):
        u = i / (n0 - 1); place(click(3800, 0.02), t0 + d * (1 - (1 - u) ** 2), -32 + 4 * u)
def shimmer(d=1.2):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k, f in enumerate([2637, 3136, 3951, 5274]):
        o = int(k * 0.035 * SR); s[o:] += np.sin(2 * np.pi * f * t[: n - o] * (1 + 0.002 * np.sin(2 * np.pi * 5 * t[: n - o]))) * env_exp(n - o, 0.35)
    return s
def swish(d=0.26): return whoosh(d, 0.45, 1400, 5200)
cues = []
def C(t, name, fn, g, pan=0.0): place(fn() if callable(fn) else fn, t, g, pan); cues.append((round(t, 3), name, g))
C(0.00, "Impak pembukaan (sub di bawah stab pertama band)", lambda: reverb(impact(1.6, 64, 36, 0.40, 0.3), 1.4, 0.2), -13)
C(3.55, "Whoosh speed ramp → pendekatan", lambda: whoosh(0.6, 0.6), -16)
C(5.10, "Pin lokasi", lambda: click(2400), -24)
C(6.55, "Riser pendek eksterior → dalaman", lambda: riser(0.55), -19)
C(7.30, "Klik harga", lambda: click(2200), -24)
for i in range(8): place(click(3800, 0.02), 7.34 + 0.79 * (1 - (1 - i / 7) ** 2), -36 + 3 * i / 7)
cues.append((7.34, "Tik kaunter harga (8 tik, sangat perlahan)", -36))
C(8.13, "Kaunter harga mendarat (pada downbeat)", lambda: click(1800, 0.07), -24)
for t, p in [(10.10, -0.5), (10.333, 0.5), (10.60, -0.5)]: C(t, "Swish panel kolaj 01 masuk", swish, -21, p)
C(11.97, "Sapuan keluar kolaj 01 (satu)", lambda: whoosh(0.45, 0.5, 900, 4200), -22)
C(13.44, "KPS mendarat", lambda: click(1800, 0.07), -25)
C(19.55, "Swell terbalik → korus", lambda: (impact(0.6)[::-1] * np.linspace(0, 1, int(0.6 * SR)) ** 2), -20)
C(20.20, "Kilauan lampu loket (reveal dapur)", lambda: shimmer(1.0), -29)
C(24.10, "Swish panel kolaj 02 (atas)", swish, -21, -0.3); C(24.60, "Swish panel kolaj 02 (bawah)", swish, -21, 0.3)
C(25.60, "Whoosh kembang panel → skrin penuh", lambda: whoosh(0.55, 0.6, 350, 2600), -19)
C(29.62, "Kiraan 4 BILIK TIDUR mendarat", lambda: click(2000, 0.06), -25)
C(32.12, "Kiraan 4 BILIK AIR mendarat", lambda: click(2150, 0.06), -25)
C(34.78, "Chime serlahan 1 BILIK SOLAT", lambda: shimmer(1.4), -21)
C(37.25, "Whoosh pull-back drone", lambda: whoosh(0.7, 0.55, 250, 2200), -18)
C(37.36, "Impak lembut penutup + ekor", lambda: reverb(impact(2.2, 60, 32, 0.6, 0.4), 2.6, 0.45), -17)
mix[-int(0.30 * SR):] *= np.linspace(1, 0, int(0.30 * SR))[:, None] ** 2
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
json.dump(cues, open(sys.argv[1].replace(".wav", "_cues.json"), "w"), ensure_ascii=False, indent=0)
print(len(cues), "cues; peak dBFS", round(20 * np.log10(np.max(np.abs(mix)) + 1e-12), 2))
