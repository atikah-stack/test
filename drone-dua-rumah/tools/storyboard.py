import sys, glob, re, json
from PIL import Image, ImageDraw, ImageFont
D, out = sys.argv[1], sys.argv[2]; J = json.load(open('timeline.json'))
RAW = {"d0162.mp4": "dji_fly_20260909_132556_0162 (…_video_d_logm.mov)", "d0157.mp4": "dji_fly_20260909_132234_0157", "d0156.mp4": "dji_fly_20260909_132142_0156"}
LBL = {"d0161.mp4": "0161 (depan-kiri, pagar)", "d0162.mp4": "0162 (banglo klien)", "d0157.mp4": "0157 · pin Rumah Mak", "d0156.mp4": "0156 (wide, satu pagar)"}
def shot(t):
    cur = [sh for sh in J['SHOTS'] if sh[2] <= t + 1e-6]
    lab = LBL.get(cur[-1][1].replace("r.mp4", ".mp4"), cur[-1][1]) if cur else "—"
    lk = J.get("LEAK")
    return lab + (" + light leak" if lk and lk[0] <= t <= lk[0] + lk[1] else "")
def scene(t):
    if t >= J['OUTRO'][0]: return "05 OUTRO", "outro khas (Drive) · 2.0 s", ("naik dari hitam + zoom, keluar fade" if J.get("VERSION") == "BREF" else "masuk zoom + kilau, keluar fade")
    REFV = J.get("VERSION") == "BREF"
    if t < 5.0: return "01 HOOK", shot(t), ("[ikon biru] : Dah besar panjang pun / nak berkepit…" if REFV else "DAH BESAR PANJANG PUN / NAK BERKEPIT DENGAN MAK!")
    if t < 7.0: return "02 PULLBACK", shot(t), "tiada teks"
    if t < 14.0: return "03 REVEAL + COUNTER", shot(t), ("SEKURANG-KURANGNYA, TAK PERLU TUNGGU RAYA UNTUK JENGUK MAK." if REFV else "Sekurang-kurangnya, tak perlu tunggu raya untuk jenguk mak.")
    return "04 WIDE + CLOSING", shot(t), "Dua rumah, satu pagar. ❤️"
at = lambda f: float(re.search(r'at-([0-9.]+)s', f).group(1))
fs = sorted(glob.glob(D + '/frame-*.png'), key=at)
W, H, pad, top, cols = 270, 480, 12, 74, 6
rows = (len(fs) + cols - 1) // cols
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16); fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
img = Image.new('RGB', (cols * W + (cols + 1) * pad, rows * (H + top + pad) + 80), (17, 17, 17)); d = ImageDraw.Draw(img)
d.text((pad, 14), f"DUA RUMAH, SATU PAGAR — STORYBOARD VERSI {J.get('VERSION','A')} ({len(J['SHOTS'])} footage) · {J['TOTAL']:.1f} s termasuk outro · 1080×1920 · 30 fps · TANPA AUDIO · frame sebenar", fill=(255, 255, 255), font=fb)
d.text((pad, 40), ("gaya reference TikTok: grade cerah & jelas · hook persepsi (ikon biru + outline hitam) · counter HURUF BESAR baris demi baris · dissolve 0.3 s · outro naik dari hitam" if J.get("VERSION") == "BREF" else "footage D-Log M → Rec.709 (natural warm) · slow motion 0.83× · dissolve 0.3 s antara shot"), fill=(180, 180, 180), font=fr)
for i, f in enumerate(fs):
    t = at(f); sc, clip, txt = scene(t)
    x = pad + (i % cols) * (W + pad); y = 80 + (i // cols) * (H + top + pad)
    d.text((x, y), sc, fill=(255, 212, 59), font=fb); d.text((x, y + 22), f"{t:05.2f} s · {clip}", fill=(150, 210, 255), font=fr)
    d.text((x, y + 40), (txt[:31] + "…") if len(txt) > 32 else txt, fill=(210, 210, 210), font=fr)
    img.paste(Image.open(f).convert('RGB').resize((W, H)), (x, y + top - 14))
img.save(out, quality=86); print(img.size, len(fs))
