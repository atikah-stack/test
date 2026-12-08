import sys, glob, re, json
from PIL import Image, ImageDraw, ImageFont
D, out = sys.argv[1], sys.argv[2]; J = json.load(open('timeline.json'))
RAW = {"d0162.mp4": "dji_fly_20260909_132556_0162 (…_video_d_logm.mov)", "d0157.mp4": "dji_fly_20260909_132234_0157", "d0156.mp4": "dji_fly_20260909_132142_0156"}
def scene(t):
    if t >= J['OUTRO'][0]: return "05 OUTRO", "outro khas (Drive) · 2.0 s", "masuk zoom + kilau, keluar fade"
    if t < 5.0: return "01 HOOK", "0162 (banglo klien)", "DAH BESAR PANJANG PUN / NAK BERKEPIT DENGAN MAK!"
    if t < 7.0: return "02 PULLBACK", "0162 (palma masuk)", "tiada teks"
    if t < 14.0: return "03 REVEAL + COUNTER", "0157 · pin Rumah Mak", "Sekurang-kurangnya, tak perlu tunggu raya untuk jenguk mak."
    return "04 WIDE + CLOSING", "0156 (wide, satu pagar)", "Dua rumah, satu pagar. ❤️"
at = lambda f: float(re.search(r'at-([0-9.]+)s', f).group(1))
fs = sorted(glob.glob(D + '/frame-*.png'), key=at)
W, H, pad, top, cols = 270, 480, 12, 74, 6
rows = (len(fs) + cols - 1) // cols
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16); fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
img = Image.new('RGB', (cols * W + (cols + 1) * pad, rows * (H + top + pad) + 80), (17, 17, 17)); d = ImageDraw.Draw(img)
d.text((pad, 14), f"DUA RUMAH, SATU PAGAR — STORYBOARD · {J['TOTAL']:.1f} s termasuk outro · 1080×1920 · 30 fps · TANPA AUDIO · frame sebenar", fill=(255, 255, 255), font=fb)
d.text((pad, 40), "footage D-Log M → Rec.709 (natural warm) · slow motion 0.83× · dissolve 0.5 s antara shot", fill=(180, 180, 180), font=fr)
for i, f in enumerate(fs):
    t = at(f); sc, clip, txt = scene(t)
    x = pad + (i % cols) * (W + pad); y = 80 + (i // cols) * (H + top + pad)
    d.text((x, y), sc, fill=(255, 212, 59), font=fb); d.text((x, y + 22), f"{t:05.2f} s · {clip}", fill=(150, 210, 255), font=fr)
    d.text((x, y + 40), (txt[:31] + "…") if len(txt) > 32 else txt, fill=(210, 210, 210), font=fr)
    img.paste(Image.open(f).convert('RGB').resize((W, H)), (x, y + top - 14))
img.save(out, quality=86); print(img.size, len(fs))
