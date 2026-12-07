import sys, glob, re, json
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; J = json.load(open('parts/part2v3.json'))
SEGS = J['SEGS']; shots = J['shots']; scenes = J['scenes']; caps = J['captions']; PT = J['PT']
P2_0 = 160.06
def n2src(t):
    for s, e, o in SEGS:
        if o <= t < o + (e - s): return s + t - o
lab = [(s, c) for c, s, d in scenes if c.startswith('p3lbl')]
names = ["02 COFFEE BAR", "03 KITCHEN ISLAND", "04 CUSTOM KITCHEN", "05 LAUNDRY", "07 PANTRY", "08 KARAOKE (ilustrasi)", "10 MUJI BEDROOM"]
first = lambda w: [s for s, t in caps if w in t][0]
def scene_at(t):
    if t < 3: return "01 HOOK"
    nm = "02 COFFEE BAR"
    for (s, c), name in zip(sorted(lab), names):
        if t >= s - 0.2: nm = name
    pa = [s for c, s, d in scenes if c == 'p3lbl4'][0]
    if first('Tak perlu tambah') - 0.3 <= t < pa - 0.2: nm = "06 STOR (footage asal)"
    if first('Kita pun ada') - 0.2 <= t < first('kita akan tour') - 0.2: nm = "09 GOSOK BAJU (footage asal)"
    if t >= [s for c, s, d in scenes if c == 'p3spec'][0] - 0.2: nm = "11 6 BILIK"
    if t >= first('setakat inilah') - 0.2: nm = "12 TESTIMONI & PENUTUP"
    return nm
at_ = lambda f: float(re.search(r'at-([0-9.]+)s', f).group(1))
fs = sorted(glob.glob(D + 'frame-*.png'), key=at_)
W, H, pad, top, cols = 270, 480, 12, 96, 6
rows = (len(fs) + cols - 1) // cols
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
out = Image.new('RGB', (cols * W + (cols + 1) * pad, rows * (H + top) + (rows + 1) * pad + 70), (17, 17, 17)); d = ImageDraw.Draw(out)
d.text((pad, 16), f"PART 2 V3 (rev. 3, final refinement) — STORYBOARD · tempoh {int(PT // 60)}:{PT % 60:04.1f} · hook BAKAL ADA · tiada muzik · tiada outro · frame sebenar", fill=(255, 255, 255), font=fb)
d.text((pad, 42), "masa BARU (V3) · masa ASAL (Part 2 lama) · fail overlay (biru) atau footage asal owner", fill=(180, 180, 180), font=fr)
for i, f in enumerate(fs):
    t = at_(f); src = n2src(t)
    ot = f"{int((src - P2_0) // 60)}:{(src - P2_0) % 60:04.1f}" if src else "—"
    ov = [fl for st, dd, fl, ms, note in shots if st <= t < st + dd]
    c, r = i % cols, i // cols; x = pad + c * (W + pad); y = 70 + pad + r * (H + top + pad)
    d.text((x, y + 2), scene_at(t), fill=(255, 212, 59), font=fb)
    d.text((x, y + 26), f"baru {int(t // 60)}:{t % 60:04.1f}  ·  asal {ot}", fill=(230, 230, 230), font=fr)
    d.text((x, y + 46), ("overlay: " + ov[0].replace('karaoke-ilustrasi.png', 'karaoke (ilustrasi)').rsplit('.', 1)[0]) if ov else "owner (footage asal)",
           fill=(150, 210, 255) if ov else (200, 200, 200), font=fr)
    out.paste(Image.open(f).convert('RGB').resize((W, H)), (x, y + top - 26))
out.save(sys.argv[2], quality=85); print(out.size, len(fs))
