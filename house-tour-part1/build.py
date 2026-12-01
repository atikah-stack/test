#!/usr/bin/env python3
"""Mahligai Idaman - Standard House Tour Part 1 (Kok Lanas): 1080x1920, 25 fps, ~4:04.

assets/video/base.mp4 is the presenter take, already cut by prep.sh from cuts.json
(15 kept passages, alternate cuts punched in 6%). Every time below is written in SOURCE
seconds of the original take (as in the verified transcript) and mapped with T().
Layers, bottom to top: presenter, concept-illustration overlays, top shade, graphics
(headings, info, labels), subtitles.
Safe zone: top 250, bottom 400, left 100, right 180 -> text column x 180..900 centred on 540.
"""
import json, re

WHT, YEL, INK = "#FFFFFF", "#FFD43B", "#15171B"
CUTS = json.load(open("cuts.json"))
FILM = round(CUTS[-1]["film_in"] + CUTS[-1]["src_out"] - CUTS[-1]["src_in"], 3)


def T(src):
    """source second -> film second (inside a removed passage snaps to the next kept one)"""
    for c in CUTS:
        if src < c["src_in"]:
            return c["film_in"]
        if src <= c["src_out"]:
            return round(c["film_in"] + src - c["src_in"], 3)
    return FILM


# ---------- concept illustrations (AI images, labelled) ----------
# (id, image, source start, source end)
OVL = [
    ("teaser", "kucing", 2.55, 3.45),    # 0.9 s teaser during the hook
    ("porch", "porch", 56.45, 62.95),    # "saiznya besar ... muat dua kenderaan ... 20 kali 20 kaki"
    ("kucing", "kucing", 75.0, 80.45),   # after the real cat room is seen: "besar-besar bilik kucing dia ni"
    ("office", "office", 157.35, 163.4), # "dia nak jadikan mini office" (covers the cut after it)
]
ovl_html, ovl_js = [], []
# master shot (landscape 3D render): full width, whole house visible, over a blurred dark fill of itself
MS_IN, MS_OUT = T(14.30), T(18.20)   # "kalau kita tengok daripada luar ni, nampak macam biasa je design"
ovl_html.append(f'      <div id="ov-master" class="clip ovl" data-start="{MS_IN}" data-duration="{round(MS_OUT - MS_IN, 3)}">'
                f'<img class="full msbg" src="assets/img/master.png" alt="" /><img id="ms-img" class="msimg" src="assets/img/master.png" alt="" />'
                f'<div class="mstag">Visual 3D rumah</div></div>')
ovl_js.append(f'tl.fromTo("#ov-master", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "sine.inOut" }}, {MS_IN});')
ovl_js.append(f'tl.fromTo("#ms-img", {{ scale: 1.0 }}, {{ scale: 1.035, duration: {round(MS_OUT - MS_IN, 3)}, ease: "none" }}, {MS_IN});')
ovl_js.append(f'tl.to("#ov-master", {{ opacity: 0, duration: 0.45, ease: "sine.inOut" }}, {round(MS_OUT - 0.45, 3)});')
for oid, img, s, e in OVL:
    s, e = T(s), T(e)
    ovl_html.append(f'      <div id="ov-{oid}" class="clip ovl" data-start="{s}" data-duration="{round(e - s, 3)}">'
                    f'<img id="oi-{oid}" class="full" src="assets/img/{img}.jpg" alt="" /></div>')
    d = round(e - s, 3)
    if oid == "office":   # before -> after: wipe across the empty room
        ovl_js.append(f'tl.fromTo("#ov-{oid}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.9, ease: "power2.inOut" }}, {s});')
    else:
        ovl_js.append(f'tl.fromTo("#ov-{oid}", {{ opacity: 0 }}, {{ opacity: 1, duration: {0.15 if oid == "teaser" else 0.45}, ease: "sine.inOut" }}, {s});')
    ovl_js.append(f'tl.fromTo("#oi-{oid}", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {d}, ease: "none" }}, {s});')
    ovl_js.append(f'tl.to("#ov-{oid}", {{ opacity: 0, duration: {0.15 if oid == "teaser" else 0.45}, ease: "sine.inOut" }}, {round(e - (0.15 if oid == "teaser" else 0.45), 3)});')

# ---------- audio: presenter on the video, soft bed, a few quiet accents ----------
AUD = [f'      <audio id="bgm" class="clip" src="assets/bgm/bed.mp3" data-start="0" data-duration="{FILM}" data-track-index="7" data-volume="0.12"></audio>']


def sfx(name, f, at, d, v):
    AUD.append(f'      <audio id="sx-{name}" class="clip" src="assets/sfx/{f}.mp3" data-start="{T(at)}" '
               f'data-duration="{d}" data-track-index="{4 + len(AUD) % 3}" data-volume="{v}"></audio>')


for a in [("hook", "pop", 0.35, 0.7, 0.16), ("tz", "whoosh-short", 2.45, 0.57, 0.12), ("kps", "pop", 9.75, 0.7, 0.14),
          ("bilik", "click-soft", 32.15, 0.5, 0.14), ("cat", "sparkle", 45.9, 1.6, 0.12),
          ("porch", "whoosh-short", 56.35, 0.57, 0.12), ("kucing", "whoosh", 74.9, 0.57, 0.12),
          ("office", "whoosh", 157.25, 0.57, 0.12), ("solat", "pop", 214.5, 0.7, 0.12),
          ("pakej", "pop", 248.85, 0.7, 0.13), ("harga", "chime", 268.6, 1.5, 0.12), ("p2", "pop", 278.4, 0.7, 0.14)]:
    sfx(*a)

index = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {INK}; }}
      #root {{ position: relative; width: 100%; height: 100%; background: {INK}; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .ovl {{ position: absolute; inset: 0; overflow: hidden; z-index: 2; }}
      .msbg {{ filter: blur(40px) brightness(.38); transform: scale(1.15); }}
      .msimg {{ position: absolute; left: 0; top: 560px; width: 1080px; height: 405px; object-fit: contain; }}
      .mstag {{ position: absolute; left: 180px; width: 720px; top: 1000px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 600; font-size: 28px; color: rgba(255,255,255,.92); letter-spacing: .02em; text-shadow: 0 2px 6px rgba(0,0,0,.6); }}
      #shade {{ position: absolute; left: 0; right: 0; top: 0; height: 1000px; z-index: 3; pointer-events: none;
        background: linear-gradient(180deg, rgba(12,14,18,.5) 0%, rgba(12,14,18,.36) 30%, rgba(12,14,18,.14) 60%, rgba(12,14,18,0) 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{FILM}" data-width="1080" data-height="1920">
      <video id="base" class="clip full" src="assets/video/base.mp4" data-start="0" data-duration="{FILM}" data-media-start="0" data-track-index="1" playsinline data-has-audio="true" data-volume="1"></video>
{chr(10).join(ovl_html)}
      <div id="shade" class="clip" data-start="0" data-duration="{FILM}"></div>
      <div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{FILM}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
{chr(10).join(AUD)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in ovl_js).lstrip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)

# ---------- graphics ----------
H, J, BOXES = [], [], []
SAFE_TOP, SAFE_BOT, SAFE_L, SAFE_R = 250, 1520, 180, 900
HEAD_TOP = 330


def fit(text, size, k=0.7, maxw=700):
    lines = re.sub(r"<[^>]+>", "", text.replace("<br/>", "\n")).replace("&amp;", "&").split("\n")
    return int(min(size, maxw / (k * max(len(l) for l in lines))))


def pop(sel, at, d=0.45):
    J.append(f'tl.fromTo("{sel}", {{ opacity: 0, scale: 0.86, y: 12 }}, {{ opacity: 1, scale: 1, y: 0, duration: {d}, ease: "back.out(1.7)", immediateRender: false }}, {round(at, 3)});')
    J.append(f'tl.set("{sel}", {{ opacity: 0 }}, 0);')


def group(gid, s, e, inner, h):
    """s, e in source seconds; children with ids pop in by the caller"""
    s, e = T(s), T(e)
    BOXES.append((gid, HEAD_TOP, h))
    H.append(f'    <div class="grp clip" id="{gid}" data-start="{s}" data-duration="{round(e - s, 3)}" style="top:{HEAD_TOP}px">{inner}</div>')
    J.append(f'tl.to("#{gid}", {{ opacity: 0, y: -10, duration: 0.3, ease: "power1.in" }}, {round(e - 0.3, 3)});')
    return s


def head(gid, s, e, white, yellow, wsize=60, ysize=84, extra="", h=300):
    inner = (f'<div class="hw" id="{gid}w" style="font-size:{fit(white, wsize)}px">{white}</div>'
             f'<div class="hy" id="{gid}y" style="font-size:{fit(yellow, ysize)}px">{yellow}</div>{extra}')
    s2 = group(gid, s, e, inner, h)
    pop(f"#{gid}w", s2); pop(f"#{gid}y", s2 + 0.2)
    return s2


# hook: three lines, the presenter's own cold-open plays underneath (sizes measured to fit x 180..900)
HOOK1, HOOK2, HOOK3 = 47, 72, 84
s = group("hook", 0.30, 9.60,
          f'<div class="hw" id="hk1" style="font-size:{HOOK1}px;font-weight:800">BANGLO HAMPIR 3,000 KPS</div>'
          f'<div class="hy" id="hk2" style="font-size:{HOOK2}px;margin-top:10px">SIAP ADA BILIK</div>'
          f'<div class="hy" id="hk3" style="font-size:{HOOK3}px">KHAS KUCING!</div>', 300)
for sel, at in [("#hk1", 0.30), ("#hk2", 0.85), ("#hk3", 1.35)]:
    pop(sel, T(at), 0.42)
J.append(f'tl.fromTo("#hk3", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {T(3.6)});')

# floor area with count-up
s = head("kps", 9.70, 13.50, "KELUASAN RUMAH", '<span id="nkps">2,928</span> KPS', 58, 104,
         '<div class="sub" id="kpsn">± 3,000 kaki persegi</div>')
J.append(f'(() => {{ const o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: 2928, duration: 1.1, ease: "power3.out", immediateRender: false, '
         f'onUpdate: () => {{ document.querySelector("#nkps").textContent = Math.round(o.v).toLocaleString("en-US"); }} }}, {s + 0.2}); }})();')
pop("#kpsn", s + 0.8)

# fence
head("pagar", 22.60, 28.40, "LENGKAP DENGAN", "PAGAR KONKRIT", 56, 80, '<div class="sub" id="pagn">Depan · kiri · kanan · belakang</div>')
pop("#pagn", T(25.0))

# rooms grid (bilik air & harga are project info, not spoken)
ROOMS = [("4", "BILIK TIDUR", 32.15), ("4", "BILIK AIR", 33.0), ("1", "BILIK SOLAT", 34.65), ("1", "MINI OFFICE", 36.95)]
s = group("rooms", 32.10, 37.80, '<div class="hw" id="rmh" style="font-size:52px">RUMAH LENGKAP</div><div class="rg">' + "".join(
    f'<div class="rc" id="rm{i}"><b>{n}</b><span>{t}</span></div>' for i, (n, t, _) in enumerate(ROOMS)) + '</div>', 330)
pop("#rmh", s)
for i, (_, _, at) in enumerate(ROOMS):
    pop(f"#rm{i}", T(at), 0.4)

# cat room line
head("cat1", 45.85, 49.00, "1 DARIPADA 4 BILIK TIDUR", "BILIK KHAS KUCING", 46, 80)

# doors
head("door", 51.70, 55.30, "PINTU MASUK", "2 DAUN &amp; 1 DAUN", 56, 80)

# car porch (over the illustration)
s = head("porch", 56.45, 62.95, "CAR PORCH", "20&apos; × 20&apos;", 60, 112,
         '<div class="dim" id="pdim"><i></i><span>400 KPS</span><i></i></div><div class="sub" id="pn">Muat 2 kenderaan</div>', 420)
J.append(f'tl.fromTo("#pdim i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, {s + 0.6});')
J.append(f'tl.set("#pdim i", {{ scaleX: 0 }}, 0);')
pop("#pdim span", s + 0.9); pop("#pn", T(58.5))

head("pebble", 69.75, 72.45, "KEKEMASAN LANTAI", "PEBBLE WASH", 56, 84)
head("catrm", 75.00, 80.40, "KONSEP", "BILIK KHAS KUCING", 52, 84)
head("stor", 80.50, 88.10, "STOR", "MAKANAN &amp; PERALATAN<br/>KUCING", 60, 64)
head("wash", 93.00, 100.70, "WASH AREA", "&amp; LAUNDRY", 60, 88)
head("tandas", 101.50, 106.95, "TANDAS", "SIAP SHOWER HEAD", 60, 80)

# ventilation: mesh + soft moving air lines
s = head("vent", 114.45, 126.50, "PENGUDARAAN", "JARING VENTILASI", 56, 80,
         '<svg class="air" id="air" viewBox="0 0 600 220" width="600" height="220">'
         + "".join(f'<path d="M10 {40 + i * 70} C 160 {10 + i * 70}, 300 {80 + i * 70}, 590 {40 + i * 70}" />' for i in range(3)) + '</svg>', 520)
J.append(f'tl.fromTo("#air path", {{ strokeDashoffset: 0 }}, {{ strokeDashoffset: -600, duration: {round(T(126.5) - s, 2)}, ease: "none", immediateRender: false }}, {s});')
pop("#air", T(117.7))
head("court", 126.60, 131.90, "BOLEH DIJADIKAN", "COURTYARD", 56, 92)

head("enter", 143.85, 147.30, "MASUK RUMAH", "PINTU 1 DAUN", 56, 84)
head("office", 157.35, 163.40, "MINI OFFICE", "RUANG KERJA PERIBADI", 76, 64)
head("custom", 168.20, 174.15, "LAYOUT", "DICUSTOMIZE", 56, 92, '<div class="sub" id="cun">Bilik tidur · mini office · ruang solat</div>')
pop("#cun", T(171.2))
head("dining", 176.90, 179.45, "RUANG", "DINING", 56, 96)
head("family", 179.50, 184.35, "RUANG", "FAMILY AREA", 56, 96)
head("tamu", 188.65, 198.60, "RUANG TAMU", "MENERIMA TETAMU", 60, 80)
head("solat1", 201.85, 208.15, "PALING ISTIMEWA", "PRAYER ROOM", 56, 92)
head("solat2", 212.30, 218.45, "BILIK SOLAT KHAS", "± 10–12 ORANG", 60, 96, '<div class="sub" id="s2n">Kapasiti sekitar 10–12 orang</div>')
pop("#s2n", T(216.5))
head("wuduk", 220.25, 224.35, "TEMPAT WUDUK KHAS", "2 KEPALA PAIP", 56, 92)
head("bathg", 237.55, 242.35, "BILIK AIR", "TETAMU", 60, 96)

FIN = [("Shower niche", 246.8), ("Floor-to-ceiling wall tiles", 244.7)]   # listed in this order, pop as mentioned
s = group("finish", 242.40, 248.75, '<div class="hw" id="fnh" style="font-size:52px">KEMASAN BILIK AIR</div><div class="ck" id="fnbox">' + "".join(
    f'<div class="ci" id="fn{i}"><em>✓</em>{t}</div>' for i, (t, _) in enumerate(FIN)) + '</div>', 230)
pop("#fnh", s); pop("#fnbox", T(244.6), 0.35)
for i, (_, at) in enumerate(FIN):
    pop(f"#fn{i}", T(at), 0.4)

# sanitary fittings: STANDARD first, then (BY REQUEST) revealed when she says "siap request"
STD = [("Toilet bowl one-piece", 253.8), ("Bidet", 255.55), ("Sinki", 257.0), ("Shower head", 257.95), ("Pili air", 258.5)]
REQ = [("Paip sejuk &amp; panas", 260.8), ("Pili air sejuk &amp; panas", 263.8), ("Towel shelf", 266.55)]
s = group("pakej", 248.85, 268.45, '<div class="hw" id="pkh" style="font-size:46px">KELENGKAPAN SANITARI</div>'
          '<div class="hy" id="pky" style="font-size:60px">MAHLIGAI IDAMAN</div><div class="ck san" id="pkbox">'
          '<div class="cat" id="pkc1">STANDARD</div>' + "".join(f'<div class="ci sm" id="ps{i}"><em>✓</em>{t}</div>' for i, (t, _) in enumerate(STD))
          + '<div class="div" id="pkd"></div><div class="cat" id="pkc2">(BY REQUEST)</div>'
          + "".join(f'<div class="ci sm" id="pr{i}"><em>✓</em>{t}</div>' for i, (t, _) in enumerate(REQ)) + '</div>', 600)
pop("#pkh", s); pop("#pky", s + 0.2); pop("#pkbox", T(253.5), 0.35); pop("#pkc1", T(253.6), 0.35)
for i, (_, at) in enumerate(STD):
    pop(f"#ps{i}", T(at), 0.4)
pop("#pkd", T(259.1), 0.35); pop("#pkc2", T(259.15), 0.4)
for i, (_, at) in enumerate(REQ):
    pop(f"#pr{i}", T(at), 0.4)

s = head("info", 268.60, 278.25, "BANGLO 2,928 KPS", "RM483,120", 56, 116,
         '<div class="sub" id="ifp">Harga asas bermula</div><div class="sub sm2" id="ifr">4 bilik tidur · 4 bilik air · bilik solat · mini office</div>', 360)
pop("#ifp", s + 0.5); pop("#ifr", s + 1.0)

s = head("p2", 278.35, 287.0, "BILIK NI KE MANA?", "PART 2 · AKAN DATANG", 60, 74,
         '<div class="sub" id="p2n">💬 Komen dulu!</div>', 320)
pop("#p2n", T(281.25))

# "Ilustrasi konsep ruang" tag on every AI image (sits above the subtitle band)
for oid, img, a, b in OVL:
    a, b = T(a), T(b)
    BOXES.append((f"tag-{oid}", 1262, 50))
    H.append(f'    <div class="tag clip" id="tag-{oid}" data-start="{a}" data-duration="{round(b - a, 3)}">Ilustrasi konsep ruang</div>')
    J.append(f'tl.fromTo("#tag-{oid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {a});')

# ---------- subtitles (verified transcript; **word** = yellow keyword) ----------
SUBS = [
    (0.10, "Ha, cepat, cepat, cepat! Nak hujan, nak hujan, nak hujan!"),
    (1.80, "Ha, hari ni tuan-puan, saya berada di"), (4.10, "**Kok Lanas, Kelantan.**"),
    (5.50, "Kita nak review banglo. Allah!"), (7.25, "Besarnya, dekat dengan **3,000 kaki persegi** ni,"),
    (9.70, "yang berkeluasan **2,928 kps.**"), (13.55, "Dari segi dia, kalau kita tengok daripada luar ni,"),
    (15.30, "nampak macam biasa je design."), (17.25, "Tapi rumah ni memang **lengkap**, ha,"),
    (18.90, "untuk orang bina rumah atas tanah sendiri kan."), (20.95, "Lengkap dengan pagar."),
    (22.55, "Lengkap dengan **pagar konkrit** yang bahagian depan,"), (24.70, "**BRC** seluruh keliling alik belakang,"),
    (26.85, "tepi kiri kanan depan tu."), (28.55, "Okey, kat bahagian rumah ni sendiri,"),
    (30.50, "tengoklah design dia tuan-puan,"), (32.10, "yang mana ada **empat bilik tidur**,"),
    (34.60, "satu **bilik solat** dan satu lagi **mini office** dia."),
    (41.60, "Dan saya difahamkan,"), (43.25, "satu daripada bilik tu dijadikan"), (45.85, "**bilik kucing.**"),
    (47.05, "Bilik kucing dia khusus masuk sini."), (49.05, "Ni nak masuk ke rumah ni,"),
    (50.40, "antara dua pintu ni lah."), (51.75, "Pintu depan tu **dua daun**,"),
    (53.08, "dan ada pintu **satu daun** di bahagian sini lah."), (55.40, "Dan di kawasan **porch** ni,"),
    (56.48, "saiznya besar, tuan-puan."), (58.50, "Boleh muat **dua kenderaan** lah,"),
    (59.40, "yang mana keluasannya **20 kali 20 kaki.**"),
    (63.02, "Kita house tour dulu dekat bahagian bilik kucing ni."),
    (69.72, "Kekemasan lantai dia **pebble wash.**"), (71.55, "Okey, jom kita masuk."),
    (72.51, "Okey, ni bahagian **bilik kucing** dia."), (74.98, "Besar, besar-besar bilik kucing dia ni."),
    (77.70, "Di sini depan tu, ada satu macam"), (80.50, "**stor** lah kita kata. Stor."),
    (82.30, "Mungkin nak letak makanan kucing ke,"), (84.30, "peralatan-peralatan yang berkaitan"),
    (86.30, "dengan nak bela kucing kan."),
    (91.35, "Dekat bahagian sini pula ada kawasan **wash area.**"), (95.00, "Wash area dia ni."),
    (96.50, "Kalau buntu-buntu nak basuh kain pun boleh sini."), (99.55, "Macam **laundry** lah."),
    (100.80, "Lepas tu ada satu **tandas** lah,"), (101.95, "ukuran dalam empat, lima kaki gitu lah."),
    (104.40, "Siap dengan **shower head** juga."),
    (114.45, "Dari segi **pengudaraan** pun boleh kat sini."), (116.90, "Ha, ni tengok ni."),
    (117.65, "Dia pasang macam **jaring** gini, tuan-puan."), (120.40, "Jaring gini selesa lah,"),
    (122.15, "kalau untuk dari segi **ventilation**-nya"), (124.15, "bila kita bela kucing."),
    (126.60, "Ha, situ tu nak buat **courtyard** pun boleh tu."), (128.80, "Nampak lah, orang kata environment"),
    (130.80, "dekat bahagian kucing ni."),
    (132.25, "Okey, jom kita house tour rumah dia pula, lagu mana."), (134.72, "Okey, ni kita nak tour rumah ni pula."),
    (137.90, "**Pintu utama** situ."), (139.60, "Kita masuk situ ni,"), (141.20, "sebab hujan ni, hujan."),
    (143.15, "Kita masuk situ ni, okey. Pintu satu daun."), (145.40, "Assalamualaikum. Jom kita masuk."),
    (147.40, "Kalau kita masuk daripada bilik kucing tu tadi,"), (150.40, "terus masuk kita bertemu dengan"),
    (151.70, "bilik yang kecil comel ni."), (154.10, "Bilik kecil comel ni, kalau mengikut layout-nya,"),
    (157.10, "dia nak jadikan **mini office.**"),
    (161.20, "Boleh view ke **courtyard** tadi saya kata tu,"), (163.45, "dan juga tempat kucing lah."),
    (168.20, "Sebab dia **customize**, dia lengkap belaka."), (171.15, "Bilik tidurnya, mini office-nya, ruang solatnya."),
    (176.90, "Ni **dining** lah,"), (177.90, "sebab kita masuk kat pintu kecil tadi kan."),
    (179.50, "Sini dining, lepas tu sini **family area.**"), (182.40, "Tengok dengan lampu, kipasnya."),
    (186.40, "Bahagian **pintu utama.**"), (188.65, "Pintu utama ni, dan ini dah **ruang tamu** lah."),
    (190.65, "Maksudnya kalau tetamu mari,"), (192.60, "Hari Raya dan sebagainya,"),
    (194.60, "inilah tempat menerima tetamu."), (197.05, "Tempat berkumpul lah kita kata."),
    (198.65, "Dan paling istimewa ni, kalau tetamu mari ni,"), (201.85, "lengkap selalu dah dengan **prayer room.**"),
    (203.90, "Bukan ke apa, kalau jauh-jauh mari,"), (206.25, "nak tumpang sembahyang lah."), (208.20, "Nak sembahyang ke apa semua."),
    (209.50, "Boleh lah duduk kumpul sini."), (212.35, "Ruang sini tak besar sangat, tak kecil sangat."),
    (214.50, "Tapi selesa dah untuk sembahyang"), (216.45, "dalam **10–12 orang.**"),
    (218.50, "Lepas tu dilengkapi dengan ni,"), (220.25, "**tempat ambil air sembahyang** sekali."),
    (222.30, "Lengkap, ada **dua kepala paip.**"),
    (235.35, "Sekiranya nak tumpang bilik air,"), (236.70, "masuk rumah."),
    (237.55, "Tengoklah bilik air dia, tuan-puan."), (239.30, "Padahal bukan bilik air kat master bedroom pun kan."),
    (242.40, "Tapi tengok **shower head**-nya,"), (244.70, "mozek sampai atasnya,"),
    (246.80, "dengan **shower niche**-nya."), (248.80, "Kalau untuk pakej bina rumah"),
    (249.80, "dengan **Mahligai Idaman**, tuan-puan,"), (251.65, "untuk kelengkapan yang kita buat adalah,"),
    (253.75, "kita bagi **toilet bowl one-piece**,"), (255.50, "kita bagi **bidet**,"),
    (256.95, "**sinki** dan juga **shower head** ni lah."), (259.10, "Ni dia siap request ada"),
    (260.75, "paip **sejuk** dengan **panas** gini."), (263.75, "Lepas tu ada **pili** juga lah, okey."),
    (266.50, "Dan ada juga **towel shelf** ni lah."), (268.55, "Jadinya,"),
    (269.70, "memang sangat-sangat orang kata **praktikal** lah rumah ni,"), (272.85, "untuk yang suka menerima tetamu."),
    (274.85, "Ada bilik sembahyang,"), (276.35, "tandas dia pun dekat."),
    (278.35, "Ha, ni, ni bilik nak ke mana ni, tuan-tuan?"), (281.25, "Komen dulu."),
    (281.95, "Part two Aisyah sambung tour untuk rumah ni deh."), (285.10, "Biar Aisyah tengok dulu. **Bye!**"),
]
SUB_TOP, SUB_H = 1330, 170
BOXES.append(("subs", SUB_TOP, SUB_H))


def seg_of(src):
    for c in CUTS:
        if c["src_in"] - 0.3 <= src <= c["src_out"]:
            return max(src, c["src_in"]), c["src_out"]
    raise ValueError(f"subtitle at {src} is in a removed passage")


cues = []
for i, (s, t) in enumerate(SUBS):
    s, end = seg_of(s)
    e = min(SUBS[i + 1][0], end) if i + 1 < len(SUBS) else end
    fs, fe = T(s), T(e)
    html = "".join(f'<b>{x}</b>' if k % 2 else x for k, x in enumerate(t.split("**")))
    cues.append(f'      <div class="cue clip" id="c{i}" data-start="{fs}" data-duration="{round(fe - fs, 3)}"><span>{html}</span></div>')
H.append('    <div class="subs">\n' + "\n".join(cues) + '\n    </div>')   # last child = top layer

for bid, top, h in BOXES:
    assert SAFE_TOP <= top and top + h <= SAFE_BOT, (bid, top, h)

SH = "text-shadow: 0 2px 4px rgba(0,0,0,.5), 0 6px 20px rgba(0,0,0,.45);"
CSS = f'''
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: Montserrat, sans-serif; color: {WHT}; }}
    .grp {{ position: absolute; left: {SAFE_L}px; width: {SAFE_R - SAFE_L}px; display: flex; flex-direction: column; align-items: center; text-align: center; }}
    .hw {{ font-weight: 800; line-height: 1.06; letter-spacing: .005em; white-space: nowrap; color: {WHT}; {SH} }}
    .hy {{ font-weight: 900; line-height: 1.02; letter-spacing: -.005em; white-space: nowrap; color: {YEL}; margin-top: 4px; {SH} }}
    .paw {{ font-size: .7em; vertical-align: .1em; }}
    .sub {{ margin-top: 14px; font-weight: 600; font-size: 32px; color: {WHT}; white-space: nowrap; {SH} }}
    .sub.sm2 {{ font-size: 28px; margin-top: 8px; opacity: .95; }}
    .rg {{ display: grid; grid-template-columns: 330px 330px; gap: 14px; margin-top: 18px; }}
    .rc {{ display: flex; align-items: center; gap: 14px; padding: 12px 18px; border-radius: 14px; background: rgba(12,14,18,.62); }}
    .rc b {{ font-weight: 900; font-size: 54px; color: {YEL}; line-height: 1; }}
    .rc span {{ font-weight: 700; font-size: 29px; color: {WHT}; white-space: nowrap; }}
    .dim {{ display: flex; align-items: center; gap: 16px; margin-top: 14px; }}
    .dim i {{ display: block; width: 150px; height: 4px; background: {YEL}; border-radius: 2px; position: relative; transform-origin: center; }}
    .dim i::before, .dim i::after {{ content: ""; position: absolute; top: -10px; width: 4px; height: 24px; background: {YEL}; border-radius: 2px; }}
    .dim i::before {{ left: 0; }} .dim i::after {{ right: 0; }}
    .dim span {{ font-weight: 800; font-size: 44px; color: {WHT}; {SH} }}
    .air {{ margin-top: 22px; fill: none; stroke: rgba(255,255,255,.75); stroke-width: 5; stroke-linecap: round; stroke-dasharray: 60 40; filter: drop-shadow(0 2px 4px rgba(0,0,0,.4)); }}
    .ck {{ display: flex; flex-direction: column; align-items: flex-start; gap: 10px; margin-top: 18px; padding: 18px 28px; border-radius: 16px; background: rgba(12,14,18,.62); }}
    .ci {{ font-weight: 700; font-size: 34px; color: {WHT}; white-space: nowrap; display: flex; align-items: center; gap: 14px; }}
    .ci.sm {{ font-size: 28px; }}
    .ck.san {{ gap: 7px; padding: 16px 26px; }}
    .cat {{ font-weight: 800; font-size: 28px; letter-spacing: .12em; color: {YEL}; margin-bottom: 2px; }}
    .div {{ align-self: stretch; height: 2px; margin: 8px 0 4px; background: rgba(255,255,255,.35); }}
    .ci em {{ font-style: normal; display: inline-flex; align-items: center; justify-content: center; width: 38px; height: 38px; border-radius: 50%; background: {YEL}; color: {INK}; font-weight: 900; font-size: 24px; }}
    .tag {{ position: absolute; left: {SAFE_L}px; width: {SAFE_R - SAFE_L}px; top: 1262px; text-align: center; font-weight: 600; font-size: 28px; color: rgba(255,255,255,.92); letter-spacing: .02em; {SH} }}
    .subs {{ position: absolute; left: {SAFE_L}px; width: {SAFE_R - SAFE_L}px; top: {SUB_TOP}px; height: {SUB_H}px; }}
    .cue {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; }}
    .cue span {{ display: inline-block; box-sizing: border-box; max-width: 720px; padding: 12px 20px; border-radius: 12px; background: rgba(0,0,0,.72); font-weight: 600; font-size: 40px; line-height: 1.3; color: #FFFFFF; -webkit-font-smoothing: antialiased; }}
    .cue b {{ color: {YEL}; font-weight: 700; }}
'''
gfx = f'''<template>
  <style>{CSS}  </style>
  <div id="root" data-composition-id="gfx" data-width="1080" data-height="1920" data-duration="{FILM}">
{chr(10).join(H)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + j for j in J).lstrip()}
    window.__timelines["gfx"] = tl;
  </script>
</template>
'''
open("compositions/gfx.html", "w").write(gfx)
print("film", FILM, "subs", len(SUBS))
