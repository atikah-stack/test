import sys, json, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import av
from PIL import Image, ImageDraw, ImageFont
sr = 48000; x = np.fromfile(sys.argv[1], np.float32)
t0, t1, pps = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
H = sr // pps; N = 4096; x = x[int(t0 * sr):int(t1 * sr) + N]
nf = (len(x) - N) // H; idx = np.arange(N)[None] + H * np.arange(nf)[:, None]
X = np.abs(np.fft.rfft(x[idx] * np.hanning(N), axis=1)); f = np.fft.rfftfreq(N, 1 / sr)
fl = np.geomspace(40, 12000, 300); bins = np.searchsorted(f, fl)
S = np.stack([X[:, bins[i]:max(bins[i + 1], bins[i] + 1)].mean(1) for i in range(len(bins) - 1)], 1)
D = 20 * np.log10(S + 1e-7); D = np.clip((D - D.max() + 75) / 75, 0, 1)
img = (np.stack([D ** 1.2, D ** 0.8 * 0.9, D ** 2.5], 2) * 255).astype(np.uint8)[:, ::-1].transpose(1, 0, 2)
img = np.repeat(img, 1, 0); hgt = img.shape[0]
rms = np.sqrt((x[idx] ** 2).mean(1)); db = 20 * np.log10(rms + 1e-9)
W = img.shape[1]; canvas = Image.new("RGB", (W, hgt + 160), (10, 10, 10)); canvas.paste(Image.fromarray(img), (0, 0))
d = ImageDraw.Draw(canvas); fnt = ImageFont.truetype("/tmp/claude-0/s/472480194831/scratchpad/engS/Poppins-SemiBold.ttf", 14)
pts = [(i, hgt + 150 - int(np.clip((v + 50) / 50, 0, 1) * 100)) for i, v in enumerate(db)]; d.line(pts, fill=(80, 200, 255), width=1)
B = json.load(open(sys.argv[2]))["beats"]
for b in B:
    if t0 <= b["t"] <= t1:
        xx = int((b["t"] - t0) * pps); d.line([(xx, hgt), (xx, hgt + 12)], fill=(255, 200, 60), width=1)
s = int(np.ceil(t0))
while s <= t1:
    xx = int((s - t0) * pps); d.line([(xx, hgt + 14), (xx, hgt + 30)], fill=(220, 220, 220)); d.text((xx + 2, hgt + 16), str(s), fill=(220, 220, 220), font=fnt); s += 1
canvas.save(sys.argv[6])
