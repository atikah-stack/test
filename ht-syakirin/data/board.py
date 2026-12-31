"""Papan visual (PDF) + kulit muka daripada bingkai SEBENAR video akhir."""
import sys, subprocess, numpy as np, cv2, json
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'data'); import srt as S
V = sys.argv[1]; NF = json.load(open('work/srcmap.json'))['NF']
def grab(k):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'select=eq(n\\,{k})', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (1080, 1920), out)
cover = grab(0); cover.save('deliverables/HT_SYAKIRIN_COVER.jpg', quality=95, subsampling=0)
ro = {r[2].split(' —')[0]: r for r in S.rooms}
def rk(n): a, b, _ = ro[n]; return int((a + b) / 2 * 30)
items = [(0, 'Hook 0–4 s (kulit muka)'), (180, 'Sari kata'), (140, 'B-roll A: pintu kaca (IMG_3733)'), (380, 'B-roll C: dron (DJI 0375)'),
         (265, 'Harga asas (DJI 0378)'), (335, 'Pelanggan + lokasi'), (540, 'Kiraan 2,187 kps'), (665, 'Ikon bilik'), (450, 'B-roll B: puncak bumbung'),
         (rk('Ruang Tamu'), 'Ruang Tamu'), (rk('Dapur'), 'Dapur'), (rk('Bilik Tidur Utama'), 'Bilik Tidur Utama'), (rk('Bilik Air 2'), 'Bilik Air 2'),
         (rk('Bilik Tidur 4'), 'Bilik Tidur 4'), (NF - 14, 'Penutup (sebelum pudar 0.35 s)')]
fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26); fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
tw, th, cols = 360, 640, 4; pages = []
for p0 in range(0, len(items), 8):
    pg = Image.new('RGB', (cols * (tw + 30) + 30, 2 * (th + 70) + 110), 'white'); d = ImageDraw.Draw(pg)
    d.text((30, 30), 'HT EN. SYAKIRIN — VERSI 01 — PAPAN VISUAL (bingkai sebenar video akhir)', fill='black', font=fb)
    for j, (k, lab) in enumerate(items[p0:p0 + 8]):
        x = 30 + (j % cols) * (tw + 30); y = 100 + (j // cols) * (th + 70)
        pg.paste(grab(k).resize((tw, th), Image.LANCZOS), (x, y)); d.text((x, y + th + 8), f'{lab}  ·  {k/30:.2f} s', fill='black', font=fnt)
    pages.append(pg)
# halaman pemangkasan kulit muka
pg = Image.new('RGB', pages[0].size, 'white'); d = ImageDraw.Draw(pg); d.text((30, 30), 'Semakan kulit muka: 9:16 · tengah 4:5 · tengah 3:4 (TikTok / Reels / FB)', fill='black', font=fb)
x = 30
for lab, (cw, ch) in (('9:16', (1080, 1920)), ('4:5', (1080, 1350)), ('3:4', (1080, 1440))):
    y0 = (1920 - ch) // 2; im = cover.crop((0, y0, cw, y0 + ch)); s = 1100 / 1920; im = im.resize((int(cw * s), int(ch * s)), Image.LANCZOS)
    pg.paste(im, (x, 110)); d.text((x, 110 + im.size[1] + 10), lab, fill='black', font=fb); x += im.size[0] + 40
pages.append(pg)
pages[0].save('deliverables/HT_SYAKIRIN_VISUAL_BOARD.pdf', save_all=True, append_images=pages[1:], resolution=150)
print('board', len(pages), 'halaman')
