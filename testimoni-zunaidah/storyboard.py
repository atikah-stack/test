# Storyboard contact sheet: bingkai sebenar (raw bersih + overlay) + mockup caption/grafik.
import subprocess, io, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '.')
OUT = sys.argv[1] if len(sys.argv) > 1 else 'storyboard'
F = 'assets/fonts/montserrat-latin-%d-normal.woff'
def font(w, s): return ImageFont.truetype(F % w, s)
RAW = 'assets/src/new/rawfull.mov'
OV = 'assets/src/ov/'
W, H = 1080, 1920
YEL = (255, 214, 0); WHITE = (255, 255, 255)

# Crop (x0,y0,w) pada raw 1080x1920 — tinggi = w*16/9
WIDE = (60, 440, 800)     # wide shot, subjek kiri-tengah
WIDE2 = (120, 560, 700)   # punch-in selang (sorok jump-cut)
CLOSE = (190, 470, 760)
HOOK1 = (210, 421, 700)
HOOK2 = (240, 463, 640)   # framing close (165.1-191.3 s)

def grab(src, t, crop=None, vf_extra=''):
    vf = []
    if vf_extra: vf.append(vf_extra)
    if crop:
        x, y, w = crop; h = round(w * 16 / 9)
        vf.append(f'crop={w}:{h}:{x}:{y}')
    vf.append(f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}')
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', src, '-frames:v', '1',
                        '-vf', ','.join(vf), '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGBA')

def grade(im):  # warm natural grade (mockup)
    r, g, b, a = im.split()
    r = r.point(lambda v: min(255, int(v * 1.04 + 3))); b = b.point(lambda v: int(v * 0.95))
    return Image.merge('RGBA', (r, g, b, a))

def gradient(im):
    g = Image.new('L', (1, H), 0)
    for y in range(H):
        g.putpixel((0, y), int(max(0, (y - 1150) / (H - 1150)) ** 1.4 * 200))
    blk = Image.new('RGBA', (W, H), (0, 0, 0, 255)); blk.putalpha(g.resize((W, H)))
    return Image.alpha_composite(im, blk)

def rich(d, x, y, text, f, center=True, shadow=True):
    # *kata* = kuning
    parts = []; on = False
    for i, p in enumerate(text.split('*')):
        if p: parts.append((p, YEL if i % 2 else WHITE))
    tw = sum(d.textlength(p, font=f) for p, _ in parts)
    cx = x - tw / 2 if center else x
    for p, c in parts:
        if shadow: d.text((cx + 3, y + 4), p, font=f, fill=(0, 0, 0, 150))
        d.text((cx, y), p, font=f, fill=c); cx += d.textlength(p, font=f)

def caption(im, lines):
    im = gradient(im); d = ImageDraw.Draw(im); f = font(600, 58)
    y0 = 1500 - 78 * len(lines)
    for i, l in enumerate(lines): rich(d, W / 2 - 40, y0 + i * 78, l, f)   # pusat sedikit ke kiri (zon UI kanan 180px)
    return im

def pill(d, xy, text, f, fill=(0, 0, 0, 170), fg=WHITE, r=22, pad=(28, 14)):
    tw = d.textlength(text, font=f); x, y = xy
    bb = f.getbbox(text); th = bb[3] - bb[1]
    d.rounded_rectangle((x - tw / 2 - pad[0], y - pad[1], x + tw / 2 + pad[0], y + th + pad[1] + 6), r, fill=fill)
    d.text((x - tw / 2, y - bb[1] + 3), text, font=f, fill=fg)

def g_hook(im, rating):
    d = ImageDraw.Draw(im)
    f1 = font(800, 66); f2 = font(800, 86)
    d.rounded_rectangle((110, 262, 900, 560), 26, fill=(0, 0, 0, 120))
    rich(d, 505, 290, 'SERVIS AFTER-SALES', f1)
    rich(d, 505, 380, 'MAHLIGAI IDAMAN,', f1)
    rich(d, 505, 470, 'KLIEN BAGI *11/10!*', f1)
    if rating:
        fr = font(800, 120); fs = font(700, 46)
        d.rounded_rectangle((610, 1150, 900, 1330), 30, fill=(255, 214, 0, 235))
        d.text((755 - d.textlength(rating, font=fr) / 2, 1162), rating, font=fr, fill=(20, 20, 20))
        d.text((745 - d.textlength('★★★★★', font=fs) / 2, 1145), '', font=fs, fill=(20, 20, 20))
    return im

def g_title(im, t1, t2=None, y=780, big2=False, box=False):
    d = ImageDraw.Draw(im); f = font(800, 112); f2 = font(800, 112) if big2 else font(600, 46)
    if box:
        tw = d.textlength(t1.replace('*',''), font=f); d.rounded_rectangle((500-tw/2-40, y-20, 500+tw/2+40, y+150), 34, fill=(0,0,0,150))
    rich(d, 500, y, t1, f)
    if t2: rich(d, 500, y + 130, t2, f2)
    return im

def g_flow(im, step):
    d = ImageDraw.Draw(im); f = font(700, 44); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
    labels = ['Lapor', 'Tindakan', 'Selesai']
    d.rounded_rectangle((110, 280, 900, 410), 30, fill=(0, 0, 0, 150))
    xs = [200, 480, 740]
    for i, (x, l) in enumerate(zip(xs, labels)):
        c = YEL if i == step else (WHITE if i < step else (255, 255, 255, 90))
        tw = d.textlength(l, font=f); d.text((x - tw / 2, 322), l, font=f, fill=c)
        if i == 2: d.text((x + tw / 2 + 8, 320), '✓', font=fs, fill=c)
        if i < 2: d.text(((x + tw / 2 + xs[i + 1] - d.textlength(labels[i + 1], font=f) / 2) / 2 - 22, 320), '→', font=fs, fill=WHITE if i < step else (255, 255, 255, 90))
    return im

def g_tag(im, text):
    d = ImageDraw.Draw(im); pill(d, (500, 300), text, font(600, 40)); return im

def g_end(im):
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 120)); im = Image.alpha_composite(im, dark)
    d = ImageDraw.Draw(im); f = font(700, 66)
    for i, l in enumerate(['Penyerahan kunci', 'bukan pengakhiran', '*perkhidmatan kami.*']):
        rich(d, 500, 700 + i * 88, l, f)
    logo = Image.open('assets/logo-mi.png').convert('RGBA'); logo.thumbnail((460, 320))
    im.alpha_composite(logo, (500 - logo.width // 2, 1080))
    return im

BE74 = 'transpose=2'
# (film_t, src, src_t, crop, vf, captions, graphic, label)
SHOTS = [
 (0.3, RAW, 179.1, HOOK1, '', ['Kalau *10 per 10*,'], lambda i: g_hook(i, None), 'S1 Hook · raw 02:59.1 · punch-in 1.00-1.08'),
 (2.6, RAW, 181.4, HOOK2, '', ['saya bagi *11*'], lambda i: g_hook(i, '11/10'), 'S1 Hook · raw 03:01.4 · rating 10/10 -> 11/10 + SFX'),
 (3.5, RAW, 159.8, WIDE, '', ['Tapi yang *surprise* elemen dia'], None, 'S2 · raw 02:39.8 (wide)'),
 (5.0, OV + 'copy_94BE.mov', 1.2, None, '', ['yang kita tak jangkalah'], None, 'S2 · OVERLAY copy_94BE (drone rumah) 3.80–6.60'),
 (8.6, RAW, 166.0, CLOSE, '', ['di luar jangkaan kita,'], None, 'S2 · raw 02:46.0 (close)'),
 (10.6, OV + 'IMG_3772.mov', 1.2, None, '', ['is *After-sales service* dia'], lambda i: g_title(i, '*After-sales*', 'service', 700, big2=True), 'S2 · OVERLAY IMG_3772 (rumah) 9.60–11.38 + tipografi'),
 (12.4, RAW, 224.4, WIDE, '', ['Kita tak *expect*,', 'kita kebiasaannya, biasa'], None, 'S3 · raw 03:44.4 (wide)'),
 (15.5, OV + 'IMG_7098.mov', 2.2, None, '', ['developer ni biasa', 'lepas *serah kunci*, that\'s it'], None, 'S3 · OVERLAY IMG_7098 (sambutan rumah baharu) 13.60–17.92'),
 (19.5, OV + 'IMG_7194.mov', 2.6, None, '', ['Bila kita cakap je,'], None, 'S4 · OVERLAY IMG_7194 (staf & Pn. Zunaidah) 17.92–22.46'),
 (21.6, OV + 'IMG_7194.mov', 4.7, None, '', ['tindakan tu diambil *cepat*'], lambda i: g_title(i, '*Tindakan pantas*', None, 820, box=True), 'S4 · teks "Tindakan pantas"'),
 (23.8, RAW, 262.8, WIDE, '', ['Hari ni ada *defect*,'], lambda i: g_flow(i, 0), 'S5 · raw 04:22.8 · grafik LAPOR'),
 (27.0, RAW, 267.0, WIDE2, '', ['esok lusa dah sampai dah,'], lambda i: g_flow(i, 1), 'S5 · raw 04:27.0 punch-in · TINDAKAN'),
 (28.8, RAW, 268.3, WIDE2, '', ['dah *siap* dah'], lambda i: g_flow(i, 2), 'S5 · raw 04:28.3 · SELESAI'),
 (30.6, OV + 'IMG_7115b.mov', 3.5, None, '', ['So, *something yang extra* lah'], lambda i: g_tag(i, 'Hadiah tilam rumah baharu'), 'S6 · OVERLAY IMG_7115b (hadiah tilam) 29.22–31.74'),
 (33.0, OV + 'IMG_7124.mov', 4.0, None, '', ['So, sangat-sangat *berpuas hati*'], None, 'S7 · OVERLAY IMG_7124 (foto kumpulan) 31.74–35.40'),
 (37.0, RAW, 205.2, WIDE2, '', ['memang *puas hati* betul'], None, 'S7 · raw 03:25.2 · slow push-in'),
 (39.5, OV + 'copy_BE74.mov', 2.5, None, BE74, [], g_end, 'END · copy_BE74 (drone) + teks penutup + logo'),
]

def build():
    tiles = []
    for ft, src, st, crop, vf, caps, gfx, label in SHOTS:
        im = grade(grab(src, st, crop, vf))
        if gfx: im = gfx(im)
        if caps: im = caption(im, caps)
        tiles.append((ft, im.convert('RGB'), label))
    # contact sheet 6 lajur
    tw, th = 300, 533; cols = 6; lab = 70
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (tw + 16) + 16, 110 + rows * (th + lab + 16)), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    d.text((16, 22), 'Testimoni Suami Pn. Zunaidah — Storyboard (cadangan, belum render) · 1080x1920 · 30 fps · ±41 s', font=font(700, 34), fill=WHITE)
    d.text((16, 66), 'Bingkai sebenar dari raw bersih "raw full iv" + overlay; grafik & caption = mockup', font=font(600, 24), fill=(190, 190, 190))
    fl = font(600, 17); fb = font(800, 26)
    for i, (ft, im, label) in enumerate(tiles):
        x = 16 + (i % cols) * (tw + 16); y = 110 + (i // cols) * (th + lab + 16)
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 92, y + 34), fill=(0, 0, 0)); d.text((x + 6, y + 3), f'{int(ft//60):02d}:{ft%60:04.1f}', font=fb, fill=YEL)
        words = label.split(' '); line = ''; ly = y + th + 6
        for w_ in words:
            if d.textlength(line + w_, font=fl) > tw: d.text((x, ly), line, font=fl, fill=(220, 220, 220)); ly += 21; line = ''
            line += w_ + ' '
        d.text((x, ly), line, font=fl, fill=(220, 220, 220))
        im.save(f'{OUT}/f{i:02d}.jpg', quality=88)
    sheet.save(f'{OUT}/storyboard.jpg', quality=90)

if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True); build()
