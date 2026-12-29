"""Arrange the supplied reference audio. Pitch/tempo untouched (sample-exact copies, 48 kHz). usage: music.py SRC.f32(stereo) OUT.wav s1a s1b s2a s2b"""
import sys, json, numpy as np, wave
SR = 48000; x = np.fromfile(sys.argv[1], np.float32).reshape(-1, 2).astype(np.float64)
a1, b1, a2, b2 = map(float, sys.argv[3:7]); XF = 0.025
def seg(a, b): return x[int(round(a * SR)):int(round(b * SR))]
# fine alignment of section 2 start against the end of section 1 (search +-15 ms on the mono envelope of the 120 ms before the splice)
m = x.mean(1); w = int(0.12 * SR); ref = m[int(b1 * SR) - w:int(b1 * SR)]
best = (-2, 0)
for d in range(-int(0.015 * SR), int(0.015 * SR) + 1, 12):
    c = m[int(a2 * SR) + d - w:int(a2 * SR) + d]; r = np.dot(ref, c) / (np.linalg.norm(ref) * np.linalg.norm(c) + 1e-9)
    if r > best[0]: best = (r, d)
corr, d = best; a2x = a2 + d / SR; b2x = b2 + d / SR
s1 = seg(a1, b1 + XF / 2); s2 = seg(a2x - XF / 2, b2x)
n = int(XF * SR); t = np.linspace(0, 1, n)[:, None]; fo = np.cos(t * np.pi / 2); fi = np.sin(t * np.pi / 2)   # equal-power crossfade
y = np.concatenate([s1[:-n], s1[-n:] * fo + s2[:n] * fi, s2[n:]])
fin = int(0.004 * SR); y[:fin] *= np.linspace(0, 1, fin)[:, None]                                   # 4 ms de-click at the very first sample
fo_n = int(0.30 * SR); y[-fo_n:] *= (np.cos(np.linspace(0, np.pi / 2, fo_n)) ** 1.5)[:, None]        # no abrupt end: 0.30 s fade
# splice discontinuity metrics: spectral distance of 50 ms either side vs the same in the original continuous recording
def spec(v): return np.log1p(np.abs(np.fft.rfft(v.mean(1) * np.hanning(len(v)))))
k = len(s1) - n // 2; L = int(0.05 * SR)
dj = float(np.linalg.norm(spec(y[k - L:k]) - spec(y[k:k + L])))
ko = int(b1 * SR); dref = float(np.linalg.norm(spec(x[ko - L:ko]) - spec(x[ko:ko + L])))
ko2 = int(a2 * SR); dref2 = float(np.linalg.norm(spec(x[ko2 - L:ko2]) - spec(x[ko2:ko2 + L])))
jump = float(np.abs(y[k] - y[k - 1]).max())
out = dict(sections=[[a1, b1], [round(a2x, 4), round(b2x, 4)]], align_ms=round(d / SR * 1000, 2), env_corr=round(corr, 3), crossfade_ms=XF * 1000,
           splice_tl=round(len(s1) / SR - XF / 2, 4), duration=round(len(y) / SR, 4), spec_jump_at_splice=round(dj, 2), spec_jump_orig_at_b1=round(dref, 2), spec_jump_orig_at_a2=round(dref2, 2), sample_jump=round(jump, 4))
yi = (np.clip(y, -1, 1) * 32767).astype(np.int16); wv = wave.open(sys.argv[2], "wb"); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(yi.tobytes()); wv.close()
json.dump(out, open(sys.argv[2].replace(".wav", ".json"), "w"), indent=1); print(json.dumps(out))
