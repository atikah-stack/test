import sys, subprocess, os; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont; from edl import EDL
S = "/tmp/claude-0/s/472480194831/scratchpad"; P = S + "/shf/proxy"; E = S + "/engS"
F = lambda w, s: ImageFont.truetype(E + "/Montserrat-VF.ttf", s) if w is None else ImageFont.truetype(E + "/Poppins-%s.ttf" % w, s)
tw, th = 150, 267; cw = tw * 3 + 24; ch = th + 92; cols = 3; rows = (len(EDL) + cols - 1) // cols
img = Image.new("RGB", (cols * cw + 20, rows * ch + 90), (14, 14, 14)); d = ImageDraw.Draw(img)
d.text((14, 18), "PN SHARIFAH — SYOT TERPILIH (18 segmen, 17 klip) · masuk | tengah | keluar", fill=(235, 235, 235), font=F("SemiBold", 26))
def grab(clip, t):
    o = f"{E}/tmp_{clip}_{t:.2f}.png"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f"{P}/{clip}.mp4", "-frames:v", "1", "-vf", f"scale={tw}:{th}", o], check=True)
    return Image.open(o)
for k, (i, clip, sec, a, b, t0, t1, sp, ov, rev) in enumerate(EDL):
    x = 10 + (k % cols) * cw; y = 70 + (k // cols) * ch
    ts = [b, (a + b) / 2, max(a, 0.02)] if rev else [a + 0.02, (a + b) / 2, b - 0.05]
    for j, t in enumerate(ts): img.paste(grab(clip, t), (x + j * (tw + 4), y))
    d.text((x, y + th + 6), f"{i:02d} · {sec.replace("→",">")}", fill=(255, 200, 61), font=F("SemiBold", 19))
    d.text((x, y + th + 32), f"{clip}  src {a:.2f}–{b:.2f}s{' (terbalik)' if rev else ''}", fill=(225, 225, 225), font=F("SemiBold", 16))
    d.text((x, y + th + 54), f"TL {t0:05.2f}–{t1:05.2f}s · {sp.replace("→",">").split(" (")[0][:30]}", fill=(160, 160, 160), font=F("SemiBold", 15))
img.save(sys.argv[1], quality=90); [os.remove(f"{E}/{f}") for f in os.listdir(E) if f.startswith("tmp_")]
