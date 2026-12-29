"""Original synthesized sound design for Revision 02 (no samples, no music). 48 kHz stereo WAV."""
import numpy as np, wave, json, sys
SR = 48000; DUR = 44.0; N = int(SR * DUR); rng = np.random.default_rng(7)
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
def C(t, name, fn, g, pan=0.0): place(fn() if callable(fn) else fn, t, g, pan); cues.append((round(t, 2), name, g))
C(0.02, "Impak pembukaan (sub + transien)", lambda: reverb(impact(2.0), 1.6, 0.25), -6)
C(0.26, "Pop ringan baris 2 hook", lambda: click(1600, 0.08), -22)
C(3.62, "Whoosh speed ramp → pendekatan", lambda: whoosh(0.7, 0.55), -11)
C(4.82, "Klik lokasi (pin dijejak)", lambda: click(2400), -21)
C(5.85, "Riser sebelum reveal dalaman", lambda: riser(1.15), -12)
C(7.00, "Impak bass – masuk ruang tamu", lambda: reverb(impact(1.4, 60, 38, 0.35, 0.5), 1.2, 0.2), -7)
C(7.36, "Klik harga", lambda: click(2200), -21); ticks(7.40, 0.95); cues.append((7.40, "Tik kaunter harga (16 tik)", -30))
for t, p in [(10.00, -0.5), (10.22, 0.5), (10.44, -0.5)]: C(t, "Swish panel kolaj 01 masuk", swish, -17, p)
C(10.10, "Kilauan candelier (aksen detail)", lambda: shimmer(1.3), -24)
for t, p in [(12.55, 0.5), (12.61, -0.5), (12.67, 0.5)]: C(t, "Swish panel kolaj 01 keluar", lambda: swish(0.22), -20, p)
C(13.26, "Klik KPS", lambda: click(2200), -21); ticks(13.30, 0.8, 14); cues.append((13.30, "Tik kaunter KPS (14 tik)", -30))
C(15.30, "Sapuan peralihan → dapur", lambda: whoosh(0.5, 0.6, 600, 3800), -14)
C(17.52, "Sapuan halus speed ramp", lambda: whoosh(0.4, 0.6, 900, 4200), -19)
C(21.00, "Swish panel kolaj 02 (atas)", swish, -17, -0.3); C(21.12, "Swish panel kolaj 02 (bawah)", swish, -17, 0.3)
C(21.80, "Kilauan lampu loket", lambda: shimmer(1.0), -26)
C(23.30, "Whoosh split-open", lambda: whoosh(0.55, 0.5, 300, 2600), -12)
C(23.52, "Impak bass – reveal dapur penuh", lambda: impact(1.2, 58, 40, 0.3, 0.35), -9)
C(26.34, "Sapuan pintu bilik", lambda: whoosh(0.4, 0.6, 700, 3500), -16)
for i in range(4): C(26.70 + 0.5 * i, f"Klik kiraan bilik tidur {i+1}", lambda: click(2000 + 150 * i), -20)
C(30.74, "Sapuan pintu bilik air", lambda: whoosh(0.4, 0.6, 700, 3500), -16)
for i in range(4): C(31.10 + 0.5 * i, f"Klik kiraan bilik air {i+1}", lambda: click(2000 + 150 * i), -20)
C(33.02, "Aksen detail rain shower", lambda: shimmer(0.9), -27)
C(35.40, "Impak bass – eksterior", lambda: impact(1.3, 62, 40, 0.32, 0.4), -9)
for i in range(3): C(35.75 + 0.22 * i, "Klik baris ringkasan", lambda: click(2100), -23)
C(36.62, "Chime serlahan 1 BILIK SOLAT", lambda: shimmer(1.4), -21)
C(38.08, "Whoosh naik ke top-down", lambda: whoosh(0.75, 0.6, 250, 2400), -12)
rv = impact(1.0)[::-1] * np.linspace(0, 1, SR) ** 2; C(40.05, "Swell terbalik sebelum penutup", lambda: rv, -15)
C(41.00, "Impak sinematik penutup + ekor", lambda: reverb(impact(2.2, 70, 34, 0.6, 0.9), 2.4, 0.4), -5)
# keep the loop seam clean: fade the last 0.6 s to silence
mix[-int(0.6 * SR):] *= np.linspace(1, 0, int(0.6 * SR))[:, None] ** 2
pk = np.max(np.abs(mix)); mix *= db(-1.5) / pk if pk > db(-1.5) else 1
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
json.dump(cues, open(sys.argv[1].replace(".wav", "_cues.json"), "w"), ensure_ascii=False, indent=0)
print(len(cues), "cues; peak dBFS", round(20 * np.log10(np.max(np.abs(mix))), 2))
