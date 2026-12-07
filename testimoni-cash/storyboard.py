# Storyboard v3 Angle 03: bingkai SEBENAR dari komposisi HyperFrames (hyperframes snapshot), bukan mockup.
# Guna: python3 storyboard.py <folder snapshot> ; hasil storyboard/storyboard.jpg + storyboard/fNN.jpg
import sys, os, glob, re
from PIL import Image, ImageDraw, ImageFont
SNAP = sys.argv[1]; OUT = 'storyboard'; os.makedirs(OUT, exist_ok=True)
F = 'assets/fonts/montserrat-latin-%d-normal.woff'
def font(w, s): return ImageFont.truetype(F % w, s)
GOLD = (255, 200, 61); WHITE = (255, 255, 255)
LABELS = {
 0.2: 'S1 Hook · raw 08:51.3 · zoom lebih rapat (v3) + punch-in · "BINA RUMAH" masuk + SFX impak lembut',
 0.9: 'S1 Hook · 4 baris lengkap · headline & klien di tengah · tidak tutup muka/kopiah',
 2.0: 'S1 Hook · "kena berhati-hatilah" · hook fade-out 2.70-2.95',
 3.6: 'S2 · OVERLAY IMG_3102 (compactor) 3.30-6.03 · gred baharu · B-roll umum, tiada label tapak',
 5.0: 'S2 · GUNA WANG / SENDIRI pada "duit kita sendiri" + whoosh halus',
 6.8: 'S3 · raw 08:23.4 · A-roll wide "tapi bila cash ni"',
 8.6: 'S3 · OVERLAY IMG_3064 7.47-9.80 · crop: nama syarikat pihak ketiga tidak kelihatan · gred baharu',
 10.8: 'S3 · OVERLAY IMG_3089 (ganti IMG_4492) 9.80-11.90 · "stage ke mana" · gred baharu',
 12.3: 'S4 · raw 09:11.5 · wide',
 13.6: 'S4 · raw 09:13.1 close + push-in suspens · vignette · "BAYARAN DIBUAT,"',
 15.5: 'S4 · "PROGRESS DAH SAMPAI?" masuk pada "dah sampai stage ni"',
 16.6: 'S4 · denyut halus pada "Tapi sebenarnya tak sampai" · kekal A-roll (bukan footage projek)',
 18.6: 'S4 · raw 09:18.9 · punch-in · "Haa, banyak jadi..." · suasana serius',
 21.0: 'S5 · OVERLAY IMG_7111a (staf & Pn. Zunaidah berbual) 19.83-25.67 · mood tenang',
 24.0: 'S5 · KEPERCAYAAN (golden yellow, 98 px) 23.20-25.67 · serentak "ada trust"',
 26.5: 'S5b · OVERLAY IMG_3783 (ruang tamu siap) · "Tenang je"',
 28.5: 'S5b · raw 09:08.8 · wide',
 29.8: 'S5b · raw 09:10.4 · close',
 31.4: 'S6 · OVERLAY copy_94BE (drone rumah) · reveal sinematik · "dengan Mahligai"',
 33.5: 'S6 · raw 09:25.1 · kembali ke wajah klien: "betul-betul puas hati"',
 35.0: 'END · copy_BE74 (drone, diputar) · teks penutup masuk berperingkat',
 36.5: 'END · penutup penuh · tanpa logo, tanpa CTA',
 37.7: 'END · fade-out sinematik ke hitam (37.0-38.2)',
}
files = sorted(glob.glob(f'{SNAP}/frame-*.png'), key=lambda p: float(re.search(r'at-([\d.]+)s', p).group(1)))
tiles = []
for p in files:
    t = float(re.search(r'at-([\d.]+)s', p).group(1))
    if t not in LABELS: continue
    tiles.append((t, Image.open(p).convert('RGB'), LABELS[t]))
tw, th = 300, 533; cols = 6; lab = 72
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (tw + 16) + 16, 116 + rows * (th + lab + 16)), (24, 24, 24))
d = ImageDraw.Draw(sheet)
d.text((16, 20), 'Angle 03 · Bina Rumah Bayar Cash · Storyboard v3 (cadangan, BELUM final render) · 1080x1920 · 30 fps · 38.2 s', font=font(700, 32), fill=WHITE)
d.text((16, 66), 'Bingkai sebenar dari komposisi (potongan, overlay, grafik dan caption sebenar). Putih / golden yellow #FFC83D / hitam. Semua teks tengah X=540.', font=font(600, 23), fill=(190, 190, 190))
fl = font(600, 17); fb = font(800, 26)
for i, (t, im, label) in enumerate(tiles):
    x = 16 + (i % cols) * (tw + 16); y = 116 + (i // cols) * (th + lab + 16)
    sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
    d.rectangle((x, y, x + 112, y + 34), fill=(0, 0, 0)); d.text((x + 6, y + 3), f'{int(t//60):02d}:{t%60:04.1f}', font=fb, fill=GOLD)
    words = label.split(' '); line = ''; ly = y + th + 6
    for w_ in words:
        if d.textlength(line + w_, font=fl) > tw: d.text((x, ly), line, font=fl, fill=(220, 220, 220)); ly += 21; line = ''
        line += w_ + ' '
    d.text((x, ly), line, font=fl, fill=(220, 220, 220))
    im.save(f'{OUT}/f{i:02d}.jpg', quality=88)
sheet.save(f'{OUT}/storyboard.jpg', quality=90)
print(len(tiles), 'bingkai')
