"""Visual storyboard of the V2 preview: one frame per scene (mid-segment), hook first."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engV2")
import subprocess
from PIL import Image, ImageDraw, ImageFont
from plan import SEG, o_of_m, TOTAL
pv, out = sys.argv[1], sys.argv[2]
FB = "/tmp/claude-0/s/472480194831/scratchpad/engV2/fonts/Montserrat-VF.ttf"
def font(sz, w):
    f = ImageFont.truetype(FB, sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
items = [("HOOK RAYA (4.0 s)", 2.0, 0.0, 4.0, "Pop-up + lantunan halus")]
for a, b, sp, kind, scene, *_ in SEG:
    if kind == "hook": continue
    o0, o1 = o_of_m(a), o_of_m(b); items.append((scene, (o0 + o1) / 2, o0, o1, f"{2 * sp:.1f}× asal"))
pw, ph, cap, cols = 270, 480, 92, 6
rows = (len(items) + cols - 1) // cols
sheet = Image.new("RGB", (cols * pw, 70 + rows * (ph + cap)), (18, 18, 18)); d = ImageDraw.Draw(sheet)
d.text((cols * pw / 2, 36), "STORYBOARD PREVIEW V2 · Pn. Yati · 1080×1920 · 30 fps · tiada muzik/SFX", font=font(26, 800), fill="white", anchor="mm")
f1, f2 = font(16, 800), font(14, 600)
for k, (name, t, o0, o1, note) in enumerate(items):
    im = Image.open(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", pv, "-frames:v", "1", "-vf", f"scale={pw}:{ph}", "-f", "image2pipe", "-vcodec", "png", "-"],
                                   capture_output=True).stdout and __import__("io").BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", pv, "-frames:v", "1", "-vf", f"scale={pw}:{ph}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout))
    x, y = (k % cols) * pw, 70 + (k // cols) * (ph + cap)
    sheet.paste(im, (x, y))
    d.text((x + 8, y + ph + 8), f"{k + 1:02d}  {mm(o0)}–{mm(o1)}", font=f2, fill=(255, 200, 61))
    nm = name if len(name) <= 24 else name[:23].rstrip() + "…"
    d.text((x + 8, y + ph + 32), nm, font=f1, fill="white")
    nt = note if len(note) <= 30 else note[:29].rstrip() + "…"
    d.text((x + 8, y + ph + 58), nt, font=f2, fill=(180, 180, 180))
sheet.save(out, quality=88); print("storyboard", out, len(items))
