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
HOOK1 = (210, 337, 700)
HOOK2 = (240, 330, 640)   # framing close (165.1-191.3 s)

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

GOLD = (255, 200, 61)          # golden yellow #FFC83D (arahan klien)
BOX = (0, 0, 0, 212)           # kotak hitam 83%
YEL = GOLD

def topshade(im, h=760, a=150):
    g = Image.new('L', (1, H), 0)
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.6))
    blk = Image.new('RGBA', (W, H), (10, 14, 22, 255)); blk.putalpha(g.resize((W, H)))
    return Image.alpha_composite(im, blk)

def parts_of(text):
    return [(p, GOLD if i % 2 else WHITE) for i, p in enumerate(text.split('*')) if p]

def headline(im, lines, size, y, cx=500, gap=1.08):
    """Tajuk tebal gaya rujukan: Montserrat Black, putih/emas, bayang lembut kabur, tanpa kotak."""
    f = font(900, size)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    tx = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    for i, l in enumerate(lines):
        ps = parts_of(l); tw = sum(dt.textlength(p, font=f) for p, _ in ps); x = cx - tw / 2; yy = y + i * size * gap
        for p, c in ps:
            ds.text((x + 4, yy + 8), p, font=f, fill=(0, 0, 0, 170)); dt.text((x, yy), p, font=f, fill=c); x += dt.textlength(p, font=f)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    return Image.alpha_composite(im, tx)

def rich(d, x, y, text, f, center=True, shadow=False):
    ps = parts_of(text); tw = sum(d.textlength(p, font=f) for p, _ in ps)
    cx = x - tw / 2 if center else x
    for p, c in ps:
        if shadow: d.text((cx + 3, y + 4), p, font=f, fill=(0, 0, 0, 150))
        d.text((cx, y), p, font=f, fill=c); cx += d.textlength(p, font=f)

def caption(im, lines, y=1290):
    """Caption gaya rujukan: kotak gelap bucu bulat, Montserrat Bold putih, kata kunci emas."""
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font(700, 50)
    lh = 66; cx = W / 2 - 40
    tw = max(d.textlength(l.replace('*', ''), font=f) for l in lines)
    top = y - lh * (len(lines) - 1) / 2
    d.rounded_rectangle((cx - tw / 2 - 32, top - 14, cx + tw / 2 + 32, top + lh * len(lines) + 2), 16, fill=BOX)
    for i, l in enumerate(lines): rich(d, cx, top + i * lh, l.replace('*', ''), f)
    return Image.alpha_composite(im, ov)

def pill(im, xy, text, size=40, fg=WHITE, fill=BOX, w=700):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font(w, size)
    x, y = xy; tw = d.textlength(text.replace('*', ''), font=f)
    d.rounded_rectangle((x - tw / 2 - 28, y - 14, x + tw / 2 + 28, y + size + 18), 16, fill=fill)
    rich(d, x, y, text, f); return Image.alpha_composite(im, ov)

def g_hook(im, rating, pop=1.0):
    # 3 baris: SERVIS AFTER-SALES (putih, sederhana) / KLIEN BAGI (emas, lebih besar) / 11/10! (emas, paling besar, focal point)
    # rating: None = sebelum "saya bagi 11" (11/10 belum masuk); pop = skala animasi pop-up 11/10
    im = topshade(im, 820, 175)
    im = headline(im, ['SERVIS AFTER-SALES'], 62, 262)
    im = headline(im, ['*KLIEN BAGI*'], 94, 330)
    if rating:
        sz = round(178 * pop); im = headline(im, ['*11/10!*'], sz, 416 - (sz - 178) * 0.55)
    return im

def scrim(im, y0, y1):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((60, y0, 940, y1), 80, fill=150)
    blk = Image.new('RGBA', (W, H), (8, 12, 20, 255)); blk.putalpha(m.filter(ImageFilter.GaussianBlur(60)))
    return Image.alpha_composite(im, blk)

def g_title(im, t1, t2=None, y=780, size=118):
    lines = [t1] + ([t2] if t2 else [])
    im = scrim(im, y - 40, y + size * 1.08 * len(lines) + 30)
    return headline(im, lines, size, y)

def g_flow(im, step):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f = font(800, 44); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 42)
    labels = ['LAPOR', 'TINDAKAN', 'SELESAI']; xs = [205, 480, 760]
    d.rounded_rectangle((110, 280, 900, 400), 18, fill=BOX)
    dim = (255, 255, 255, 95)
    for i, (x, l) in enumerate(zip(xs, labels)):
        c = GOLD if i == step else (WHITE if i < step else dim)
        tw = d.textlength(l, font=f); d.text((x - tw / 2, 318), l, font=f, fill=c)
        if i == 2: d.text((x + tw / 2 + 8, 318), '✓', font=fs, fill=c)
        if i < 2:
            ax = (x + tw / 2 + xs[i + 1] - d.textlength(labels[i + 1], font=f) / 2) / 2 - 20
            d.text((ax, 318), '→', font=fs, fill=WHITE if i < step else dim)
    return Image.alpha_composite(im, ov)

def g_tag(im, text):
    # tag kecil premium: kotak hitam, garis emas nipis di kiri, teks putih SemiBold
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font(600, 34)
    tw = d.textlength(text, font=f); x0 = 500 - (tw + 64) / 2; y0 = 290
    d.rounded_rectangle((x0, y0, x0 + tw + 64, y0 + 66), 14, fill=BOX)
    d.rounded_rectangle((x0 + 16, y0 + 16, x0 + 22, y0 + 50), 3, fill=GOLD)
    d.text((x0 + 38, y0 + 14), text, font=f, fill=WHITE)
    return Image.alpha_composite(im, ov)

def g_end(im):
    im = Image.alpha_composite(im, Image.new('RGBA', (W, H), (0, 0, 0, 120)))
    return headline(im, ['PENYERAHAN KUNCI', 'BUKAN PENGAKHIRAN', '*PERKHIDMATAN KAMI.*'], 70, 780, gap=1.18)

BE74 = 'transpose=2'
# (film_t, src, src_t, crop, vf, captions, graphic, label)
SHOTS = [
 (0.3, RAW, 179.1, HOOK1, '', ['Kalau *10 per 10*,'], lambda i: g_hook(i, None), 'S1 Hook · raw 02:59.1 · headline pop-up · punch-in 1.00-1.08'),
 (2.6, RAW, 181.4, HOOK2, '', ['saya bagi *11*'], lambda i: g_hook(i, '11/10'), 'S1 Hook · raw 03:01.4 · "11/10" pulse + SFX impak (saya bagi 11)'),
 (3.5, RAW, 159.8, WIDE, '', ['Tapi yang *surprise* elemen dia'], None, 'S2 · raw 02:39.8 (wide)'),
 (5.0, OV + 'copy_94BE.mov', 1.2, None, '', ['yang kita tak jangkalah'], None, 'S2 · OVERLAY copy_94BE (drone rumah) 3.80–6.60'),
 (8.6, RAW, 166.0, CLOSE, '', ['di luar jangkaan kita,'], None, 'S2 · raw 02:46.0 (close)'),
 (10.6, OV + 'IMG_3772.mov', 1.2, None, '', ['is *After-sales service* dia'], lambda i: g_title(i, '*AFTER-SALES*', 'SERVICE', 640), 'S2 · OVERLAY IMG_3772 (rumah) 9.60–11.38 + tipografi'),
 (12.4, RAW, 224.4, WIDE, '', ['Kita tak *expect*,', 'kita kebiasaannya, biasa'], None, 'S3 · raw 03:44.4 (wide)'),
 (15.5, OV + 'IMG_7098.mov', 2.2, None, '', ['developer ni biasa', 'lepas *serah kunci*, that\'s it'], None, 'S3 · OVERLAY IMG_7098 (sambutan rumah baharu) 13.60–17.92'),
 (19.5, OV + 'IMG_7194.mov', 2.6, None, '', ['Bila kita cakap je,'], None, 'S4 · OVERLAY IMG_7194 (staf & Pn. Zunaidah) 17.92–22.46'),
 (21.6, OV + 'IMG_7194.mov', 4.7, None, '', ['tindakan tu diambil *cepat*'], lambda i: g_title(i, 'TINDAKAN', '*PANTAS*', 300, 130), 'S4 · teks "Tindakan pantas"'),
 (23.8, RAW, 262.8, WIDE, '', ['Hari ni ada *defect*,'], lambda i: g_flow(i, 0), 'S5 · raw 04:22.8 · grafik LAPOR'),
 (27.0, RAW, 267.0, WIDE2, '', ['esok lusa dah sampai dah,'], lambda i: g_flow(i, 1), 'S5 · raw 04:27.0 punch-in · TINDAKAN'),
 (28.8, RAW, 268.3, WIDE2, '', ['dah *siap* dah'], lambda i: g_flow(i, 2), 'S5 · raw 04:28.3 · SELESAI'),
 (30.6, OV + 'IMG_7115b.mov', 3.5, None, '', ['So, *something yang extra* lah'], lambda i: g_tag(i, 'Hadiah tilam rumah baharu'), 'S6 · OVERLAY IMG_7115b 29.22–31.74 · tag masuk 29.9 ("something")'),
 (33.0, OV + 'IMG_7124.mov', 4.0, None, '', ['So, sangat-sangat *berpuas hati*'], None, 'S7 · OVERLAY IMG_7124 (foto kumpulan) 31.74–35.40'),
 (37.0, RAW, 205.2, WIDE2, '', ['memang *puas hati* betul'], None, 'S7 · raw 03:25.2 · slow push-in'),
 (39.5, OV + 'copy_BE74.mov', 2.5, None, BE74, [], g_end, 'END · copy_BE74 (drone) + teks penutup (tanpa logo)'),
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
    d.text((16, 22), 'Testimoni Suami Pn. Zunaidah — Storyboard v3 (cadangan, belum render) · 1080x1920 · 30 fps · ±41 s', font=font(700, 34), fill=WHITE)
    d.text((16, 66), 'Tema v3: putih / golden yellow #FFC83D / hitam · Montserrat Black · caption putih dalam kotak hitam 83%. Bingkai sebenar dari raw bersih + overlay.', font=font(600, 24), fill=(190, 190, 190))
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
