#!/usr/bin/env python3
"""Mahligai Idaman - Standard House Tour Part 2 (Kok Lanas): 1080x1920, 25 fps, ~6:15.

Approved pieces kept exactly as in the 10 s preview (preview-10s.html): bathtub hook 0-3 s
(voice muted, music up), 0.3 s dissolve into Aisyah at 2.7 s, subtitle style.
assets/video/base.mp4 = presenter take cut by cuts_plan.py (prep.sh). Every time below is a SOURCE
second of the original take and is mapped to film time with T(). Layers, bottom to top:
presenter, B-roll / illustrations, top shade (hook only), graphics (room titles, info), subtitles.
Safe zone: top 250, bottom 400, left 100, right 180 -> text column x 180..900 centred on 540.
"""
import importlib.util, json, math, re

WHT, YEL, INK = "#FFFFFF", "#FFD43B", "#15171B"
HOOK_IN = 2.7          # base video starts under the hook's 0.3 s dissolve
FPS = 25

spec = importlib.util.spec_from_file_location("cp", "cuts_plan.py")
cp = importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)
KEEP, t = [], 0.0
for a, b, *_ in sorted(cp.REMOVE):
    if a > t: KEEP.append((t, a))
    t = b
if t < cp.SRC_DUR: KEEP.append((t, cp.SRC_DUR))
CUTS, acc = [], HOOK_IN
for a, b in KEEP:                       # prep.sh encodes each passage to whole frames (rounded up)
    CUTS.append({"src_in": a, "src_out": b, "film_in": round(acc, 3)})
    acc += math.ceil(round((b - a) * FPS, 3)) / FPS
FILM = round(acc, 2)


def T(src):
    for c in CUTS:
        if src < c["src_in"]:
            return c["film_in"]
        if src <= c["src_out"]:
            return round(c["film_in"] + src - c["src_in"], 3)
    return FILM


fmt = lambda x: f"{int(x // 60)}:{x % 60:04.1f}"

# ---------------- B-roll & illustrations (OVERLAY-PLAN.md) ----------------
# (id, file, film start, duration, kind)
OV = [
    ("bilik3", "video/ov-bilik3.mp4", T(24.5), 3.0, "v"),             # NEW: "sangat sesuai untuk anak kecil… dewasa pun tak ada masalah"
    ("ilkel", "img/ilustrasi-keluarga.jpg", T(39.1), round(T(42.45) - T(39.1), 3), "i"),  # NEW: "kita letak TV ni, menghadap gini lah"
    ("panning", "video/ov-panning.mp4", T(108.85), 5.05, "v"),
    ("kering2", "video/ov-kering2.mp4", T(121.6), 4.48, "v"),
    ("basah2", "video/ov-basah2.mp4", T(135.0), 3.76, "v"),          # crosses the 02:18 cut
    ("laundry", "video/ov-laundry.mp4", round(T(135.0) + 3.76, 3), 2.52, "v"),
    ("ilmaster", "img/ilustrasi-master.jpg", T(226.2), round(T(235.6) - T(226.2), 3), "i"),   # crosses 03:51
    ("ilward", "img/ilustrasi-wardrobe.jpg", T(271.0), round(T(275.9) - T(271.0), 3), "i"),
    ("master1", "video/ov-master1.mp4", T(285.9), 4.1, "v"),          # crosses 04:46 (biggest jump)
    ("master2", "video/ov-master2.mp4", T(342.4), 2.5, "v"),
    ("kering1", "video/ov-kering1.mp4", T(353.6), 3.45, "v"),         # crosses 05:54
    ("basah1", "video/ov-basah1.mp4", T(362.6), 3.7, "v"),            # crosses 06:03
    ("v3d", "img/visual-3d.png", T(397.4), round(T(406.0) - T(397.4), 3), "3d"),  # crosses 06:39
]
ov_html, ov_js = [], []
for oid, f, s, d, k in OV:
    if k == "v":
        ov_html.append(f'      <div class="ovl" id="w-{oid}"><video id="o-{oid}" class="full" src="assets/{f}" data-start="{s}" data-duration="{d}" '
                       f'data-media-start="0" data-track-index="2" muted playsinline></video></div>')
    elif k == "i":
        ov_html.append(f'      <div class="ovl clip" id="w-{oid}" data-start="{s}" data-duration="{d}"><img id="o-{oid}" class="full" src="assets/{f}" alt="" /></div>')
    else:
        ov_html.append(f'      <div class="ovl clip" id="w-{oid}" data-start="{s}" data-duration="{d}"><img class="full msbg" src="assets/{f}" alt="" />'
                       f'<img id="o-{oid}" class="msimg" src="assets/{f}" alt="" /></div>')
    ov_js.append(f'tl.fromTo("#w-{oid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "sine.inOut" }}, {s});')
    if k != "v":
        ov_js.append(f'tl.fromTo("#o-{oid}", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {d}, ease: "none" }}, {s});')
    ov_js.append(f'tl.to("#w-{oid}", {{ opacity: 0, duration: 0.3, ease: "sine.inOut" }}, {round(s + d - 0.3, 3)});')
# laundry follows basah2 directly: no fade between them
ov_js = [j for j in ov_js if not (j.startswith('tl.to("#w-basah2"') or j.startswith('tl.fromTo("#w-laundry"'))]

# 01:30-01:31 fix: 0.36 s cross-dissolves from the original frames just before each jump
# (my edit at 93.9 -> 97.6, and the source's own zoom jump at 98.96); audio and subtitles untouched
# dz1 starts 0.12 s early (holds the bathroom while base.mp4 switches shots, which it does a frame early)
DZ = [("dz1", round(T(97.6) - 0.12, 3), 0.48, 0.12), ("dz2", T(98.96), 0.36, 0.0)]
for did, s, d, hold in DZ:
    ov_html.append(f'      <div class="ovl" id="w-{did}"><video id="o-{did}" class="full" src="assets/video/{did}.mp4" data-start="{s}" data-duration="{d}" '
                   f'data-media-start="0" data-track-index="2" muted playsinline></video></div>')
    ov_js.append(f'tl.fromTo("#w-{did}", {{ opacity: 1 }}, {{ opacity: 0, duration: {round(d - hold, 2)}, ease: "sine.inOut" }}, {round(s + hold, 3)});')

# ---------------- audio ----------------
AUD = [
    f'      <audio id="bgm1" class="clip" src="assets/bgm/bed.mp3" data-start="0" data-duration="3.2" data-media-start="0" data-track-index="7" data-volume="0.3" data-fade-out="0.5"></audio>',
    f'      <audio id="bgm2" class="clip" src="assets/bgm/bed-long.mp3" data-start="2.7" data-duration="{round(FILM - 2.7, 2)}" data-media-start="2.7" data-track-index="8" data-volume="0.11" data-fade-in="0.5" data-fade-out="2.5"></audio>',
    '      <audio id="sx-pop" class="clip" src="assets/sfx/pop.mp3" data-start="0.25" data-duration="0.7" data-track-index="4" data-volume="0.12"></audio>',
    '      <audio id="sx-glitch" class="clip" src="assets/sfx/glitch.mp3" data-start="2.25" data-duration="0.48" data-track-index="5" data-volume="0.22"></audio>',
    '      <audio id="sx-wh" class="clip" src="assets/sfx/whoosh-short.mp3" data-start="2.62" data-duration="0.57" data-track-index="10" data-volume="0.1"></audio>',
    f'      <audio id="sx-reveal" class="clip" src="assets/sfx/whoosh-short.mp3" data-start="{round(T(320.35) - 0.25, 3)}" data-duration="0.57" data-track-index="6" data-volume="0.13"></audio>',
]

index = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {INK}; }}
      #root {{ position: relative; width: 100%; height: 100%; background: {INK}; font-family: Montserrat, sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .ovl {{ position: absolute; inset: 0; overflow: hidden; z-index: 2; }}
      .msbg {{ filter: blur(40px) brightness(.38); transform: scale(1.15); }}
      .msimg {{ position: absolute; left: 0; top: 560px; width: 1080px; height: 405px; object-fit: contain; }}
      #hookwrap {{ position: absolute; inset: 0; overflow: hidden; z-index: 3; }}
      .gl {{ mix-blend-mode: screen; opacity: 0; }}
      #gR {{ filter: url(#onlyR); }} #gC {{ filter: url(#onlyC); }}
      #shade {{ position: absolute; left: 0; right: 0; top: 0; height: 1000px; z-index: 4;
        background: linear-gradient(180deg, rgba(10,12,16,.55) 0%, rgba(10,12,16,.38) 35%, rgba(10,12,16,0) 100%); }}
      .grp {{ position: absolute; left: 180px; width: 720px; top: 330px; z-index: 5; display: flex; flex-direction: column; align-items: center; text-align: center; }}
      .hw {{ font-weight: 800; font-size: 66px; line-height: 1.06; color: {WHT}; white-space: nowrap; text-shadow: 0 3px 6px rgba(0,0,0,.5), 0 8px 26px rgba(0,0,0,.45); }}
      .hy {{ font-weight: 900; line-height: 1.02; color: {YEL}; white-space: nowrap; text-shadow: 0 3px 6px rgba(0,0,0,.5), 0 8px 26px rgba(0,0,0,.45); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{FILM}" data-width="1080" data-height="1920">
      <video id="base" class="clip full" src="assets/video/base.mp4" data-start="{HOOK_IN}" data-duration="{round(FILM - HOOK_IN, 2)}" data-media-start="0" data-track-index="1" playsinline data-has-audio="true" data-volume="1" data-fade-in="0.3" data-fade-out="0.4"></video>
{chr(10).join(ov_html)}
      <svg width="0" height="0" style="position:absolute"><filter id="onlyR"><feColorMatrix type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0"/></filter>
        <filter id="onlyC"><feColorMatrix type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0"/></filter></svg>
      <div id="hookwrap"><video id="hook" class="full" src="assets/video/hook.mp4" data-start="0" data-duration="3.0" data-media-start="0" data-track-index="3" muted playsinline></video>
        <video id="gR" class="full gl" src="assets/video/hook.mp4" data-start="0" data-duration="3.0" data-media-start="0" data-track-index="11" muted playsinline></video>
        <video id="gC" class="full gl" src="assets/video/hook.mp4" data-start="0" data-duration="3.0" data-media-start="0" data-track-index="12" muted playsinline></video></div>
      <div id="shade" class="clip" data-start="0" data-duration="3.0"></div>
      <div id="hk" class="grp clip" data-start="0" data-duration="3.0">
        <div class="hw" id="h1">SIAP ADA BATHTUB</div>
        <div class="hy" id="h2" style="font-size:80px;margin-top:8px">&amp; RUANG MANDI</div>
        <div class="hy" id="h3" style="font-size:94px">BERASINGAN!</div>
      </div>
      <div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{FILM}" data-track-index="9" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:6"></div>
{chr(10).join(AUD)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // approved hook (unchanged from the 10 s preview)
      tl.fromTo("#hook", {{ scale: 1.0 }}, {{ scale: 1.06, duration: 3.0, ease: "none" }}, 0);
      tl.to("#hook", {{ opacity: 0, duration: 0.3, ease: "sine.inOut" }}, 2.7);
      tl.to("#shade", {{ opacity: 0, duration: 0.3 }}, 2.7);
      [["#h1", 0.25], ["#h2", 0.6], ["#h3", 0.95]].forEach(([s, t]) => {{
        tl.set(s, {{ opacity: 0 }}, 0);
        tl.fromTo(s, {{ opacity: 0, scale: 0.7, y: 14 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.8)", immediateRender: false }}, t);
      }});
      tl.fromTo("#h3", {{ scale: 1 }}, {{ scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 1.9);
      tl.to("#hk", {{ opacity: 0, y: -12, duration: 0.3, ease: "power2.in" }}, 2.7);
      // NEW: 0.4 s cinematic glitch (RGB split + stepped jitter) just before the dissolve to Aisyah
      ["#gR", "#gC"].forEach(s => tl.fromTo(s, {{ scale: 1.0 }}, {{ scale: 1.06, duration: 3.0, ease: "none" }}, 0));
      [[2.25, 14, -14, 0], [2.31, -10, 12, 8], [2.37, 0, 0, 0], [2.43, 22, -18, -10], [2.51, 8, -6, 4], [2.59, 16, -12, 0], [2.65, 0, 0, 0]].forEach(([t, r, c, hx]) => {{
        const on = r !== 0 || c !== 0;
        tl.set("#hook", {{ opacity: on ? 0 : 1 }}, t);
        tl.set(["#gR", "#gC"], {{ opacity: on ? 1 : 0 }}, t);
        tl.set("#gR", {{ x: r }}, t); tl.set("#gC", {{ x: c }}, t);
        tl.set("#hk", {{ x: hx }}, t);
        tl.set("#hk > div", {{ textShadow: on ? `${{-r / 2}}px 0 rgba(255,40,80,.75), ${{r / 2}}px 0 rgba(0,220,255,.75), 0 3px 6px rgba(0,0,0,.5)` : "0 3px 6px rgba(0,0,0,.5), 0 8px 26px rgba(0,0,0,.45)" }}, t);
      }});
      // B-roll and illustrations
      {chr(10).join("      " + j for j in ov_js).lstrip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)

# ---------------- graphics ----------------
H, J, PLAN = [], [], []


def room(rid, src, title, accent_word=None, dur=3.6):
    """Reusable room title (upper third): yellow rule + white uppercase title, one word yellow."""
    s = T(src)
    words = title.split(" ")
    html = " ".join(f'<span class="y">{w}</span>' if w == accent_word else w for w in words)
    H.append(f'    <div class="room clip" id="{rid}" data-start="{s}" data-duration="{dur}"><i class="rule"></i><div class="rt">{html}</div></div>')
    J.append(f'tl.fromTo("#{rid}", {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, {s});')
    J.append(f'tl.fromTo("#{rid} .rule", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out", immediateRender: false }}, {round(s + 0.15, 3)});')
    J.append(f'tl.to("#{rid}", {{ opacity: 0, duration: 0.45, ease: "power1.in" }}, {round(s + dur - 0.45, 3)});')
    PLAN.append(("room", s, dur, title))


def info(iid, src_in, src_out, inner, steps=()):
    """Info card in the same upper slot (never at the same time as a room title)."""
    s, e = T(src_in), T(src_out)
    H.append(f'    <div class="info clip" id="{iid}" data-start="{s}" data-duration="{round(e - s, 3)}">{inner}</div>')
    J.append(f'tl.fromTo("#{iid}", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {s});')
    for sel, at in steps:
        J.append(f'tl.set("{sel}", {{ opacity: 0 }}, 0);')
        J.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, {T(at)});')
    J.append(f'tl.to("#{iid}", {{ opacity: 0, duration: 0.4, ease: "power1.in" }}, {round(e - 0.4, 3)});')
    PLAN.append(("info", s, round(e - s, 2), re.sub("<[^>]+>", " ", inner)))


def tag(tid, s, d, text):
    H.append(f'    <div class="tag clip" id="{tid}" data-start="{s}" data-duration="{d}">{text}</div>')
    J.append(f'tl.fromTo("#{tid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {s});')


CK = '<em>✓</em>'
# room titles (12), timed to the words that introduce each space
room("r-shared", 0.25, "SHARED BATHROOM", "BATHROOM")
room("r-bilik3", 14.8, "BILIK TIDUR 3", "3")
room("r-keluarga", 33.9, "RUANG KELUARGA", "KELUARGA")
room("r-bilik4", 44.9, "BILIK TIDUR 4", "4")
room("r-kering", 118.8, "DAPUR KERING", "KERING")
room("r-basah", 127.4, "DAPUR BASAH", "BASAH")
room("r-laundry", 142.79, "RUANG LAUNDRY", "LAUNDRY")
room("r-stor", 170.7, "STOR", "STOR")
room("r-master", 199.96, "MASTER BEDROOM", "BEDROOM")
room("r-closet", 249.8, "WALK-IN CLOSET", "CLOSET")
room("r-mbath", 280.6, "MASTER BATHROOM", "BATHROOM")
room("r-mandi", 320.4, "RUANG MANDI", "MANDI")

# informative graphics (minimal, same slot, same card)
info("i-tiles", 79.0, 86.5, f'<div class="it">FLOOR-TO-CEILING</div><div class="iy">WALL TILES</div><div class="is">Semua bilik air · full tile</div>')
info("i-sink", 131.6, 134.0, f'<div class="it">DOUBLE BOWL</div><div class="iy">KITCHEN SINK</div>')
info("i-top", 134.05, 138.4, f'<div class="it">KITCHEN TABLETOP</div><div class="dim"><i></i><span>10 KAKI</span><i></i></div>')
J.append(f'tl.fromTo("#i-top .dim i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, {T(134.4)});')
J.append('tl.set("#i-top .dim i", { scaleX: 0 }, 0);')
info("i-door", 155.5, 158.9, f'<div class="it">PINTU BELAKANG</div><div class="iy">SECURITY DOOR</div>')
info("i-plug", 216.3, 220.2, f'<div class="it">SOKET ELEKTRIK</div><div class="iy">KIRI &amp; KANAN</div><div class="is">Kepala katil · lampu tidur</div>')
info("i-mbath", 301.3, 310.0, f'<div class="ck">'
     f'<div class="ci" id="mb0">{CK}Toilet bowl one-piece</div><div class="ci" id="mb1">{CK}Bathtub</div>'
     f'<div class="ci" id="mb2">{CK}Floor-to-ceiling wall tiles</div><div class="ci" id="mb3">{CK}Sinki satu lubang</div></div>',
     [("#mb1", 301.9), ("#mb2", 302.5), ("#mb3", 307.4)])
info("i-mandi", 345.4, 351.2, f'<div class="ck">'
     f'<div class="ci" id="md0">{CK}Shower screen</div><div class="ci" id="md1">{CK}Shower head</div>'
     f'<div class="ci" id="md2">{CK}Shower niche</div><div class="ci" id="md3">{CK}Pili air</div></div>',
     [("#md1", 346.3), ("#md2", 347.4), ("#md3", 348.9)])
info("i-cta", 380.3, 397.2, f'<div class="cta"><div class="ct">MAHLIGAI IDAMAN</div>'
     f'<div class="ci" id="ct0">{CK}Bina Rumah Atas Tanah Sendiri</div>'
     f'<div class="ci" id="ct2">{CK}Pakej Bina Rumah Beserta Tanah</div></div>',
     [("#ct2", 394.4)])
info("i-end", 411.3, 416.75, f'<div class="it">ADA SOALAN?</div><div class="iy">KOMEN DI BAWAH</div>')

# labels on AI / 3D images (above the subtitle band)
for oid, f, s, d, k in OV:
    if k == "i":
        tag(f"t-{oid}", s, d, "Ilustrasi konsep ruang")
    if k == "3d":
        tag(f"t-{oid}", s, d, "Visual 3D rumah")

# ---------------- subtitles (verified transcript, SEMAKAN-v2.md) ----------------
SUBS = [
    (0.10, "Haa, **shared bathroom** beginilah. Senanglah."), (3.10, "Masuk pintu ni, boleh tubik kot ni."),
    (5.10, "Masuk kot ni, boleh tubik kot ni."), (6.90, "Jom, kita sambung pula house tour."), (8.50, "Ni adalah video **part 2** dah."),
    (14.80, "Ini adalah bilik tidur yang keberapa? Tengok."), (18.60, "Ni ada **4 bilik tidur**. Satu dijadikan bilik kucing."),
    (22.00, "Ada 3 lagi bilik. Ni adalah bilik yang **ketiga** lah."), (24.50, "Sangat sesuai lah untuk yang ada anak kecil kot."),
    (27.50, "Kalau untuk dewasa pun tak ada masalah kan sebabnya."), (29.70, "Saiz dia, ikut standard dewasa kita, 10 sebelas kaki, 12 kaki dah."),
    (33.90, "Jom, kita tubik pula. Bahagian **ruang keluarga** lah."), (37.20, "Siap dengan **soket**, tuan-puan."),
    (39.10, "Maksudnya, kita letak **TV** ni, menghadap gini lah."), (42.50, "Bertentangan dengan bilik tadi, bilik ni."),
    (44.90, "Bilik yang seterusnya ni."), (47.20, "Istimewanya tuan-puan, rumah ni kan,"),
    (49.80, "setiap bilik tidur dia ada **bilik air tersendiri**."), (53.20, "Memang sangat **privacy** lah."),
    (54.80, "Bilik air dia pun sama. Mari tengok dekat ni."), (58.90, "Memang comel, tuan-puan."),
    (61.00, "Memang orang kata, ada bajet kau-kau ni,"), (64.10, "sebabnya semua tandas dia upgrade, semua **full tile**."),
    (68.30, "Daripada bawah sampai ke atas, tuan-puan."), (71.20, "Jadi, sangat-sangat nampak **premium** lah sikit, orang kata, tuan-puan."),
    (74.10, "Kalau ada bajet sikit. Okey, cuba tuan-puan **komen** deh."), (77.00, "Kalau tuan-puan nak bina rumah ke,"),
    (78.40, "berbaloi dia upgrade tile ni dekat semua tandas?"),
    (84.60, "Dengan **shower niche** ni, ada toilet bowl."), (88.10, "Ada one-piece, sinki, dan tengok ni, kemas."),
    (91.20, "**Kemas-kemeng** tandas dia tu, tuan-puan."),
    (97.65, "Bilik tidur, saya review semua, tuan-puan,"), (100.40, "kecuali **master bedroom**."),
    (102.00, "Haa, master bedroom ni memang kena **stay tune** tau,"), (104.70, "sebab **comel duk oh, duk oh**."),
    (106.70, "Haa, saya tengok dekat bahagian **dapur**."), (108.80, "Haa, dapur ni dia **pecah ruang**. Haa, minat masak ni."),
    (112.60, "Haa, ada **dapur kering**. Haa, ni dapur kering."), (115.10, "Dan ini adalah bahagian **dapur basah**."),
    (118.80, "Kalau tuan-puan tengok dekat bahagian dapur kering dia ni,"), (121.60, "siap dah ada **kabinet**, ada **oven** apa semua ni."),
    (124.30, "Dia sedikit pula, tersusun comel."), (127.40, "Bahagian ruang dapur basah."),
    (129.90, "Untuk pakej Mahligai Idaman, kita memang bagi"), (132.30, "**sinki dua lubang** gini dah."),
    (134.00, "Lepas tu, kitchen tabletop kita bagi **sepuluh kaki** panjang lah."),
    (142.80, "Ini pula ada bahagian ruang **laundry** lah. Haa, laundry ni."),
    (146.60, "Kalau tuan-puan tengok, pemilihan tiles dia pun comel juga."), (150.60, "Haa, comel jugak, nak ke kebiru-biruan gitu."),
    (153.90, "Dan lengkap lah, pintu belakang pun ada,"), (155.70, "siap lagi pintu **security door** eh."),
    (157.40, "Kalau kita buat rumah, time kita pembinaan tu kita tak alert,"), (160.90, "sayang sikit laa."),
    (162.20, "Haa, kita habis banyak spend dah."), (163.70, "Tapi, ada benda-benda yang kita nak duduk kat rumah tu nanti"),
    (166.90, "tak **praktikal**. So, tak usah gitu lah."), (168.90, "Alright, jom. Seterusnya adalah bahagian **stor**."),
    (172.90, "Kalau nak simpan barang, kotok-kotok, macam-macam lah."), (176.50, "Dari kita duduk ni kan, ada satu stor lah, kecil sini."),
    (180.80, "Jadi bolehlah memuatkan barang-barang kita **jarang guna**"), (184.00, "dan sebagainya lah."),
    (185.70, "Haa, memang praktikal dah lah, orang kata."),
    (194.90, "Seterusnya pula ni, yang terakhir ni tuan-puan,"), (200.00, "**bilik tidur utama**. Haa, jom."),
    (203.30, "Kita tengok. Besar, tuan-puan, **bilik master** dia."), (207.30, "Besar sangat-sangat dah. Ni saiz dia."),
    (210.30, "Haa, **katil king** pun luas."), (212.30, "Haa, tengok ni. Kita jumpa benda yang paling special."),
    (216.30, "Sini ada **suis plug**. Sini ada suis plug."), (220.30, "Kalau dia install katil ni nanti,"),
    (223.30, "tujuan adalah tidak lain tidak bukan, nak letak **lampu tidur**."), (228.30, "Haa, ni **kanan** dan juga **kiri** kepala katil."),
    (234.30, "Inilah kelebihan eh, bila kita bina rumah atas tanah sendiri,"),
    (237.20, "ataupun rumah yang kita buat dengan **kontraktor** ikut cita rasa kita."), (241.30, "Haa, kita boleh **customise**."),
    (243.30, "Daripada perkara besar, sampai lah benda sekecil-kecilnya."), (246.30, "Haa, tu special dia. Ada plug lagi sini."),
    (249.30, "Haa, ni pula di bahagian **wardrobe**."), (252.30, "Kita beli rumah siap dah."),
    (255.30, "Beli rumah orang kata memang kita tak boleh request apa-apa."), (260.40, "Kita kena terima seadanya. Betul tak?"),
    (263.40, "Tapi kalau buat rumah dengan kontraktor lain"), (266.20, "ataupun buat rumah atas tanah sendiri ni, kita boleh **customise**."),
    (268.40, "Ini adalah ruang wardrobe."), (270.20, "Nanti kan kita boleh bayang dah,"),
    (271.80, "tuan rumah akan install wardrobe **mencecah siling**."), (274.80, "Memang sungguh-sungguh comel, tuan-puan."),
    (276.40, "Dan boleh letak banyak bahagian lah dah."), (278.40, "Haa, jom. Ni seterusnya ni adalah bahagian **tandas** dia."),
    (284.30, "Mari, mari, mari."), (289.30, "Dekat bahagian sini adalah ada satunya **bathtub**."),
    (294.30, "Kalau tandas lain mozek separas ceiling,"), (298.20, "tandas dari bilik master, apatah lagi. Betul tak?"),
    (301.30, "Haa, lengkap dengan satu **toilet bowl one-piece** sini."),
    (307.40, "Ada **sinki satu lubang** dekat bahagian sini lah, tuan-puan."),
    (310.20, "Jom tengok-tengok bahagian seterusnya ni pula. Tengok ni."), (314.20, "Mesti ingat setakat tu je tandas dia. **Tidok!**"),
    (317.30, "Haa, kita tutup pintu."), (320.40, "Haa, ni. Tempat bahagian mandi."),
    (323.40, "Dipisahkan dengan satu **shower screen** besar."), (327.30, "**Besar dabok**, tuan-puan."),
    (329.40, "Ni shower screen dia ni."), (331.30, "Haa, mari sini. Kita tengok dekat tempat bahagian mandi dia."),
    (335.40, "Haa, ni. **Memang!**"), (338.40, "Ada orang kata macam **ala-ala hotel** kita."),
    (342.40, "Okey, ruang bathtub, ruang mandi bahagian sini."), (345.40, "Ada lengkap dengan **shower head**, **shower niche**,"),
    (348.40, "dan juga satu **pili** dekat bahagian bawah dia lah."), (351.40, "Haa, saya kira rumah ni sangat-sangat **mewah**."),
    (356.40, "Memenuhi keinginan ataupun **cita rasa** pelanggan tu sendiri."), (360.40, "Sebabnya, sebelum dia buat tu, dia tahu dah."),
    (365.00, "Gapo cita rasa dia."), (366.40, "Lagu mana dia nak duduk rumah ni hari-hari."),
    (373.30, "Jadi, untuk anda semua,"), (375.30, "pekerja yang kerja kerajaan, yang kerja sendiri pun,"),
    (380.30, "boleh untuk **bina rumah atas tanah sendiri**."), (382.20, "Ataupun kalau tuan-puan masih lagi belum ada tanah,"),
    (385.30, "boleh datang untuk bertemu dengan pihak **Mahligai Idaman**"), (388.40, "untuk dapatkan **konsultasi** lah."),
    (390.40, "Kita buat rumah atas tanah sendiri pun boleh,"), (394.40, "dan juga **pakej bina rumah berserta tanah** pun boleh."),
    (397.40, "Rumah ni memang sangat-sangat comel."), (403.30, "Tengoklah keindahan keseluruhan **banglo** dia, tuan-puan."),
    (407.40, "Jadi, saya rasa sekadar ni dulu house tour kita. Lengkap."), (411.30, "Haa, kalau ada soalan boleh tanya dekat ruangan **komen**."),
    (414.40, "Kita jumpa di lain house tour."), (416.40, "Assalamualaikum. **Bye-bye**."),
]


def seg_of(src):
    for c in CUTS:
        if c["src_in"] - 0.3 <= src <= c["src_out"]:
            return max(src, c["src_in"]), c["src_out"]
    raise ValueError(f"subtitle at {src} falls in a removed passage")


cues = []
for i, (s, txt) in enumerate(SUBS):
    s, end = seg_of(s)
    e = min(SUBS[i + 1][0], end) if i + 1 < len(SUBS) else min(end, 417.95)   # clear before the original outro animation takes over
    fs = max(T(s), 2.85) if i == 0 else T(s)
    fe = T(e) - (0.04 if e == end else 0)
    html = "".join(f"<b>{x}</b>" if k % 2 else x for k, x in enumerate(txt.split("**")))
    html = re.sub(r"(\w+(?:-\w+)+)", r'<em class="nb">\1</em>', html)   # never break tuan-puan etc.
    cues.append(f'      <div class="cue clip" id="c{i}" data-start="{fs}" data-duration="{round(fe - fs, 3)}"><span>{html}</span></div>')
H.append('    <div class="subs">\n' + "\n".join(cues) + "\n    </div>")   # last child = top layer

SH = "text-shadow: 0 3px 6px rgba(0,0,0,.5), 0 8px 24px rgba(0,0,0,.45);"
CSS = f'''
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: Montserrat, sans-serif; color: {WHT}; }}
    .room {{ position: absolute; left: 180px; width: 720px; top: 330px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 14px; }}
    .room .rule {{ display: block; width: 90px; height: 6px; border-radius: 3px; background: {YEL}; box-shadow: 0 2px 8px rgba(0,0,0,.35); }}
    .room .rt {{ font-weight: 800; font-size: 64px; line-height: 1.04; letter-spacing: .02em; color: {WHT}; white-space: nowrap; {SH} }}
    .room .y {{ color: {YEL}; }}
    .info {{ position: absolute; left: 180px; width: 720px; top: 330px; display: flex; flex-direction: column; align-items: center; text-align: center; }}
    .it {{ font-weight: 800; font-size: 46px; line-height: 1.05; color: {WHT}; white-space: nowrap; {SH} }}
    .iy {{ font-weight: 900; font-size: 64px; line-height: 1.05; color: {YEL}; white-space: nowrap; margin-top: 4px; {SH} }}
    .is {{ font-weight: 600; font-size: 30px; color: {WHT}; margin-top: 10px; {SH} }}
    .dim {{ display: flex; align-items: center; gap: 16px; margin-top: 12px; }}
    .dim i {{ display: block; width: 160px; height: 5px; background: {YEL}; border-radius: 3px; position: relative; transform-origin: center; }}
    .dim i::before, .dim i::after {{ content: ""; position: absolute; top: -11px; width: 5px; height: 27px; background: {YEL}; border-radius: 2px; }}
    .dim i::before {{ left: 0; }} .dim i::after {{ right: 0; }}
    .dim span {{ font-weight: 900; font-size: 64px; color: {YEL}; {SH} }}
    .ck, .cta {{ display: flex; flex-direction: column; align-items: flex-start; gap: 12px; padding: 20px 28px; border-radius: 16px; background: rgba(12,14,18,.62); }}
    .ct {{ align-self: center; font-weight: 900; font-size: 40px; color: {YEL}; letter-spacing: .04em; margin-bottom: 4px; }}
    .ci {{ font-weight: 700; font-size: 34px; color: {WHT}; white-space: nowrap; display: flex; align-items: center; gap: 14px; }}
    .cta .ci {{ font-size: 30px; }}
    .ci em {{ font-style: normal; display: inline-flex; align-items: center; justify-content: center; width: 38px; height: 38px; border-radius: 50%; background: {YEL}; color: {INK}; font-weight: 900; font-size: 24px; flex: none; }}
    .tag {{ position: absolute; left: 180px; width: 720px; top: 1262px; text-align: center; font-weight: 600; font-size: 28px; color: rgba(255,255,255,.92); letter-spacing: .02em; {SH} }}
    .subs {{ position: absolute; left: 180px; width: 720px; top: 1330px; height: 170px; }}
    .cue {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; }}
    .cue span {{ display: inline-block; max-width: 720px; padding: 12px 20px; border-radius: 12px; background: rgba(0,0,0,.72); font-weight: 600; font-size: 40px; line-height: 1.3; color: #FFFFFF; }}
    .cue b {{ color: {YEL}; font-weight: 700; }}
    .cue em {{ font-style: normal; white-space: nowrap; }}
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

# no two upper-slot graphics at once
slots = sorted((s, s + d, n) for k, s, d, n in PLAN)
for (a1, b1, n1), (a2, b2, n2) in zip(slots, slots[1:]):
    assert a2 >= b1 - 0.05, f"upper-slot overlap: {n1!r} {fmt(a1)}-{fmt(b1)} vs {n2!r} {fmt(a2)}"
json.dump({"film": FILM, "plan": PLAN, "ov": [(o, s, d, k) for o, f, s, d, k in OV]}, open("plan.json", "w"), indent=1)
print("film", fmt(FILM), "subs", len(SUBS), "rooms", sum(1 for p in PLAN if p[0] == "room"), "info", sum(1 for p in PLAN if p[0] == "info"))
