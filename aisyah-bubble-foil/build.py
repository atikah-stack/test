# Fasa 2 (semakan 2) — Arah A "Smart Site HUD" — Aisyah, Aluminium Bubble Foil
# Jana index.html (HyperFrames) di atas master clean cut 57.44 s (assets/video/master.mp4, TIDAK diubah).
#   python3 build.py            (WIN=a,b python3 build.py  -> buang <video> di luar julat untuk pratonton julat)
# Tiada muzik / SFX. Audio = trek dialog master sahaja.
# Safe zone: atas >= 250 (UI), bawah <= 1470, lajur ikon kanan x > ~960 pada y 1000-1650.
# Cover crop: 1:1 = y 420-1500, 4:5 = y 285-1635 (lebar penuh).
import json, math, os, re, html
TOTAL = 57.44; FPS = 25

# ---------- masa (saat output) ----------
HOOK1 = 5.24
FOIL_IN, FOIL_OUT, FOIL_SRC = 6.72, 10.60, 0.40          # IMG_6991 (tutup swing kamera)
TIP0, TIP1 = 17.30, 19.60
B92_IN, B92_OUT, B92_SRC = 19.60, 25.60, 1.00            # IMG_6992 (tutup jump cut 19.88)
HERO_IN, HERO_OUT = 29.55, 39.70                          # ilustrasi teknikal
B93_IN, B93_OUT, B93_SRC = 39.70, 42.70, 0.30            # IMG_6993 (tutup 39.96 / 40.60 / 41.72)
WIPE = 0.45

# surihan setempat (data/ltrack.py): senarai titik per bingkai, koordinat @1080x1920
LT92 = json.load(open('data/lt6992.json'))   # bingkai 0 = src 1.00 s (output 19.60)
LTDM = json.load(open('data/ltdemo.json'))   # bingkai 0 = master 50.00 s

# ---------- SARI KATA (disemak dengan audio; masa daripada cap masa perkataan whisper atas audio clean cut) ----------
SUBS = [   # Bahasa Melayu standard yang mudah difahami (maksud asal dikekalkan); versi dialek asal: lihat git / LAPORAN-FASA2B
    (0.07, 2.39, 'Dinding rumah kita boleh pasang bata merah,'),
    (2.39, 5.24, 'tapi ramai tak tahu, panas juga masuk melalui <em>atap</em>.'),
    (5.60, 7.55, 'Haa, tengok ni. Apa benda ni?'),
    (7.55, 10.50, '<em>Aluminium&nbsp;Bubble&nbsp;Foil</em>, <span style="white-space:nowrap">tuan-puan</span>.'),
    (11.32, 13.34, 'Sesiapa yang nak bina rumah,'),
    (14.00, 17.20, 'dan rumah belum siap lagi, belum terlambat.'),
    (17.40, 19.80, 'Tips bina rumah supaya tak rasa <em>panas</em>.'),
    (20.04, 22.93, 'Atap ini pun membuatkan rumah rasa <em>panas</em>.'),
    (22.93, 25.52, 'Boleh pasang yang ini, kalau ada bajet,'),
    (25.52, 27.45, 'boleh pasang di seluruh kawasan.'),
    (27.45, 29.40, 'Tengok ni, sebelah sini dah penuh.'),
    (29.83, 32.61, 'Jadinya, <em>panas</em> dari luar itu'),
    (32.61, 34.50, 'boleh <em>dipantulkan semula</em>.'),
    (34.74, 37.63, 'Sedikit sebanyak boleh <em>kurangkan panas</em>'),
    (37.63, 40.55, 'dalam rumah <span style="white-space:nowrap">tuan-puan</span> melalui bumbung.'),
    (40.64, 42.59, '<em>Pasang</em> sekali semasa bina rumah,'),
    (42.59, 45.75, 'insyaAllah boleh kurangkan panas rumah <span style="white-space:nowrap">tuan-puan</span>.'),
    (45.80, 46.60, 'Ini tips ya.'),
    (46.70, 49.70, 'Sesiapa yang nak bina rumah, jangan lupa benda ini.'),
    (49.98, 50.60, 'Tunjuk sikit.'),
    (51.26, 53.94, 'Haa, ini dia. Kemas dan lengkap.'),
    (53.94, 57.40, 'Kita pasang <em>sebelum atap dipasang</em>.'),
]
for i in range(1, len(SUBS)): assert SUBS[i][0] >= SUBS[i-1][1] - 1e-6, SUBS[i]

# ---------- label AR tersurih: (id, t_in, t_out, senarai_trek, bingkai0_masa, teks, sisi) ----------
AR = [
    ('a1', 20.15, 23.20, LT92[0], B92_IN, 'ATAP GENTING', 'd'),
    ('a2', 21.05, 25.30, LT92[1], B92_IN, 'KEKUDA KELULI', 'u'),
    ('a3', 23.35, 25.30, LT92[2], B92_IN, 'ALUMINIUM BUBBLE FOIL', 'l'),
    ('d1', 52.10, 56.30, LTDM[0], 50.0, 'ALUMINIUM BUBBLE FOIL', 'l'),
    ('d2', 52.50, 56.20, LTDM[1], 50.0, 'ATAP GENTING', 'u'),
]

def ar_html():
    out = []
    for id_, a, b, trk, t0, txt, side in AR:
        out.append(f'      <div id="{id_}" class="clip arw {side}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="30">'
                   f'<div class="pin"><span class="ring"></span><span class="core"></span></div><div class="lead"></div><div class="arc">{txt}</div></div>')
    return '\n'.join(out)

def ar_js():
    js = []
    for id_, a, b, trk, t0, txt, side in AR:
        i0 = round((a - t0) * FPS); i1 = min(len(trk) - 1, round((b - t0) * FPS))
        js.append(f'      tl.set("#{id_}", {{ x: {trk[i0][0]:.1f}, y: {trk[i0][1]:.1f} }}, {a:.3f});')
        for i in range(i0 + 1, i1 + 1):
            js.append(f'      tl.to("#{id_}", {{ x: {trk[i][0]:.1f}, y: {trk[i][1]:.1f}, duration: 0.04, ease: "none" }}, {t0 + (i-1)/FPS:.3f});')
        xp, yp = {'r': (0, -50), 'l': (-100, -50), 'u': (-50, -100), 'd': (-50, 0)}[side]
        sc = 'scaleX' if side in 'rl' else 'scaleY'
        js.append(f'      tl.fromTo("#{id_} .pin", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(2.2)" }}, {a:.3f});')
        js.append(f'      tl.fromTo("#{id_} .lead", {{ {sc}: 0 }}, {{ {sc}: 1, duration: 0.22, ease: "power2.out" }}, {a+0.10:.3f});')
        js.append(f'      tl.fromTo("#{id_} .arc", {{ opacity: 0, xPercent: {xp}, yPercent: {yp}, scale: 0.94 }}, {{ opacity: 1, xPercent: {xp}, yPercent: {yp}, scale: 1, duration: 0.3, ease: "power3.out" }}, {a+0.20:.3f});')
        js.append(f'      tl.fromTo("#{id_} .ring", {{ scale: 0.6, opacity: 0.8 }}, {{ scale: 2.2, opacity: 0, duration: 1.2, ease: "sine.out", repeat: {max(0, int((b-a)/1.2)-1)} }}, {a:.3f});')
        js.append(f'      tl.to("#{id_}", {{ opacity: 0, duration: 0.2 }}, {b-0.2:.3f});')
    return '\n'.join(js)

# ---------- ILUSTRASI TEKNIKAL 2.5D (viewBox 1080x760, diletak y 236-996) ----------
def s(x): return 480 - 0.30 * (x - 40)
XA, XB = 40, 1000
DX, DY = 26, -18                              # vektor kedalaman 2.5D
def pts(*p): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)
def slab(o0, o1, front, top, side, x0=XA, x1=XB, extra=''):
    f = pts((x0, s(x0)+o0), (x1, s(x1)+o0), (x1, s(x1)+o1), (x0, s(x0)+o1))
    t = pts((x0, s(x0)+o0), (x1, s(x1)+o0), (x1+DX, s(x1)+o0+DY), (x0+DX, s(x0)+o0+DY))
    e = pts((x1, s(x1)+o0), (x1+DX, s(x1)+o0+DY), (x1+DX, s(x1)+o1+DY), (x1, s(x1)+o1))
    return f'<polygon points="{t}" fill="{top}"/><polygon points="{e}" fill="{side}"/><polygon points="{f}" fill="{front}" {extra}/>'

def wavy(x0, y0, x1, y1, amp=7, waves=4.5, n=60):
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    p = []
    for i in range(n+1):
        t = i/n; w = amp*math.sin(t*waves*2*math.pi)*min(1, (1-t)*6)
        p.append(f'{x0+dx*t+nx*w:.1f},{y0+dy*t+ny*w:.1f}')
    return 'M' + ' L'.join(p)

SUN = (130, 92)
RAYX = (330, 470, 610)
REFX = (420, 580, 740)
def svg_hero():
    g = []
    # ruang rumah (kotak perspektif)
    g.append(f'<g id="xs-room"><rect id="room" x="{XA}" y="628" width="{XB-XA}" height="132" fill="rgba(255,120,48,.30)"/>'
             f'<polygon points="{pts((XA,628),(XA+DX,628+DY),(XB+DX,628+DY),(XB,628))}" fill="rgba(255,255,255,.05)"/>'
             f'<path d="M{XA},628 L{XA},760 M{XB},628 L{XB},760 M{XB},628 L{XB+DX},{628+DY} L{XB+DX},760" stroke="rgba(255,255,255,.55)" stroke-width="3" fill="none"/></g>')
    # siling
    g.append('<g id="xs-ceil">' + f'<polygon points="{pts((XA,612),(XB,612),(XB+DX,612+DY),(XA+DX,612+DY))}" fill="#E3E7EB"/>'
             f'<polygon points="{pts((XB,612),(XB+DX,612+DY),(XB+DX,628+DY),(XB,628))}" fill="#9AA3AC"/>'
             f'<rect x="{XA}" y="612" width="{XB-XA}" height="16" fill="#C3C9CF"/></g>')
    # kekuda (belakang pudar + hadapan)
    webs = [((300, s(300)+100), (300, 600)), ((560, s(560)+100), (560, 600)), ((820, s(820)+100), (820, 600)),
            ((300, 600), (560, s(560)+100)), ((560, 600), (820, s(820)+100)), ((820, 600), (980, s(980)+100))]
    back = ''.join(f'<line x1="{a[0]+DX}" y1="{a[1]+DY}" x2="{b[0]+DX}" y2="{b[1]+DY}"/>' for a, b in webs)
    front = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in webs)
    g.append(f'<g id="xs-truss"><g stroke="#4E9FB2" stroke-opacity=".35" stroke-width="9" stroke-linecap="round">{back}</g>'
             + slab(86, 100, '#4E9FB2', '#7CC3D3', '#3B7F8F', x0=70)
             + f'<polygon points="{pts((60,600),(XB,600),(XB,612),(60,612))}" fill="#4E9FB2"/>'
             + f'<polygon points="{pts((60,600),(XB,600),(XB+DX,600+DY),(60+DX,600+DY))}" fill="#7CC3D3"/>'
             + f'<g stroke="#4E9FB2" stroke-width="10" stroke-linecap="round">{front}</g></g>')
    # foil (lapisan aluminium + gelembung)
    bub = ''.join(f'<circle cx="{x:.1f}" cy="{s(x)+77:.1f}" r="3.3"/>' for x in range(XA+6, XB-2, 9))
    g.append('<g id="xs-foil">' + slab(70, 84, 'url(#foilG)', '#DDE3E8', '#8E98A2')
             + f'<g fill="rgba(255,255,255,.55)" stroke="rgba(120,132,144,.85)" stroke-width="1">{bub}</g>'
             + f'<polyline points="{pts((XA, s(XA)+73),(XB, s(XB)+73))}" stroke="#F7F9FB" stroke-width="2" fill="none"/>'
             + f'<polyline points="{pts((XA, s(XA)+81),(XB, s(XB)+81))}" stroke="#F7F9FB" stroke-width="2" fill="none"/>'
             + f'<polygon id="foilGlow" points="{pts((XA, s(XA)+66),(XB, s(XB)+66),(XB, s(XB)+88),(XA, s(XA)+88))}" fill="#FFC83D" opacity="0"/></g>')
    # ruang udara (antara reng dan foil)
    g.append(f'<polygon id="gap" points="{pts((XA, s(XA)+32),(XB, s(XB)+32),(XB, s(XB)+70),(XA, s(XA)+70))}" fill="rgba(127,211,255,.10)"/>'
             f'<g id="gapDim" stroke="#7FD3FF" stroke-width="2" fill="none"><line x1="960" y1="{s(960)+34:.1f}" x2="960" y2="{s(960)+68:.1f}"/>'
             f'<line x1="952" y1="{s(960)+34:.1f}" x2="968" y2="{s(960)+34:.1f}"/><line x1="952" y1="{s(960)+68:.1f}" x2="968" y2="{s(960)+68:.1f}"/></g>')
    # reng (kayu/keluli kecil, keratan segi empat)
    rg = ''
    for x in range(80, XB-10, 110):
        y = s(x) + 16
        rg += (f'<polygon points="{pts((x,y),(x+16,y),(x+16+DX*.5,y+DY*.5),(x+DX*.5,y+DY*.5))}" fill="#A37650"/>'
               f'<rect x="{x}" y="{y:.1f}" width="16" height="16" fill="#7A5233"/>')
    g.append(f'<g id="xs-batten">{rg}</g>')
    # genting
    ridges = ''.join(f'<path d="M{x:.1f},{s(x)-16:.1f} q 8,16 0,32" stroke="#8E2C1B" stroke-width="3" fill="none" opacity=".55"/>' for x in range(XA+40, XB, 64))
    g.append('<g id="xs-tile">' + slab(-16, 16, '#B8432A', '#D85E40', '#8E2C1B') + ridges
             + f'<polygon id="tileHot" points="{pts((XA, s(XA)-16),(XB, s(XB)-16),(XB, s(XB)+16),(XA, s(XA)+16))}" fill="#FF8A3D" opacity="0"/></g>')
    # matahari & haba
    rays = ''.join(f'<path class="ray flow" d="{wavy(SUN[0]+34, SUN[1]+34, x, s(x)-26)}" marker-end="url(#ah)"/>' for x in RAYX)
    inc = ''.join(f'<path class="inc" d="M{x-26:.1f},{s(x-26)+21:.1f} Q{x-12:.1f},{s(x)+44:.1f} {x:.1f},{s(x)+64:.1f}" marker-end="url(#ah)"/>' for x in REFX)
    ref = ''.join(f'<path class="refp" d="M{x:.1f},{s(x)+66:.1f} Q{x+12:.1f},{s(x)+44:.1f} {x+26:.1f},{s(x+26)+23:.1f}" marker-end="url(#ar)"/>' for x in REFX)
    sunr = ''.join(f'<line x1="{SUN[0]+56*math.cos(a):.1f}" y1="{SUN[1]+56*math.sin(a):.1f}" x2="{SUN[0]+74*math.cos(a):.1f}" y2="{SUN[1]+74*math.sin(a):.1f}"/>' for a in [i*math.pi/4 for i in range(8)])
    g.append(f'<g id="sun"><circle cx="{SUN[0]}" cy="{SUN[1]}" r="42" fill="#FFC83D"/><g stroke="#FFC83D" stroke-width="6" stroke-linecap="round">{sunr}</g></g>')
    g.append(f'<g id="rays" stroke="#FF6A2B" stroke-width="6" fill="none" stroke-linecap="round">{rays}</g>')
    g.append(f'<g id="incs" stroke="#FF6A2B" stroke-width="4" fill="none" stroke-linecap="round">{inc}</g>')
    g.append(f'<g id="refs" stroke="#FFC83D" stroke-width="4" fill="none" stroke-linecap="round">{ref}</g>')
    g.append(f'<path id="resid" d="M580,{s(580)+102:.1f} L580,708" stroke="#FF6A2B" stroke-opacity=".6" stroke-width="3" stroke-dasharray="5 8" fill="none" marker-end="url(#ah)"/>')
    defs = ('<defs><linearGradient id="foilG" x1="0" y1="0" x2="0.15" y2="1"><stop offset="0" stop-color="#F6F8FA"/><stop offset=".45" stop-color="#B4BDC6"/>'
            '<stop offset=".7" stop-color="#E9EDF1"/><stop offset="1" stop-color="#9DA7B1"/></linearGradient>'
            '<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#FF6A2B"/></marker>'
            '<marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#FFC83D"/></marker></defs>')
    return f'<svg id="xs" viewBox="0 0 1080 760" width="1080" height="760">{defs}{"".join(g)}</svg>'

# label ilustrasi: (id, titik, pusat cip, teks)
XL = [
    ('lt', (900, s(900)-10), (920, 48), 'ATAP GENTING'),
    ('lr', (660, s(660)+24), (618, 118), 'RENG'),
    ('lg', (800, s(800)+51), (786, 182), 'RUANG UDARA'),
    ('lf', (720, s(720)+77), (690, 462), 'ALUMINIUM BUBBLE FOIL'),
    ('lk', (820, 470), (930, 540), 'KEKUDA KELULI'),
    ('lc', (180, 620), (180, 676), 'SILING'),
]
# zum: asal (580,369) skala 1.9, anjakan (-40,-9)
ZO, ZK, ZT = (580, 369), 1.9, (-40, -9)
def Z(p): return (ZO[0] + (p[0]-ZO[0])*ZK + ZT[0], ZO[1] + (p[1]-ZO[1])*ZK + ZT[1])
ZL = [('zg', Z((470, s(470)+51)), (230, 262), 'RUANG UDARA'),
      ('zf', Z((500, s(500)+77)), (300, 640), 'ALUMINIUM BUBBLE FOIL')]

def labels(lst, cls):
    lines = ''.join(f'<line id="{i}L" x1="{d[0]:.1f}" y1="{d[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}"/>' for i, d, c, t in lst)
    dots = ''.join(f'<circle id="{i}D" cx="{d[0]:.1f}" cy="{d[1]:.1f}" r="7" fill="#fff" stroke="#5FE1FF" stroke-width="3"/>' for i, d, c, t in lst)
    chips = ''.join(f'<div id="{i}" class="xc" style="left:{c[0]:.0f}px;top:{c[1]:.0f}px">{t}</div>' for i, d, c, t in lst)
    return (f'<svg class="{cls}" viewBox="0 0 1080 760" width="1080" height="760" style="position:absolute;left:0;top:0">'
            f'<g stroke="rgba(255,255,255,.85)" stroke-width="2">{lines}</g>{dots}</svg>{chips}')

def sub_html():
    return '\n'.join(f'      <div id="s{i}" class="clip sub" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="50"><div class="st">{t}</div></div>'
                     for i, (a, b, t) in enumerate(SUBS))
def sub_js():
    return '\n'.join(f'      tl.fromTo("#s{i} .st", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {a:.2f});'
                     for i, (a, b, t) in enumerate(SUBS))

def wipe_in(sel, t, var='--p'):
    return f'      tl.fromTo("{sel}", {{ "{var}": "0%" }}, {{ "{var}": "118%", duration: {WIPE}, ease: "power2.inOut" }}, {t:.2f});'

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "MontserratL"; font-weight: 600; src: url("assets/fonts/montserrat-latin-600-normal.woff") format("woff"); }}
      @font-face {{ font-family: "MontserratL"; font-weight: 700; src: url("assets/fonts/montserrat-latin-700-normal.woff") format("woff"); }}
      @font-face {{ font-family: "MontserratL"; font-weight: 800; src: url("assets/fonts/montserrat-latin-800-normal.woff") format("woff"); }}
      @font-face {{ font-family: "MontserratL"; font-weight: 900; src: url("assets/fonts/montserrat-latin-900-normal.woff") format("woff"); }}
      @font-face {{ font-family: "InterL"; font-weight: 600; src: url("assets/fonts/Inter-SemiBold.otf") format("opentype"); }}
      @font-face {{ font-family: "InterL"; font-weight: 700; src: url("assets/fonts/Inter-Bold.otf") format("opentype"); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: "InterL", sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .lay {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }}
      /* topeng lembut (feathered) untuk peralihan */
      .mIn {{ --p: 118%; -webkit-mask-image: linear-gradient(to top, #000 calc(var(--p) - 18%), transparent var(--p)); mask-image: linear-gradient(to top, #000 calc(var(--p) - 18%), transparent var(--p)); }}
      .mOut {{ --q: 0%; -webkit-mask-image: linear-gradient(to top, transparent calc(var(--q) - 18%), #000 var(--q)); mask-image: linear-gradient(to top, transparent calc(var(--q) - 18%), #000 var(--q)); }}
      .mOutX {{ --q: 0%; -webkit-mask-image: linear-gradient(to left, transparent calc(var(--q) - 18%), #000 var(--q)); mask-image: linear-gradient(to left, transparent calc(var(--q) - 18%), #000 var(--q)); }}
      .mCirc {{ --r: 160%; -webkit-mask-image: radial-gradient(circle at 52% 47%, #000 calc(var(--r) - 14%), transparent var(--r)); mask-image: radial-gradient(circle at 52% 47%, #000 calc(var(--r) - 14%), transparent var(--r)); }}
      /* HOOK */
      #hshade {{ position: absolute; left: 0; top: 300px; width: 1080px; height: 560px; background: radial-gradient(ellipse 62% 46% at 50% 46%, rgba(6,10,18,.46) 0%, rgba(6,10,18,0) 100%); }}
      .hl {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; font-family: "MontserratL"; font-weight: 900; line-height: 1;
             text-shadow: 0 3px 6px rgba(0,0,0,.40), 0 8px 22px rgba(0,0,0,.35); }}
      /* tajuk produk */
      .pt {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; font-family: "MontserratL"; font-weight: 900; line-height: 1.04;
             color: transparent; -webkit-background-clip: text; background-clip: text; background-size: 260% 100%; filter: drop-shadow(0 3px 8px rgba(0,0,0,.45)); }}
      #pt1 {{ background-image: linear-gradient(100deg, #b9c2ca 0%, #eef2f5 22%, #ffffff 30%, #a7b1ba 44%, #e3e8ec 60%, #c6ced5 100%); }}
      #pt2 {{ background-image: linear-gradient(100deg, #d9a43a 0%, #ffd86b 22%, #fff1c2 30%, #e2a93b 44%, #ffc83d 60%, #c99128 100%); }}
      .pshade {{ position: absolute; left: 0; top: 560px; width: 1080px; height: 520px; background: radial-gradient(ellipse 70% 45% at 50% 50%, rgba(6,10,18,.42) 0%, rgba(6,10,18,0) 100%); }}
      /* kinetic tips */
      .tshade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 720px; background: linear-gradient(180deg, rgba(8,12,20,.50) 0%, rgba(8,12,20,.28) 60%, rgba(8,12,20,0) 100%); }}
      .kt {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; font-family: "MontserratL"; font-weight: 900; line-height: 1; text-shadow: 0 3px 10px rgba(0,0,0,.35); }}
      /* kad */
      .card {{ position: absolute; left: 90px; width: 870px; padding: 26px 34px; border-radius: 22px; background: rgba(10,16,26,.62); border: 1.5px solid rgba(255,255,255,.28);
               backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); color: #fff; box-shadow: 0 16px 44px rgba(0,0,0,.28); }}
      .card .k {{ font-family: "MontserratL"; font-weight: 900; font-size: 50px; line-height: 1.08; }}
      .card .k em {{ font-style: normal; color: #FFC83D; }}
      .card .s {{ font-family: "InterL"; font-weight: 600; font-size: 36px; line-height: 1.25; color: rgba(255,255,255,.9); margin-top: 8px; }}
      .card .row {{ display: flex; align-items: center; gap: 16px; font-family: "InterL"; font-weight: 700; font-size: 38px; margin-top: 14px; }}
      .tick {{ width: 42px; height: 42px; border-radius: 50%; background: #FFC83D; color: #111; display: inline-flex; align-items: center; justify-content: center; font-family: "DejaVu Sans"; font-size: 26px; font-weight: 700; flex: none; }}
      .tag {{ display: inline-block; font-family: "InterL"; font-weight: 700; font-size: 24px; letter-spacing: 3px; color: #111; background: #FFC83D; padding: 5px 12px; border-radius: 6px; margin-bottom: 12px; }}
      /* label AR */
      .arw {{ position: absolute; left: 0; top: 0; width: 0; height: 0; }}
      .pin {{ position: absolute; left: -14px; top: -14px; width: 28px; height: 28px; }}
      .pin .core {{ position: absolute; left: 7px; top: 7px; width: 14px; height: 14px; border-radius: 50%; background: #5FE1FF; box-shadow: 0 0 0 3px rgba(255,255,255,.9), 0 0 12px rgba(95,225,255,.8); }}
      .pin .ring {{ position: absolute; left: 3px; top: 3px; width: 22px; height: 22px; border-radius: 50%; border: 2.5px solid #5FE1FF; }}
      .lead {{ position: absolute; background: rgba(255,255,255,.92); }}
      .arw.r .lead {{ left: 12px; top: -1.5px; width: 62px; height: 3px; transform-origin: 0 50%; }}
      .arw.l .lead {{ left: -74px; top: -1.5px; width: 62px; height: 3px; transform-origin: 100% 50%; }}
      .arw.u .lead {{ left: -1.5px; top: -74px; width: 3px; height: 62px; transform-origin: 50% 100%; }}
      .arw.d .lead {{ left: -1.5px; top: 12px; width: 3px; height: 62px; transform-origin: 50% 0; }}
      .arc {{ position: absolute; white-space: nowrap; padding: 10px 20px; border-radius: 14px; background: rgba(8,13,22,.78); border: 1.5px solid rgba(255,255,255,.40);
              color: #fff; font-family: "InterL"; font-weight: 700; font-size: 30px; letter-spacing: .5px; box-shadow: 0 8px 22px rgba(0,0,0,.30); }}
      .arw.r .arc {{ left: 80px; top: 0; }}
      .arw.l .arc {{ left: -80px; top: 0; }}
      .arw.u .arc {{ left: 0; top: -80px; }}
      .arw.d .arc {{ left: 0; top: 80px; }}
      /* hero */
      #heroBg {{ position: absolute; inset: 0; background: rgba(7,13,24,.94); }}
      #heroGrid {{ position: absolute; inset: 0; background-image: linear-gradient(rgba(127,211,255,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(127,211,255,.05) 1px, transparent 1px); background-size: 54px 54px; }}
      #illu {{ position: absolute; left: 60px; top: 170px; font-family: "InterL"; font-weight: 700; font-size: 22px; letter-spacing: 3px; color: #fff; padding: 7px 14px;
               border: 1.5px solid rgba(255,255,255,.6); border-radius: 6px; background: rgba(0,0,0,.25); }}
      #illu span {{ color: rgba(255,255,255,.6); font-weight: 600; letter-spacing: 1.5px; }}
      #xsWrap {{ position: absolute; left: 0; top: 236px; width: 1080px; height: 760px; overflow: hidden; }}
      #xsCam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 760px; transform-origin: {ZO[0]}px {ZO[1]}px; }}
      .xc {{ position: absolute; transform: translate(-50%,-50%); white-space: nowrap; padding: 7px 14px; border-radius: 10px; background: rgba(8,13,22,.92);
             border: 1.5px solid rgba(255,255,255,.45); color: #fff; font-family: "InterL"; font-weight: 700; font-size: 25px; letter-spacing: .4px; }}
      #lrr {{ position: absolute; left: 540px; top: 700px; transform: translate(-50%,-50%); font-family: "InterL"; font-weight: 700; font-size: 28px; letter-spacing: 3px; color: rgba(255,255,255,.85); }}
      #pip {{ position: absolute; left: 60px; top: 1016px; width: 216px; height: 262px; overflow: hidden; border-radius: 22px; border: 3px solid rgba(255,255,255,.7); box-shadow: 0 16px 40px rgba(0,0,0,.35); }}
      #pipv {{ position: absolute; left: -116px; top: -318px; width: 486px; height: 864px; object-fit: cover; }}
      /* sari kata */
      #subShade {{ position: absolute; left: 0; top: 1160px; width: 1080px; height: 420px; background: linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(0,0,0,.30) 45%, rgba(0,0,0,.36) 100%); }}
      .sub {{ position: absolute; left: 100px; width: 880px; top: 1290px; height: 150px; display: flex; align-items: flex-end; justify-content: center; z-index: 60; }}
      .st {{ max-width: 880px; text-align: center; font-family: "MontserratL"; font-weight: 600; font-size: 50px; line-height: 1.24; color: #fff; text-wrap: balance;
             text-shadow: 0 2px 4px rgba(0,0,0,.85), 0 0 16px rgba(0,0,0,.55); }}
      .st em {{ font-style: normal; color: #FFC83D; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-fps="25">
      <video id="base" class="clip full" src="assets/video/master.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1" muted playsinline></video>
      <audio id="dlg" class="clip" src="assets/audio/master.wav" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="2" data-volume="1"></audio>

      <!-- 1. HOOK: tajuk di atas kepala (bukan text-behind-subject), push-in ringan pada footage sahaja -->
      <div id="hook" class="clip" data-start="0" data-duration="{HOOK1:.2f}" data-track-index="10" style="position:absolute;inset:0">
        <div id="hshade"></div>
        <div id="h1" class="hl" style="top:478px;font-size:78px;letter-spacing:-1px;color:#fff">NAK RUMAH SEJUK?</div>
        <div id="h2" class="hl" style="top:572px;font-size:66px;letter-spacing:-0.5px;color:#FFC83D">JANGAN SKIP BENDA NI!</div>
      </div>

      <!-- 2. IMG_6991 6.72-10.60: product reveal -->
      <div id="pfO" class="lay mOut"><div id="pf" class="lay mIn">
        <video id="v91" class="clip full" src="assets/video/b6991.mp4" data-start="{FOIL_IN:.2f}" data-duration="{FOIL_OUT-FOIL_IN:.2f}" data-media-start="{FOIL_SRC:.2f}" data-track-index="15" muted playsinline></video>
        <div class="pshade"></div>
        <div id="pt1" class="pt" style="top:700px;font-size:110px">ALUMINIUM</div>
        <div id="pt2" class="pt" style="top:822px;font-size:120px">BUBBLE FOIL</div>
      </div></div>

      <!-- 3. kinetic tips 17.30-19.60 -->
      <div id="tp" class="clip" data-start="{TIP0:.2f}" data-duration="{TIP1-TIP0:.2f}" data-track-index="17" style="position:absolute;inset:0">
        <div class="tshade"></div>
        <div id="tp0" class="kt" style="top:300px;font-size:40px;letter-spacing:10px;color:#fff;font-family:InterL;font-weight:700">TIPS</div>
        <div id="tp1" class="kt" style="top:358px;font-size:84px;color:#fff">BINA RUMAH</div>
        <div id="tp2" class="kt" style="top:452px;font-size:84px;color:#FFC83D">TAK RASA PANAS</div>
      </div>

      <!-- 4. IMG_6992 19.60-25.60 (tutup jump cut 19.88) -->
      <div id="r92O" class="lay mOut"><div id="r92" class="lay mIn">
        <video id="v92" class="clip full" src="assets/video/b6992.mp4" data-start="{B92_IN:.2f}" data-duration="{B92_OUT-B92_IN:.2f}" data-media-start="{B92_SRC:.2f}" data-track-index="19" muted playsinline></video>
      </div></div>

      <!-- 6. IMG_6993 39.70-42.70 di BAWAH hero (hero keluar mendedahkannya) -->
      <div id="r93O" class="lay mOut">
        <video id="v93" class="clip full" src="assets/video/b6993.mp4" data-start="{B93_IN:.2f}" data-duration="{B93_OUT-B93_IN:.2f}" data-media-start="{B93_SRC:.2f}" data-track-index="25" muted playsinline></video>
        <div class="card" id="rm" style="top:300px">
          <div class="tag">PERINGATAN</div>
          <div class="k">Pasang <em>semasa bina rumah</em></div>
          <div class="s">sebelum atap dipasang</div>
        </div>
      </div>

      <!-- 5. HERO 29.55-39.70: ilustrasi teknikal 2.5D + PiP -->
      <div id="heroO" class="lay mOutX"><div id="hero" class="lay">
        <div id="heroBg"></div><div id="heroGrid"></div>
        <div id="illu">ILUSTRASI TEKNIKAL <span>&middot; TIDAK MENGIKUT SKALA</span></div>
        <div id="xsWrap">
          <div id="xsCam">{svg_hero()}
            <div id="xlab">{labels(XL, 'xlS')}<div id="lrr">RUANG RUMAH</div></div>
          </div>
          <div id="zlab">{labels(ZL, 'zlS')}</div>
        </div>
        <div id="pip"><video id="pipv" class="clip" src="assets/video/master.mp4" data-start="{HERO_IN:.2f}" data-duration="{HERO_OUT+0.45-HERO_IN:.2f}" data-media-start="{HERO_IN:.2f}" data-track-index="23" muted playsinline></video></div>
      </div></div>

      <!-- 7. kad semak tips 46.00-49.70 -->
      <div id="ck" class="clip" data-start="46.00" data-duration="3.70" data-track-index="26" style="position:absolute;inset:0">
        <div class="card" id="ckc" style="top:300px">
          <div class="tag">TIPS BINA RUMAH</div>
          <div class="row" id="ck1"><span class="tick">&#10003;</span>Pasang Aluminium Bubble Foil</div>
          <div class="row" id="ck2"><span class="tick">&#10003;</span>Jangan tinggal semasa bina rumah</div>
        </div>
      </div>

      <!-- label AR tersurih (IMG_6992 & demo) -->
{ar_html()}

      <!-- SARI KATA -->
      <div id="subShade" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="49"></div>
{sub_html()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // pintu keterlihatan pembalut (video di dalamnya bertempoh sendiri)
      [["#pfO", {FOIL_IN}, {FOIL_OUT}], ["#r92O", {B92_IN}, {B92_OUT}], ["#r93O", {B93_IN}, {B93_OUT}], ["#heroO", {HERO_IN}, {HERO_OUT+WIPE}]].forEach(([s, a, b]) => {{
        tl.set(s, {{ autoAlpha: 0 }}, 0); tl.set(s, {{ autoAlpha: 1 }}, a); tl.set(s, {{ autoAlpha: 0 }}, b);
      }});
      // HOOK: push-in ringan pada footage (tajuk di luar skala, kedudukan kekal)
      tl.fromTo("#base", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {HOOK1:.2f}, ease: "sine.inOut" }}, 0);
      tl.set("#base", {{ scale: 1.0 }}, {HOOK1:.2f});
      tl.fromTo("#hshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0.05);
      tl.fromTo("#h1", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, 0.15);
      tl.fromTo("#h2", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, 0.42);
      tl.to("#hook", {{ opacity: 0, duration: 0.2, ease: "sine.in" }}, {HOOK1-0.22:.2f});
      // close-up foil raw: push-in ringan
      tl.fromTo("#base", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {FOIL_IN-HOOK1+0.3:.2f}, ease: "sine.inOut" }}, {HOOK1:.2f});
      tl.set("#base", {{ scale: 1.0 }}, {FOIL_IN+WIPE+0.05:.2f});
      // PRODUCT REVEAL
{wipe_in("#pf", FOIL_IN)}
      tl.fromTo("#v91", {{ scale: 1.08 }}, {{ scale: 1.0, duration: {FOIL_OUT-FOIL_IN:.2f}, ease: "sine.out" }}, {FOIL_IN:.2f});
      tl.fromTo(".pshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 7.30);
      tl.fromTo("#pt1", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }}, 7.55);
      tl.fromTo("#pt2", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }}, 7.85);
      tl.fromTo("#pt1", {{ backgroundPosition: "100% 0%" }}, {{ backgroundPosition: "0% 0%", duration: 1.8, ease: "sine.inOut" }}, 7.80);
      tl.fromTo("#pt2", {{ backgroundPosition: "100% 0%" }}, {{ backgroundPosition: "0% 0%", duration: 1.8, ease: "sine.inOut" }}, 8.10);
      tl.fromTo("#pfO", {{ "--q": "0%" }}, {{ "--q": "118%", duration: {WIPE}, ease: "power2.inOut" }}, {FOIL_OUT-WIPE:.2f});
      // kinetic tips (per baris)
      tl.fromTo("#tp .tshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {TIP0:.2f});
      tl.fromTo(["#tp0", "#tp1", "#tp2"], {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out", stagger: 0.16 }}, 17.42);
      tl.to("#tp", {{ opacity: 0, duration: 0.25 }}, {TIP1-0.25:.2f});
      // IMG_6992
{wipe_in("#r92", B92_IN - 0.12)}
      tl.fromTo("#r92O", {{ "--q": "0%" }}, {{ "--q": "118%", duration: {WIPE}, ease: "power2.inOut" }}, {B92_OUT-WIPE:.2f});
{ar_js()}
      // HERO: fade lembut
      tl.fromTo("#hero", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "sine.inOut" }}, {HERO_IN:.2f});
      tl.fromTo("#illu", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 29.95);
      tl.fromTo(["#xs-room", "#xs-ceil", "#xs-truss", "#xs-foil", "#gap", "#xs-batten", "#xs-tile"], {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out", stagger: 0.09 }}, 29.85);
      tl.set(["#gapDim", "#rays", "#incs", "#refs", "#resid", "#sun"], {{ opacity: 0 }}, {HERO_IN:.2f});
      tl.fromTo("#pip", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 30.00);
      tl.fromTo(".xlS line, .xlS circle, #xlab .xc, #lrr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.04 }}, 30.35);
      tl.to("#gapDim", {{ opacity: 1, duration: 0.3 }}, 30.60);
      // "panas daripada luar tu" (30.89)
      tl.fromTo("#sun", {{ opacity: 0, scale: 0.6, transformOrigin: "{SUN[0]}px {SUN[1]}px" }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, 30.80);
      tl.to("#sun", {{ rotation: 25, duration: 8.5, ease: "none", transformOrigin: "{SUN[0]}px {SUN[1]}px" }}, 30.80);
      tl.to("#rays", {{ opacity: 1, duration: 0.01 }}, 30.95);
      tl.fromTo("#rays .ray", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, stagger: 0.14 }}, 30.95);
      tl.fromTo("#rays .ray", {{ strokeDasharray: "16 10", strokeDashoffset: 0 }}, {{ strokeDashoffset: -260, duration: 8.6, ease: "none" }}, 30.95);
      tl.to("#tileHot", {{ opacity: 0.35, duration: 0.7 }}, 31.50);
      // zum ke ruang udara + foil (32.10)
      tl.to(".xlS, #xlab", {{ opacity: 0, duration: 0.2 }}, 32.00);
      tl.to("#xsCam", {{ scale: {ZK}, x: {ZT[0]}, y: {ZT[1]}, duration: 0.65, ease: "power2.inOut" }}, 32.10);
      tl.fromTo(".zlS line, .zlS circle, #zlab .xc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.05 }}, 32.80);
      tl.to("#incs", {{ opacity: 1, duration: 0.01 }}, 32.70);
      tl.fromTo("#incs .inc", {{ strokeDasharray: 90, strokeDashoffset: 90 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power1.in", stagger: 0.1 }}, 32.70);
      // "pantulkan balik" (32.97-34.34)
      tl.to("#foilGlow", {{ opacity: 0.45, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 33.25);
      tl.to("#refs", {{ opacity: 1, duration: 0.01 }}, 33.30);
      tl.fromTo("#refs .refp", {{ strokeDasharray: 90, strokeDashoffset: 90 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.1 }}, 33.30);
      // zum keluar; "sedikit sebanyak" (34.82) -> sisa haba kecil masuk
      tl.to(".zlS, #zlab", {{ opacity: 0, duration: 0.2 }}, 34.35);
      tl.to("#xsCam", {{ scale: 1, x: 0, y: 0, duration: 0.65, ease: "power2.inOut" }}, 34.45);
      tl.to(".xlS, #xlab", {{ opacity: 1, duration: 0.3 }}, 35.05);
      tl.fromTo("#resid", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 35.20);
      tl.fromTo("#resid", {{ strokeDashoffset: 0 }}, {{ strokeDashoffset: -90, duration: 4.4, ease: "none" }}, 35.20);
      // "kurangkan panas" (36.44)
      tl.to("#room", {{ fill: "rgba(120,200,255,.10)", duration: 1.2, ease: "sine.inOut" }}, 36.45);
      // "melalui" (39.16)
      tl.to("#tileHot", {{ opacity: 0.7, duration: 0.25, yoyo: true, repeat: 1 }}, 39.15);
      tl.fromTo("#heroO", {{ "--q": "0%" }}, {{ "--q": "118%", duration: {WIPE}, ease: "power2.inOut" }}, {HERO_OUT:.2f});
      // IMG_6993 + peringatan
      tl.fromTo("#v93", {{ scale: 1.02 }}, {{ scale: 1.07, duration: {B93_OUT-B93_IN:.2f}, ease: "none" }}, {B93_IN:.2f});
      tl.fromTo("#rm", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 40.64);
      tl.fromTo("#r93O", {{ "--q": "0%" }}, {{ "--q": "118%", duration: {WIPE}, ease: "power2.inOut" }}, {B93_OUT-WIPE:.2f});
      // semak tips
      tl.fromTo("#ckc", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 46.03);
      tl.fromTo("#ck1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 46.35);
      tl.fromTo("#ck2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 48.26);
      tl.to("#ck", {{ opacity: 0, duration: 0.25 }}, 49.45);
      // sari kata
{sub_js()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
if os.environ.get('NOSUB'):
    page = re.sub(r'      <div id="s\d+" class="clip sub".*\n', '', page).replace('id="subShade" class="clip"', 'id="subShade" class="clip" style="display:none"')
WIN = os.environ.get('WIN')
if WIN:
    w0, w1 = map(float, WIN.split(','))
    def keep(m):
        a = float(re.search(r'data-start="([\d.]+)"', m.group(0)).group(1)); d = float(re.search(r'data-duration="([\d.]+)"', m.group(0)).group(1))
        return m.group(0) if (a < w1 and a + d > w0) or 'id="base"' in m.group(0) else ''
    page = re.sub(r'<video [^>]*></video>', keep, page)
open('index.html', 'w').write(page)
print('ok', len(SUBS), 'sari kata')
