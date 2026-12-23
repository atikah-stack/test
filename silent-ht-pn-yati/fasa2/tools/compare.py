"""Before/after comparison videos (side by side, PIL-composited, 30 fps, silent)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
from plan import *
S = "/tmp/claude-0/s/472480194831/scratchpad"; MASTER = S + "/yati_dl/raw silent ht.mov"
FB = S + "/engY/fonts/Montserrat-VF.ttf"
def font(sz, w=700):
    f = ImageFont.truetype(FB, sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
YEL = (255, 200, 61)

def reader(args, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error"] + args + ["-vf", f"fps=30,scale={w}:{h}:flags=lanczos,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        yield Image.frombytes("RGB", (w, h), b)

def encoder(path, W, H):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                             "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path], stdin=subprocess.PIPE)

def speed_compare(preview, log, out):
    pw, ph, top, bot = 540, 960, 170, 130; W, H = 2 * pw, ph + top + bot
    L = list(reader(["-ss", "3.0", "-t", f"{86.5 - 3.0:.3f}", "-i", MASTER], pw, ph))
    R = reader(["-i", preview], pw, ph); lg = json.load(open(log))
    enc = encoder(out, W, H); f1, f2, f3 = font(40, 800), font(30, 600), font(26, 600)
    last = L[-1]
    for k, r in enumerate(R):
        c = Image.new("RGB", (W, H), (18, 18, 18)); d = ImageDraw.Draw(c)
        l = L[k] if k < len(L) else last
        c.paste(l, (0, top)); c.paste(r, (pw, top))
        d.text((pw / 2, 52), "SEBELUM", font=f1, fill="white", anchor="mm"); d.text((pw / 2, 112), "Master 2× seragam", font=f2, fill=(200, 200, 200), anchor="mm")
        d.text((pw * 1.5, 52), "SELEPAS", font=f1, fill=YEL, anchor="mm"); d.text((pw * 1.5, 112), "Speed ramp Fasa 2", font=f2, fill=(200, 200, 200), anchor="mm")
        t = k / 30; ml = min(86.5, 3.0 + t); e = lg[min(k, len(lg) - 1)]; mr = e["m"]
        for x0, m, sp, done in ((0, ml, "2.0× asal", k >= len(L)), (pw, mr, f"{2 * e['v']:.1f}× asal", False)):
            y = top + ph + 34; d.rounded_rectangle((x0 + 30, y, x0 + pw - 30, y + 12), 6, fill=(70, 70, 70))
            u = (m - 3.0) / (86.5 - 3.0); d.rounded_rectangle((x0 + 30, y, x0 + 30 + max(12, u * (pw - 60)), y + 12), 6, fill=YEL)
            label = "Tamat  " + f"{(len(L)) / 30:.1f} s" if done else f"{t:5.1f} s   ·   {sp}"
            d.text((x0 + pw / 2, y + 58), label, font=f3, fill="white", anchor="mm")
        enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait(); print("speed compare", out, k + 1, "frames")

def refl_compare(clipA, clipB, out, a_m=(55.6, 58.95), slow=4):
    pw, ph, top, bot = 360, 640, 150, 90; W, H = 3 * pw, ph + top + bot
    M = list(reader(["-ss", f"{a_m[0]:.3f}", "-t", f"{a_m[1] - a_m[0]:.3f}", "-i", MASTER], pw, ph))
    A = list(reader(["-i", clipA], pw, ph)); B = list(reader(["-i", clipB], pw, ph))
    n = max(len(M), len(A), len(B)); f1, f2, f3 = font(30, 800), font(22, 600), font(24, 700)
    enc = encoder(out, W, H)
    heads = [("MASTER ASAL", "2× seragam"), ("DIPILIH", "Speed ramp, framing asal"), ("UJIAN CROP 1.08×", "Tidak berkesan")]
    for rep, mult in (("Kelajuan sebenar", 1), (f"Gerak perlahan ¼ untuk semakan", slow)):
        for k in range(n):
            c = Image.new("RGB", (W, H), (18, 18, 18)); d = ImageDraw.Draw(c)
            for j, seq in enumerate((M, A, B)):
                c.paste(seq[min(k, len(seq) - 1)], (j * pw, top))
                d.text((j * pw + pw / 2, 50), heads[j][0], font=f1, fill=YEL if j == 1 else "white", anchor="mm")
                d.text((j * pw + pw / 2, 96), heads[j][1], font=f2, fill=(200, 200, 200), anchor="mm")
            d.text((W / 2, top + ph + 46), rep, font=f3, fill="white", anchor="mm")
            for _ in range(mult): enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait(); print("refl compare", out)

if __name__ == "__main__":
    if sys.argv[1] == "speed": speed_compare(sys.argv[2], sys.argv[3], sys.argv[4])
    else: refl_compare(sys.argv[2], sys.argv[3], sys.argv[4])
