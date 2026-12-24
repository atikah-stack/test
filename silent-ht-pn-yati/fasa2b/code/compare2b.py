"""Fasa 2B before/after: side by side, real speed then 1/2 speed (each frame shown twice, no interpolation)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
from compare import reader, encoder, font, YEL
from PIL import Image, ImageDraw
def sbs(a, b, out, ha, sa, hb, sb, title, slow=2, colb=None):
    pw, ph, top, bot = 540, 960, 190, 110; W, H = 2 * pw, ph + top + bot
    A = list(reader(["-i", a], pw, ph)); B = list(reader(["-i", b], pw, ph)); n = min(len(A), len(B))
    f0, f1, f2, f3 = font(30, 800), font(40, 800), font(26, 600), font(26, 600)
    enc = encoder(out, W, H)
    for mode, rep in (("Kelajuan sebenar", 1), ("Gerak perlahan ½ (bingkai diulang)", slow)):
        for k in range(n):
            for _ in range(rep):
                c = Image.new("RGB", (W, H), (18, 18, 18)); d = ImageDraw.Draw(c)
                c.paste(A[k], (0, top)); c.paste(B[k], (pw, top))
                d.text((W / 2, 34), title, font=f0, fill=(230, 230, 230), anchor="mm")
                d.text((pw / 2, 98), ha, font=f1, fill="white", anchor="mm"); d.text((pw / 2, 148), sa, font=f2, fill=(190, 190, 190), anchor="mm")
                d.text((pw * 1.5, 98), hb, font=f1, fill=colb or YEL, anchor="mm"); d.text((pw * 1.5, 148), sb, font=f2, fill=(190, 190, 190), anchor="mm")
                d.line((pw, top, pw, top + ph), fill=(18, 18, 18), width=4)
                d.text((W / 2, top + ph + 55), f"{mode}   ·   {k / 30:4.1f} s", font=f3, fill="white", anchor="mm")
                enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait(); print("sbs", out, n)
if __name__ == "__main__":
    a, b, out, ha, sa, hb, sb, title = sys.argv[1:9]
    sbs(a, b, out, ha, sa, hb, sb, title, colb=(255, 110, 90) if "--red" in sys.argv else None)
