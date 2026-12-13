"""Minimal premium SFX, synthesised here (no third-party samples, no licence needed): soft whoosh, soft pop, subtle reveal shimmer."""
import numpy as np
SR = 48000
rng = np.random.default_rng(7)

def whoosh(dur=1.0, peak=0.42, f0=350, f1=2600, pan=(-0.35, 0.35)):
    """band-limited air moving past: random-phase noise shaped by a moving 1-octave spectral bump; slow swell, soft tail"""
    n = int(dur * SR); hop = 256; win = 1024; nfr = n // hop + 4
    out = np.zeros(nfr * hop + win)
    freqs = np.fft.rfftfreq(win, 1 / SR); w = np.hanning(win)
    for k in range(nfr):
        x = min(1.0, k * hop / n)
        g = np.exp(-x / peak) if False else None
        u = x / peak if x < peak else (1 - x) / (1 - peak)                 # rise then fall
        fc = f0 * (f1 / f0) ** (np.sin(np.pi * min(1, x / (peak * 2))) if x < peak * 2 else max(0.0, 1 - (x - 2 * peak)))  # sweep up, settle
        bump = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / fc) / 0.55) ** 2) * (freqs > 120) * (freqs < 9000)
        spec = bump * np.exp(1j * rng.uniform(0, 2 * np.pi, len(freqs)))
        out[k * hop:k * hop + win] += np.fft.irfft(spec, win) * w
    out = out[:n]
    t = np.arange(n) / n
    env = np.where(t < peak, (t / peak) ** 2.2, np.exp(-((t - peak) / (1 - peak)) * 4.0))
    sig = out * env; sig /= np.abs(sig).max() + 1e-9
    p = np.interp(t, [0, 1], pan); L = np.cos((p + 1) * np.pi / 4); R = np.sin((p + 1) * np.pi / 4)
    return np.stack([sig * L, sig * R], 1).astype(np.float32)

def pop(dur=0.12):
    """soft 'bloop': short sine with a quick pitch drop and a rounded attack (no click)"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.035)
    s = np.sin(ph) * env + 0.25 * np.sin(2 * ph) * env * np.exp(-t / 0.015)
    s /= np.abs(s).max()
    return np.stack([s, s], 1).astype(np.float32)

def shimmer(dur=1.1):
    """subtle reveal: three soft bell partials staggered 35 ms + a short airy swell before them"""
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for i, f in enumerate((1318.5, 1975.5, 2637.0)):
        d = i * 0.035; tt = np.maximum(0, t - d)
        env = (t >= d) * (1 - np.exp(-tt / 0.006)) * np.exp(-tt / (0.45 - i * 0.08))
        s += np.sin(2 * np.pi * f * tt) * env * (1.0, 0.6, 0.4)[i]
    s /= np.abs(s).max()
    L = s * 0.9 + np.roll(s, 240) * 0.1; R = s * 0.9 + np.roll(s, -240) * 0.1   # gentle width
    return np.stack([L, R], 1).astype(np.float32)

def place(buf, clip, t, gain):
    i = int(round(t * SR)); j = min(len(buf), i + len(clip))
    if j > i: buf[i:j] += clip[:j - i] * gain
