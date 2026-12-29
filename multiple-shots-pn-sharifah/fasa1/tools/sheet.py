import sys, subprocess, json; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/472480194831/scratchpad"; P = S + "/shf/proxy"
F = ImageFont.truetype(S + "/engV2/fonts/Montserrat-VF.ttf", 18)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def frame(p, t, w=180, h=320):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", p, "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (w, h), b) if len(b) == w * h * 3 else Image.new("RGB", (w, h))
group, names, out = sys.argv[1], sys.argv[2].split(","), sys.argv[3]
N = 8; w, h = 180, 320; lab = 200
sheet = Image.new("RGB", (lab + N * w, len(names) * (h + 30) + 50), (16, 16, 16)); d = ImageDraw.Draw(sheet)
d.text((10, 12), group, font=F, fill="white")
for r, n in enumerate(names):
    p = f"{P}/{n}.mp4"; D = dur(p); y = 50 + r * (h + 30)
    d.text((10, y + 10), n, font=F, fill=(255, 200, 61)); d.text((10, y + 36), f"{D:.2f} s", font=F, fill="white")
    for k in range(N):
        t = min(D - 0.05, (k + 0.5) * D / N)
        sheet.paste(frame(p, t), (lab + k * w, y)); d.text((lab + k * w + 4, y + h + 4), f"{t:.2f}s", font=F, fill=(200, 200, 200))
sheet.save(out, quality=85); print(out)
