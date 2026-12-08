"""Side-by-side: a reference TikTok frame vs our frame, full frame + zoom on the text.
usage: python3 tools/compare_ref.py REF_PNG OUR_PNG X0 Y0 X1 Y1 OUT "title" "note1" "note2" ...   (crop box in 1080x1920 px)"""
import sys
from PIL import Image, ImageDraw, ImageFont
ref, ours, x0, y0, x1, y1, out, title, *notes = sys.argv[1:]
box = tuple(int(v) for v in (x0, y0, x1, y1))
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
r = Image.open(ref).convert("RGB").resize((1080, 1920), Image.LANCZOS)
o = Image.open(ours).convert("RGB")
W, H, ZW = 520, 924, 1060
zh = round(ZW * (box[3] - box[1]) / (box[2] - box[0]))
img = Image.new("RGB", (2 * W + 60, 74 + H + 30 + 2 * (zh + 40) + 26 * len(notes) + 20), (17, 17, 17)); d = ImageDraw.Draw(img)
d.text((20, 18), title, fill=(255, 255, 255), font=fb)
s = W / 1080
for k, (im, lab, col) in enumerate(((r, "REFERENCE TIKTOK", (170, 170, 170)), (o, "BAHARU (Versi B)", (255, 212, 59)))):
    x = 20 + k * (W + 20)
    d.text((x, 50), lab, fill=col, font=fr)
    img.paste(im.resize((W, H), Image.LANCZOS), (x, 74))
    d.rectangle([x + box[0] * s, 74 + box[1] * s, x + box[2] * s, 74 + box[3] * s], outline=(255, 70, 70), width=2)
y = 74 + H + 30
for im, lab, col in ((r, "zoom reference", (170, 170, 170)), (o, "zoom baharu", (255, 212, 59))):
    d.text((20, y), lab, fill=col, font=fr)
    img.paste(im.crop(box).resize((ZW, zh), Image.LANCZOS), (20, y + 26)); y += zh + 40
for n in notes:
    d.text((20, y), "• " + n, fill=(220, 220, 220), font=fr); y += 26
img.save(out, quality=90); print(out, img.size)
