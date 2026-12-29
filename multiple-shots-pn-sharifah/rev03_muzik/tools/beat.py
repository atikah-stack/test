import sys, json, numpy as np, wave
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import av
def load(p):
    c = av.open(p); fr = []
    for f in c.decode(audio=0): fr.append(f.to_ndarray())
    x = np.concatenate(fr, axis=1).astype(np.float32); return x, c.streams.audio[0].rate
sr = 48000; m = np.fromfile(sys.argv[1], np.float32)
N, H = 2048, 240; win = np.hanning(N).astype(np.float32)
nfr = 1 + (len(m) - N) // H
idx = np.arange(N)[None, :] + H * np.arange(nfr)[:, None]
X = np.abs(np.fft.rfft(m[idx] * win, axis=1)); f = np.fft.rfftfreq(N, 1 / sr); fps = sr / H
L = np.log1p(100 * X)
def band(a, b): k = (f >= a) & (f < b); return X[:, k]
flux = np.maximum(np.diff(L, axis=0), 0).sum(1); flux = np.r_[0, flux]
def flux_band(a, b):
    k = (f >= a) & (f < b); d = np.maximum(np.diff(L[:, k], axis=0), 0).sum(1); return np.r_[0, d]
kick = flux_band(30, 130); snare = flux_band(1500, 6000); gtr = flux_band(300, 1500)
def norm(v):
    v = v - np.convolve(v, np.ones(int(fps * 0.4)) / int(fps * 0.4), "same"); v = np.maximum(v, 0); return v / (v.std() + 1e-9)
on = norm(flux); kn = norm(kick); sn = norm(snare); gn = norm(gtr)
rms = np.sqrt((m[idx] ** 2).mean(1)); rdb = 20 * np.log10(rms + 1e-9)
T = len(on) / fps; songend = float(sys.argv[2]) if len(sys.argv) > 2 else T
ne = int(songend * fps)
# tempo by autocorrelation (7-ish s to end of song)
a = on[int(7.5 * fps):ne]; ac = np.correlate(a, a, "full")[len(a) - 1:]
lags = np.arange(len(ac)) / fps; bpms = 60 / np.maximum(lags, 1e-9)
k = (bpms > 70) & (bpms < 180); best = np.argmax(ac * k); 
# refine with parabolic
y0, y1, y2 = ac[best - 1:best + 2]; d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2); lag = (best + d) / fps
cands = sorted([(float(ac[i]), float(60 / lags[i])) for i in np.where(k)[0] if ac[i] >= ac[i - 1] and ac[i] >= ac[i + 1]], reverse=True)[:6]
bpm0 = 60 / lag
# DP beat tracking (Ellis)
period = fps * 60 / bpm0; tight = 300
sc = on.copy(); bp = np.zeros(len(on), int) - 1; cum = on.copy()
lo, hi = int(round(period * 0.8)), int(round(period * 1.25))
for t in range(hi, ne):
    prev = np.arange(t - hi, t - lo + 1); pen = -tight * (np.log((t - prev) / period)) ** 2
    v = cum[prev] + pen; j = np.argmax(v); cum[t] = on[t] + v[j]; bp[t] = prev[j]
t = int(np.argmax(cum[ne - hi:ne])) + ne - hi; beats = []
while t >= 0: beats.append(t); t = bp[t]
beats = np.array(beats[::-1]) / fps
ib = np.diff(beats); 
# local tempo per 8 beats
loc = [(round(float(beats[i]), 3), round(60 / float(np.median(ib[i:i + 8])), 2)) for i in range(0, len(ib) - 8, 8)]
# downbeat phase via kick on 1/3 and snare on 2/4
def at(v, t): i = int(round(t * fps)); return v[max(i - 3, 0):i + 4].max()
bk = np.array([at(kn, b) for b in beats]); bs = np.array([at(sn, b) for b in beats])
score = []
for ph in range(4):
    s = 0
    for i in range(len(beats)):
        p = (i - ph) % 4; s += (bk[i] if p in (0, 2) else -bk[i] * 0.3) + (bs[i] if p in (1, 3) else -bs[i] * 0.3) + (bk[i] * 0.5 if p == 0 else 0)
    score.append(s)
ph = int(np.argmax(score))
# per-beat record
rec = []
for i, b in enumerate(beats):
    j = int(b * fps); rec.append(dict(i=i, t=round(float(b), 3), bar=(i - ph) // 4 + 1, beat=(i - ph) % 4 + 1, kick=round(float(bk[i]), 2), snare=round(float(bs[i]), 2),
        onset=round(float(at(on, b)), 2), rms_db=round(float(rdb[max(j - 20, 0):j + 20].mean()), 1)))
# drum-fill detector: 16th-note onset density in each bar
fill = []
for i in range(ph, len(beats) - 4, 4):
    t0, t1 = beats[i], beats[i + 4]; seg = sn[int(t0 * fps):int(t1 * fps)] + kn[int(t0 * fps):int(t1 * fps)]
    pk = [k for k in range(1, len(seg) - 1) if seg[k] > 2.0 and seg[k] >= seg[k - 1] and seg[k] >= seg[k + 1]]
    # last beat density
    lb = sn[int(beats[i + 3] * fps):int(t1 * fps)] + kn[int(beats[i + 3] * fps):int(t1 * fps)]
    pl = [k for k in range(1, len(lb) - 1) if lb[k] > 2.0 and lb[k] >= lb[k - 1] and lb[k] >= lb[k + 1]]
    fill.append(dict(bar=(i - ph) // 4 + 1, t0=round(float(t0), 3), t1=round(float(t1), 3), onsets=len(pk), last_beat_onsets=len(pl), rms_db=round(float(rdb[int(t0 * fps):int(t1 * fps)].mean()), 1)))
out = dict(sr=sr, dur=round(T, 3), bpm_autocorr=round(bpm0, 3), tempo_candidates=[(round(b, 2), round(v, 1)) for v, b in cands], downbeat_phase=ph,
    beat_period_median=round(float(np.median(ib)), 4), bpm_from_beats=round(60 / float(np.median(ib)), 3), ibi_std_ms=round(float(ib.std() * 1000), 1), local_bpm=loc, bars=fill, beats=rec)
json.dump(out, open(sys.argv[3], "w"), indent=1)
np.savez(sys.argv[3].replace(".json", ".npz"), on=on, kn=kn, sn=sn, gn=gn, rdb=rdb, fps=fps)
print("bpm", out["bpm_autocorr"], out["bpm_from_beats"], "std ms", out["ibi_std_ms"], "phase", ph, "beats", len(beats), "first", beats[:6].round(3))
print("cands", out["tempo_candidates"])
for b in fill: print(b)
