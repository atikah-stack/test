"""Caption-style mockups (talking-tour style) on Pn Sharifah frames + reference frames for comparison."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/s/472480194831/scratchpad"; M = f"{S}/tt_mock"; R = f"{S}/tt_ref"
YEL, WHT = (255, 231, 7), (255, 255, 255)
def mont(sz, w=900):
    f = ImageFont.truetype(f"{S}/engR3/Montserrat-VF.ttf", sz); f.set_variation_by_axes([w]); return f
SERIF = lambda sz: ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf", sz)
def line(img, y, parts, font, sha=200, blur=5):
    """parts: list of (text, colour). centred, soft black shadow like the reference."""
    d = ImageDraw.Draw(img); W = sum(d.textlength(t, font=font) for t, _ in parts); x = (1080 - W) / 2
    sh = Image.new("L", img.size, 0); ds = ImageDraw.Draw(sh); xx = x
    for t, _ in parts: ds.text((xx + 4, y + 6), t, font=font, fill=sha); xx += d.textlength(t, font=font)
    img.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))
    for t, c in parts: d.text((x, y), t, font=font, fill=c, stroke_width=1, stroke_fill=(0, 0, 0)); x += d.textlength(t, font=font)
def pin(img, x, y, sz=46):
    d = ImageDraw.Draw(img); d.ellipse([x, y, x + sz, y + sz], fill=(235, 50, 40)); d.polygon([(x + 6, y + sz * .7), (x + sz - 6, y + sz * .7), (x + sz / 2, y + sz * 1.45)], fill=(235, 50, 40)); d.ellipse([x + sz * .32, y + sz * .32, x + sz * .68, y + sz * .68], fill=WHT)
def confetti(img, cx, cy):
    import random; random.seed(3); d = ImageDraw.Draw(img); cols = [(255, 90, 160), (90, 200, 255), (130, 230, 90), (255, 200, 40), (170, 110, 255)]
    for i in range(16):
        x, y = cx + random.randint(-330, 330), cy + random.randint(-230, -40); d.rounded_rectangle([x, y, x + 22, y + 58], 11, fill=cols[i % 5])
fr = lambda t: Image.open(f"{M}/clean/s_{t}.png").convert("RGB")
out = []
im = fr("00.60"); line(im, 300, [("4 BILIK, 4 BILIK AIR", WHT)], mont(58)); line(im, 372, [("SIAP ADA", YEL)], mont(118)); line(im, 500, [("BILIK SOLAT!", WHT)], mont(76)); out.append((im, "Hook: kecil–BESAR–kecil"))
im = fr("05.60"); f = mont(62, 700); tw_ = ImageDraw.Draw(im).textlength("Selising, Pasir Puteh", font=f); pin(im, int((1080 - tw_ - 62) / 2) - 4, 322); line(im, 330, [("      ", WHT), ("Selising, Pasir Puteh", WHT)], f); out.append((im, "Lokasi: pin merah + teks"))
im = fr("09.40"); line(im, 330, [("BUKAN MAIN ", WHT), ("LUAS", YEL), (" RUANG TAMU", WHT)], mont(46)); out.append((im, "1 kata kunci kuning"))
im = fr("21.80"); line(im, 300, [("DAH JUMPA ", WHT), ("DAPUR", YEL), (" DAH!", WHT)], mont(60)); out.append((im, "Ayat ikut suara latar"))
im = fr("26.80"); line(im, 250, [("Nasi kerabu lauk solok lada,", WHT)], SERIF(58), 255, 9); line(im, 250, [("Nasi kerabu lauk solok lada,", WHT)], SERIF(58), 255, 3); line(im, 330, [("Harga dia korang teka dulu…", WHT)], SERIF(58), 255, 9); line(im, 330, [("Harga dia korang teka dulu…", WHT)], SERIF(58), 255, 3); out.append((im, "Pantun teaser harga (serif)"))
im = fr("31.00"); line(im, 300, [("BILIK AIR", WHT)], mont(58)); line(im, 372, [("EMPAT", YEL)], mont(130)); line(im, 512, [("YANG NI SIAP ", WHT), ("RAIN SHOWER", YEL)], mont(48)); out.append((im, "Typewriter pada kata besar"))
im = fr("35.20"); confetti(im, 540, 460); line(im, 420, [("HARGA ASAS BERMULA", WHT)], mont(52)); line(im, 486, [("RM384,000", YEL)], mont(124)); out.append((im, "Reveal harga + sticker"))
refs = [("003.0", "Rujukan: hook"), ("008.0", "Rujukan: lokasi"), ("014.0", "Rujukan: keluasan"), ("040.5", "Rujukan: ayat VO"), ("027.0", "Rujukan: pantun"), ("047.5", "Rujukan: typewriter"), ("072.5", "Rujukan: harga")]
tw, th = 360, 640; F = ImageFont.truetype(f"{S}/engS/Poppins-SemiBold.ttf", 22)
sheet = Image.new("RGB", (tw * 7, 2 * (th + 40) + 60), (14, 14, 14)); d = ImageDraw.Draw(sheet)
d.text((12, 14), "Atas: rujukan TikTok (Re Homeworks)   Bawah: mockup gaya sama pada footage Pn Sharifah (tanpa suara latar)", fill=(240, 240, 240), font=ImageFont.truetype(f"{S}/engS/Poppins-SemiBold.ttf", 28))
for i, (t, n) in enumerate(refs):
    r = Image.open(f"{R}/f_{t}.png").convert("RGB").crop((0, 0, 576, 980)).resize((tw, int(980 * tw / 576)))
    sheet.paste(r.crop((0, 0, tw, th)), (i * tw, 60)); d.text((i * tw + 8, 60 + th + 6), n, fill=(180, 180, 180), font=F)
for i, (im, n) in enumerate(out):
    im.save(f"{M}/mock_{i+1}.jpg", quality=92); sheet.paste(im.resize((tw, th)), (i * tw, 60 + th + 40)); d.text((i * tw + 8, 60 + 2 * th + 46), n, fill=(255, 200, 61), font=F)
sheet.save(f"{M}/MOCKUP_GAYA_TIKTOK.jpg", quality=88)
