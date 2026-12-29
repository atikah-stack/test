"""Beat-map figure of the 40 s arrangement: waveform of the mixed preview audio, verified beats, bar lines, sections and edit points."""
import sys, json, numpy as np, wave
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engR3")
from PIL import Image, ImageDraw, ImageFont
from tl import LAYERS
S = "/tmp/claude-0/s/472480194831/scratchpad"; F = lambda s: ImageFont.truetype(f"{S}/engS/Poppins-SemiBold.ttf", s)
w = wave.open(sys.argv[1]); a = np.frombuffer(w.readframes(w.getnframes()), np.int32 if w.getsampwidth() == 4 else np.int16)
if w.getsampwidth() == 3:
    w.rewind(); b = np.frombuffer(w.readframes(w.getnframes()), np.uint8).reshape(-1, 3); a = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16)); a = np.where(a >= 1 << 23, a - (1 << 24), a) / float(1 << 23)
else: a = a / 32768.0
a = a.reshape(-1, 2).mean(1); sr = 48000; Wd, pps = 2600, 62; X0 = 60; dur = 40.0
img = Image.new("RGB", (Wd, 760), (14, 14, 14)); d = ImageDraw.Draw(img)
X = lambda t: int(X0 + t * pps)
beats = json.load(open(f"{S}/mus/beats.json"))["beats"]
tl_of = lambda s: s - 0.19 if s < 20.30 else (s - 20.19 if s >= 40.30 else None)
sec = [(0, 7.10, "INTRO stop-time (vokal + stab)", (70, 70, 90)), (7.10, 20.11, "VERSE band penuh", (40, 70, 60)), (17.70, 20.11, "turnaround instrumental", (90, 70, 40)),
       (20.11, 30.46, "KORUS 'Hooo… hidup ini perjalane'", (90, 50, 50)), (30.46, 31.36, "STOP", (120, 40, 40)), (31.36, 33.6, "korus", (90, 50, 50)), (33.6, 40.0, "OUTRO instrumental (gitar)", (50, 60, 95))]
for t0, t1, n, c in sec:
    yy = 40 if n not in ("turnaround instrumental", "STOP") else 78
    d.rectangle([X(t0), yy, X(t1), yy + 32], fill=c); d.text((X(t0) + 6, yy + 5), n, fill=(235, 235, 235), font=F(17))
env = [np.abs(a[int(t * sr):int((t + 1 / pps) * sr)]).max() if int(t * sr) < len(a) else 0 for t in np.arange(0, dur, 1 / pps)]
for i, v in enumerate(env): d.line([(X0 + i, 250 - v * 110), (X0 + i, 250 + v * 110)], fill=(70, 160, 230))
for b in beats:
    t = tl_of(b["t"])
    if t is None or t > dur: continue
    d.line([(X(t), 372), (X(t), 392)], fill=(255, 200, 61), width=2)
d.text((X0, 396), "ketukan disahkan (120 BPM)", fill=(255, 200, 61), font=F(15))
d.line([(X(20.11), 30), (X(20.11), 400)], fill=(255, 255, 255), width=2); d.text((X(20.11) + 6, 118), "sambungan src 20.30 > 40.30 (crossfade 25 ms)", fill=(255, 255, 255), font=F(16))
for l in LAYERS:
    if l["t0"] <= 0: continue
    c = (255, 120, 120) if "panel" in l else (200, 200, 200); d.line([(X(l["t0"]), 440), (X(l["t0"]), 520)], fill=c, width=2)
for i, l in enumerate([l for l in LAYERS]):
    d.text((X(l["t0"]) + 3, 525 + (i % 6) * 34), f'{l["id"]} {l["clip"].replace("IMG_", "").replace("_A", "")}', fill=(220, 220, 220) if "panel" not in l else (255, 140, 140), font=F(15))
for s in range(0, 41, 1):
    d.line([(X(s), 410), (X(s), 420 if s % 5 else 432)], fill=(160, 160, 160)); 
    if s % 5 == 0: d.text((X(s) - 8, 434), f"{s}s", fill=(200, 200, 200), font=F(15))
d.text((X0, 8), "PN SHARIFAH REV03 – peta ketukan & titik suntingan (TL 0–40 s)   putih = potongan · merah = panel kolaj", fill=(240, 240, 240), font=F(20))
img.save(sys.argv[2], quality=90)
