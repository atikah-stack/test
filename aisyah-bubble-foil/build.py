# Fasa 2 — Hybrid Smart Construction Educational Video (Aisyah, Aluminium Bubble Foil)
# Jana index.html (HyperFrames) di atas master clean cut 57.44 s (assets/video/master.mp4, TIDAK diubah).
#   python3 build.py A|B|C     A = Smart Site HUD (disyorkan), B = Bold Kinetic, C = Blueprint Engineering
# Tiada muzik / SFX. Audio = trek dialog master sahaja.
# Safe zone: atas >= 250, bawah <= 1470, lajur ikon kanan x > ~960 pada y 1000-1650.
import json, sys, math
TH = (sys.argv[1] if len(sys.argv) > 1 else 'A').upper()
TOTAL = 57.44; FPS = 25

# ---------- masa (saat output) ----------
HOOK1 = 5.24
FOIL_IN, FOIL_OUT, FOIL_SRC = 6.72, 10.60, 0.40          # IMG_6991 tutup swing kamera
TIP0, TIP1 = 17.30, 19.60
B92_IN, B92_OUT, B92_SRC = 19.60, 25.60, 1.00            # IMG_6992 tutup jump cut 19.88
HERO_IN, HERO_OUT = 29.55, 39.70                          # ilustrasi teknikal
B93_IN, B93_OUT, B93_SRC = 39.70, 42.70, 0.30            # IMG_6993 tutup 39.96 / 40.60 / 41.72
DEMO_REF = 52.40                                          # bingkai rujukan anchor demo (master)

trk92 = json.load(open('data/trk6992.json'))     # anjakan global (px @1080) dari src 1.00 s
trkdm = json.load(open('data/trkdemo.json'))     # anjakan global master dari 50.00 s

# ---------- tema ----------
THEMES = {
 'A': dict(name='Smart Site HUD', head='"MontserratL"', body='"InterL"', mono='"InterL"',
           gold='#FFC83D', ink='#FFFFFF', chipbg='rgba(14,20,30,.42)', chipbd='rgba(255,255,255,.38)', chipfx='blur(14px) saturate(140%)',
           chipink='#FFFFFF', chiprad='18px', dot='#5FE1FF', heroBg='rgba(7,13,24,.90)', heroFx='blur(22px)', grid='none',
           tile='#C9482E', tileDk='#8E2C1B', batten='#8A5A36', foil='#DCE3EA', bub='#FFFFFF', truss='#58AFC2', ceil='#B9C2CC',
           roomA='rgba(255,120,48,.34)', roomB='rgba(120,200,255,.10)', line='#FFFFFF', heat='#FF6A2B', refl='#FFC83D', sun='#FFC83D',
           capbg='rgba(14,20,30,.55)', fill=True),
 'B': dict(name='Bold Kinetic Educational', head='"MontserratL"', body='"MontserratL"', mono='"MontserratL"',
           gold='#FFC83D', ink='#FFFFFF', chipbg='#FFC83D', chipbd='#111111', chipfx='none',
           chipink='#111111', chiprad='8px', dot='#FFC83D', heroBg='#F3EEE4', heroFx='none', grid='none',
           tile='#E0553A', tileDk='#111111', batten='#9B6A3F', foil='#C7CED6', bub='#111111', truss='#2F8FA3', ceil='#D9D9D9',
           roomA='rgba(255,110,40,.40)', roomB='rgba(80,170,255,.14)', line='#111111', heat='#FF5A1F', refl='#E8A800', sun='#FFC83D',
           capbg='#111111', fill=True),
 'C': dict(name='Blueprint Engineering', head='"MonoL"', body='"MonoL"', mono='"MonoL"',
           gold='#FFC83D', ink='#EAF7FF', chipbg='rgba(8,36,66,.72)', chipbd='#7FD3FF', chipfx='none',
           chipink='#EAF7FF', chiprad='2px', dot='#7FD3FF', heroBg='#0B2A4A', heroFx='none', grid='block',
           tile='#7FD3FF', tileDk='#7FD3FF', batten='#7FD3FF', foil='#EAF7FF', bub='#EAF7FF', truss='#7FD3FF', ceil='#7FD3FF',
           roomA='rgba(255,138,61,.22)', roomB='rgba(127,211,255,.08)', line='#7FD3FF', heat='#FF8A3D', refl='#FFC83D', sun='#FFC83D',
           capbg='rgba(8,36,66,.85)', fill=False),
}
T = THEMES[TH]

# ---------- geometri ilustrasi (viewBox 1080x800, diletak pada y 230) ----------
def s(x): return 520 - 0.37 * (x - 40)       # garis atap (pusat genting)
def P(*pts): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
X0, X1 = 40, 1040
tileL = P((X0, s(X0)), (X1, s(X1)))
batL = P((X0, s(X0) + 30), (X1, s(X1) + 30))
foilL = P((X0 + 10, s(X0 + 10) + 78), (X1, s(X1) + 78))
topC = P((70, s(70) + 96), (X1, s(X1) + 96))
truss_web = []
for x in (300, 560, 820):
    truss_web.append(((x, s(x) + 96), (x, 640)))
for a, b in ((300, 560), (560, 820), (820, 1040)):
    truss_web.append(((a, 640), (b, s(b) + 96)))

def wavy(x0, y0, x1, y1, amp=7, waves=4, n=48):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    pts = []
    for i in range(n + 1):
        t = i / n; w = amp * math.sin(t * waves * 2 * math.pi) * (1 if t < .9 else (1 - t) * 10)
        pts.append(f'{x0 + dx*t + nx*w:.1f},{y0 + dy*t + ny*w:.1f}')
    return 'M' + ' L'.join(pts)

SUN = (150, 105)
sun_rays = [wavy(SUN[0] + 40, SUN[1] + 40, x, s(x) - 24, amp=8, waves=5) for x in (330, 480, 630)]
REFX = (420, 560, 700)
inc = [f'M{x-22:.1f},{s(x-22)+19:.1f} L{x:.1f},{s(x)+71:.1f}' for x in REFX]
ref = [f'M{x:.1f},{s(x)+71:.1f} L{x+22:.1f},{s(x+22)+19:.1f}' for x in REFX]
resid = f'M560,{s(560)+88:.1f} L560,712'

def svg_hero():
    f = T['fill']
    room_fill = 'var(--roomA)'
    return f'''
  <svg id="xs" viewBox="0 0 1080 800" width="1080" height="800">
    <defs>
      <marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{T['heat']}"/></marker>
      <marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{T['refl']}"/></marker>
      <pattern id="gridp" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40,0 L0,0 0,40" fill="none" stroke="rgba(127,211,255,.14)" stroke-width="1"/></pattern>
    </defs>
    <rect x="0" y="0" width="1080" height="800" fill="url(#gridp)" style="display:{T['grid']}"/>
    <!-- ruang rumah -->
    <g id="xs-room">
      <rect id="room" x="{X0}" y="656" width="{X1-X0}" height="144" fill="{room_fill}" />
      <path d="M{X0},656 L{X0},800 M{X1},656 L{X1},800" stroke="{T['line']}" stroke-opacity=".55" stroke-width="4" fill="none"/>
    </g>
    <!-- siling -->
    <rect id="ceil" x="{X0}" y="640" width="{X1-X0}" height="16" fill="{T['ceil'] if f else 'none'}" stroke="{T['ceil']}" stroke-width="{0 if f else 3}"/>
    <!-- kekuda -->
    <g id="xs-truss" stroke="{T['truss']}" stroke-width="{12 if f else 4}" stroke-linecap="round" fill="none">
      <polyline class="drw" points="{topC}"/>
      <polyline class="drw" points="{P((60,640),(X1,640))}"/>
      {''.join(f'<polyline class="drw" points="{P(a,b)}"/>' for a,b in truss_web)}
    </g>
    <!-- foil -->
    <g id="xs-foil">
      <polyline id="foilLine" class="drw" points="{foilL}" stroke="{T['foil']}" stroke-width="{11 if f else 5}" fill="none" stroke-linecap="round"/>
      <polyline points="{foilL}" stroke="{T['bub']}" stroke-opacity=".75" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round" fill="none"/>
      <polyline id="foilGlow" points="{foilL}" stroke="{T['refl']}" stroke-width="22" stroke-opacity="0" fill="none" stroke-linecap="round"/>
    </g>
    <!-- reng + genting -->
    <polyline points="{batL}" stroke="{T['batten']}" stroke-width="{13 if f else 4}" stroke-dasharray="16 54" fill="none"/>
    <g id="xs-tile">
      <polyline class="drw" points="{tileL}" stroke="{T['tile']}" stroke-width="{36 if f else 5}" fill="none"/>
      <polyline points="{P((X0, s(X0)-17),(X1, s(X1)-17))}" stroke="{T['tileDk']}" stroke-width="{6 if f else 3}" stroke-dasharray="{'52 10' if f else '1000 0'}" fill="none" stroke-opacity="{.55 if f else 1}"/>
      <polyline points="{P((X0, s(X0)+17),(X1, s(X1)+17))}" stroke="{T['tileDk']}" stroke-width="3" fill="none" stroke-opacity="{0 if f else 1}"/>
      <polyline id="tileHot" points="{tileL}" stroke="{T['heat']}" stroke-width="40" stroke-opacity="0" fill="none"/>
    </g>
    <!-- matahari -->
    <g id="sun"><circle cx="{SUN[0]}" cy="{SUN[1]}" r="46" fill="{T['sun'] if f else 'none'}" stroke="{T['sun']}" stroke-width="{0 if f else 4}"/>
      {''.join(f'<line x1="{SUN[0]+60*math.cos(a):.1f}" y1="{SUN[1]+60*math.sin(a):.1f}" x2="{SUN[0]+80*math.cos(a):.1f}" y2="{SUN[1]+80*math.sin(a):.1f}" stroke="{T["sun"]}" stroke-width="6" stroke-linecap="round"/>' for a in [i*math.pi/4 for i in range(8)])}
    </g>
    <!-- haba -->
    <g id="rays" stroke="{T['heat']}" stroke-width="6" fill="none" stroke-linecap="round">
      {''.join(f'<path class="ray" d="{d}" marker-end="url(#ah)"/>' for d in sun_rays)}
    </g>
    <g id="incs" stroke="{T['heat']}" stroke-width="5" fill="none" stroke-linecap="round">
      {''.join(f'<path class="inc" d="{d}" marker-end="url(#ah)"/>' for d in inc)}
    </g>
    <g id="refs" stroke="{T['refl']}" stroke-width="5" fill="none" stroke-linecap="round">
      {''.join(f'<path class="refp" d="{d}" marker-end="url(#ar)"/>' for d in ref)}
    </g>
    <path id="resid" d="{resid}" stroke="{T['heat']}" stroke-opacity=".55" stroke-width="3" stroke-dasharray="6 8" fill="none" marker-end="url(#ah)"/>
  </svg>'''

# label ilustrasi (koordinat SVG): (id, anchor x, y, teks, sisi, dx, dy)
XS_LABELS = [
    ('lt', 900, s(900) - 6, 'ATAP GENTING', 'up', -10, -96),
    ('lf', 700, s(700) + 78, 'ALUMINIUM BUBBLE FOIL', 'dn', 40, 150),
    ('lk', 560, 640, 'KEKUDA', 'dn', 0, 0),
    ('lc', 940, 648, 'SILING', 'dn', 0, 0),
]

def chip(id_, txt, cls=''):
    return f'<div id="{id_}" class="chip {cls}"><span class="cdot"></span><span class="ct">{txt}</span></div>'

# label AR tersurih (footage sebenar): (id, t_in, t_out, ax, ay @bingkai rujukan, teks, sisi)
AR92 = [('a1', 20.15, 25.30, 150, 330, 'ATAP GENTING', 'r'),
        ('a2', 21.05, 25.30, 250, 1060, 'KEKUDA KELULI', 'r'),
        ('a3', 23.35, 25.30, 560, 860, 'ALUMINIUM BUBBLE FOIL', 'l')]
ARDM = [('d1', 51.35, 56.55, 760, 520, 'ALUMINIUM BUBBLE FOIL', 'l'),
        ('d2', 52.05, 56.55, 890, 1150, 'ATAP GENTING', 'l')]

def ar_html(lbls):
    out = []
    for id_, a, b, ax, ay, txt, side in lbls:
        out.append(f'''      <div id="{id_}" class="clip arw {side}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="30">
        <div class="pin"><span class="ring"></span><span class="core"></span></div><div class="lead"></div><div class="arc">{txt}</div></div>''')
    return '\n'.join(out)

def ar_js(lbls, trk, t_src0, ref_t):
    """trk[i] = anjakan pada bingkai i bermula t_src0 (masa output). anchor diberi pada ref_t."""
    js = []
    ri = round((ref_t - t_src0) * FPS)
    rx, ry = trk[ri]
    for id_, a, b, ax, ay, txt, side in lbls:
        i0 = max(0, round((a - t_src0) * FPS)); i1 = min(len(trk) - 1, round((b - t_src0) * FPS))
        x0, y0 = ax + trk[i0][0] - rx, ay + trk[i0][1] - ry
        js.append(f'      tl.set("#{id_}", {{ x: {x0:.1f}, y: {y0:.1f} }}, {a:.3f});')
        for i in range(i0 + 2, i1 + 1, 2):
            x, y = ax + trk[i][0] - rx, ay + trk[i][1] - ry
            js.append(f'      tl.to("#{id_}", {{ x: {x:.1f}, y: {y:.1f}, duration: 0.08, ease: "none" }}, {t_src0 + (i-2)/FPS:.3f});')
        js.append(f'      tl.fromTo("#{id_} .pin", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, {a:.3f});')
        js.append(f'      tl.fromTo("#{id_} .lead", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.22, ease: "power2.out" }}, {a+0.12:.3f});')
        js.append(f'      tl.fromTo("#{id_} .arc", {{ opacity: 0, xPercent: {0 if side=="r" else -100}, x: {-14 if side=="r" else 14} }}, {{ opacity: 1, xPercent: {0 if side=="r" else -100}, x: 0, duration: 0.3, ease: "power3.out" }}, {a+0.22:.3f});')
        js.append(f'      tl.fromTo("#{id_} .ring", {{ scale: 0.6, opacity: 0.9 }}, {{ scale: 2.4, opacity: 0, duration: 1.1, ease: "sine.out", repeat: {max(0,int((b-a)/1.1)-1)} }}, {a:.3f});')
        js.append(f'      tl.to("#{id_}", {{ opacity: 0, duration: 0.2 }}, {b-0.2:.3f});')
    return '\n'.join(js)

# ---------- HOOK per tema ----------
if TH == 'A':
    hook_behind = '''<div id="hw" class="behind">
          <div id="hA1" class="hb" style="top:560px;font-size:236px;color:#fff">RUMAH</div>
          <div id="hA2" class="hb" style="top:770px;font-size:236px;color:var(--gold)">PANAS?</div></div>'''
    hook_front = '''<div id="hchip" class="glass" style="top:1188px"><span>Panas juga masuk melalui </span><b>ATAP</b></div>'''
    hook_js = '''
      tl.fromTo("#hA1", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.10);
      tl.fromTo("#hA2", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.32);
      tl.fromTo("#hchip", { opacity: 0, y: 24, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "power3.out" }, 3.30);'''
elif TH == 'B':
    rows = []
    for r in range(9):
        txt = ' RUMAH PANAS? ' * 4
        cls = 'out' if r % 2 else 'sol'
        rows.append(f'<div class="wrow {cls}" id="wr{r}" style="top:{130 + r*190}px">{txt}</div>')
    hook_behind = '<div id="hw" class="behind wall">' + ''.join(rows) + '</div>'
    hook_front = '''<div id="hchip" class="boxy" style="top:1190px">PANAS JUGA MASUK<br>MELALUI <u>ATAP</u></div>'''
    hook_js = '\n'.join(
        f'      tl.fromTo("#wr{r}", {{ x: {-300 if r%2 else -700} }}, {{ x: {-700 if r%2 else -300}, duration: 5.3, ease: "none" }}, 0);' for r in range(9)) + '''
      tl.fromTo("#hw", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.05);
      tl.fromTo("#hchip", { opacity: 0, scale: 0.7, rotation: -4 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.35, ease: "back.out(2.2)" }, 3.30);'''
else:
    hook_behind = '''<div id="hw" class="behind">
          <div id="hC1" class="hb bp" style="top:600px;font-size:168px">RUMAH</div>
          <div id="hC2" class="hb bp" style="top:780px;font-size:168px;-webkit-text-stroke:3px var(--gold)">PANAS?</div>
          <div id="hdim" style="position:absolute;left:110px;top:980px;width:860px;height:2px;background:#7FD3FF"></div>
          <div class="mono" style="position:absolute;left:0;width:1080px;top:992px;text-align:center;font-size:28px;color:#7FD3FF">[ ANALISIS HABA BUMBUNG ]</div></div>'''
    hook_front = '''<div id="hgrid"></div><div id="hchip" class="chipC" style="top:1188px">&gt; PANAS JUGA MASUK MELALUI <b>ATAP</b></div>'''
    hook_js = '''
      tl.fromTo("#hgrid", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0);
      tl.fromTo(["#hC1", "#hC2"], { opacity: 0, clipPath: "inset(0 100% 0 0)" }, { opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.6, ease: "power2.out", stagger: 0.2 }, 0.1);
      tl.fromTo("#hdim", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power2.out" }, 0.6);
      tl.fromTo("#hchip", { opacity: 0, clipPath: "inset(0 100% 0 0)" }, { opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "steps(14)" }, 3.30);'''

labels_xs_html = ''.join(
    f'<div id="{i}" class="xl {side}" style="left:{x:.0f}px;top:{y:.0f}px"><span class="xdot"></span>'
    f'<span class="xline" style="height:{abs(dy)}px;{"bottom" if side=="up" else "top"}:0;left:{0}px"></span>'
    f'<span class="xt" style="{"bottom" if side=="up" else "top"}:{abs(dy)+(-6 if side=="up" else 0)}px;left:{dx}px">{t}</span></div>'
    for i, x, y, t, side, dx, dy in XS_LABELS if dy) + ''.join(
    f'<div id="{i}" class="xl flat" style="left:{x:.0f}px;top:{y+22:.0f}px"><span class="xt" style="left:0;top:0;transform:translateX(-50%)">{t}</span></div>'
    for i, x, y, t, side, dx, dy in XS_LABELS if not dy)

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "MontserratL"; font-weight: 700; src: url("assets/fonts/montserrat-latin-700-normal.woff") format("woff"); }}
      @font-face {{ font-family: "MontserratL"; font-weight: 800; src: url("assets/fonts/montserrat-latin-800-normal.woff") format("woff"); }}
      @font-face {{ font-family: "MontserratL"; font-weight: 900; src: url("assets/fonts/montserrat-latin-900-normal.woff") format("woff"); }}
      @font-face {{ font-family: "InterL"; font-weight: 600; src: url("assets/fonts/Inter-SemiBold.otf") format("opentype"); }}
      @font-face {{ font-family: "InterL"; font-weight: 700; src: url("assets/fonts/Inter-Bold.otf") format("opentype"); }}
      @font-face {{ font-family: "MonoL"; font-weight: 700; src: url("assets/fonts/DejaVuSansMono-Bold.ttf") format("truetype"); }}
      :root {{ --gold: {T['gold']}; --roomA: {T['roomA']}; --roomB: {T['roomB']}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: {T['body']}, sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .layer {{ position: absolute; inset: 0; }}
      .mono {{ font-family: "MonoL", monospace; font-weight: 700; }}
      /* hook */
      #hookcam {{ position: absolute; inset: 0; transform-origin: 50% 46%; }}
      .behind {{ position: absolute; inset: 0; }}
      .hb {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: {T['head']}; font-weight: 900; line-height: 1; letter-spacing: -4px;
             text-shadow: 0 10px 40px rgba(0,0,0,.35); }}
      .hb.bp {{ color: transparent; -webkit-text-stroke: 3px #7FD3FF; letter-spacing: 2px; text-shadow: none; }}
      .wall .wrow {{ position: absolute; left: 0; white-space: nowrap; font-family: "MontserratL"; font-weight: 900; font-size: 170px; line-height: 1; letter-spacing: -4px; }}
      .wall .sol {{ color: rgba(255,200,61,.92); }}
      .wall .out {{ color: transparent; -webkit-text-stroke: 3px rgba(255,255,255,.85); }}
      #hgrid {{ position: absolute; inset: 0; background-image: linear-gradient(rgba(127,211,255,.16) 1px, transparent 1px), linear-gradient(90deg, rgba(127,211,255,.16) 1px, transparent 1px); background-size: 60px 60px; }}
      .glass {{ position: absolute; left: 50%; transform: translateX(-50%); white-space: nowrap; padding: 22px 36px; border-radius: 26px; background: {T['chipbg']}; border: 2px solid {T['chipbd']};
                backdrop-filter: {T['chipfx']}; -webkit-backdrop-filter: {T['chipfx']}; color: #fff; font-family: "InterL"; font-weight: 600; font-size: 44px; box-shadow: 0 18px 50px rgba(0,0,0,.28); }}
      .glass b {{ font-family: "MontserratL"; font-weight: 900; color: var(--gold); }}
      .boxy {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; text-align: center; padding: 18px 34px; background: #FFC83D; color: #111; font-family: "MontserratL";
               font-weight: 900; font-size: 64px; line-height: 1.08; border: 5px solid #111; box-shadow: 10px 10px 0 #111; }}
      .chipC {{ position: absolute; left: 90px; white-space: nowrap; padding: 18px 26px; background: rgba(8,36,66,.85); border: 2px solid #7FD3FF; color: #EAF7FF; font-family: "MonoL"; font-weight: 700; font-size: 34px; }}
      .chipC b {{ color: var(--gold); }}
      /* tajuk produk + metallic sweep */
      .ptitle {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: {T['head']}; font-weight: 900; line-height: 1; white-space: nowrap; }}
      .metal {{ color: transparent; background-image: linear-gradient(100deg, #cfd6dd 0%, #ffffff 18%, #9aa4ae 32%, #f3f6f8 46%, #b6bfc8 60%, #ffffff 74%, #c3ccd4 100%);
                background-size: 300% 100%; -webkit-background-clip: text; background-clip: text; filter: drop-shadow(0 8px 26px rgba(0,0,0,.55)); }}
      .sweep {{ position: absolute; top: -10%; left: 0; width: 560px; height: 120%; background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.10) 30%, rgba(255,255,255,.24) 50%, rgba(255,255,255,.10) 70%, rgba(255,255,255,0) 100%); transform: skewX(-16deg);
                mix-blend-mode: screen; }}
      .shadeT {{ position: absolute; left: 0; top: 0; width: 1080px; height: 760px; background: linear-gradient(180deg, rgba(8,12,20,.58) 0%, rgba(8,12,20,.34) 55%, rgba(8,12,20,0) 100%); }}
      .shadeM {{ position: absolute; left: 0; top: 520px; width: 1080px; height: 760px; background: radial-gradient(ellipse 70% 50% at 50% 50%, rgba(6,10,18,.55) 0%, rgba(6,10,18,0) 100%); }}
      /* kad */
      .card {{ position: absolute; left: 90px; width: 870px; padding: 30px 38px; border-radius: {T['chiprad']}; background: {T['chipbg'] if TH!='B' else '#111'}; border: 2px solid {T['chipbd'] if TH!='B' else '#111'};
               backdrop-filter: {T['chipfx']}; -webkit-backdrop-filter: {T['chipfx']}; color: #fff; box-shadow: 0 20px 60px rgba(0,0,0,.30); }}
      .card .k {{ font-family: {T['head']}; font-weight: 900; font-size: 50px; line-height: 1.05; color: #fff; }}
      .card .k em {{ font-style: normal; color: var(--gold); }}
      .card .s {{ font-family: {T['body']}; font-weight: 600; font-size: 38px; line-height: 1.25; color: rgba(255,255,255,.92); margin-top: 10px; }}
      .card .row {{ display: flex; align-items: center; gap: 18px; font-family: {T['body']}; font-weight: 700; font-size: 40px; color: #fff; margin-top: 16px; }}
      .tick {{ width: 46px; height: 46px; border-radius: 50%; background: var(--gold); color: #111; display: inline-flex; align-items: center; justify-content: center; font-family: "DejaVu Sans"; font-size: 30px; font-weight: 700; flex: none; }}
      .tag {{ display: inline-block; font-family: {T['mono']}; font-weight: 700; font-size: 26px; letter-spacing: 3px; color: #111; background: var(--gold); padding: 6px 14px; border-radius: 6px; margin-bottom: 14px; }}
      .kt {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: {T['head']}; font-weight: 900; line-height: 1; white-space: nowrap; }}
      .kt span {{ display: inline-block; }}
      /* label AR */
      .arw {{ position: absolute; left: 0; top: 0; width: 0; height: 0; }}
      .pin {{ position: absolute; left: -14px; top: -14px; width: 28px; height: 28px; }}
      .pin .core {{ position: absolute; left: 6px; top: 6px; width: 16px; height: 16px; border-radius: 50%; background: {T['dot']}; box-shadow: 0 0 0 4px rgba(255,255,255,.85), 0 0 18px {T['dot']}; }}
      .pin .ring {{ position: absolute; left: 2px; top: 2px; width: 24px; height: 24px; border-radius: 50%; border: 3px solid {T['dot']}; }}
      .lead {{ position: absolute; top: -2px; width: 70px; height: 4px; background: rgba(255,255,255,.92); }}
      .arw.r .lead {{ left: 14px; transform-origin: 0 50%; }}
      .arw.l .lead {{ left: -84px; transform-origin: 100% 50%; }}
      .arc {{ position: absolute; top: -32px; white-space: nowrap; padding: 12px 22px; border-radius: {T['chiprad']}; background: {T['chipbg']}; border: 2px solid {T['chipbd']};
              backdrop-filter: {T['chipfx']}; -webkit-backdrop-filter: {T['chipfx']}; color: {T['chipink']}; font-family: {T['body']}; font-weight: 700; font-size: 32px; letter-spacing: .5px; }}
      .arw.r .arc {{ left: 84px; }}
      .arw.l .arc {{ left: -84px; }}
      /* hero */
      #hero {{ position: absolute; inset: 0; }}
      #heroBg {{ position: absolute; inset: 0; background: {T['heroBg']}; backdrop-filter: {T['heroFx']}; -webkit-backdrop-filter: {T['heroFx']}; }}
      #xsWrap {{ position: absolute; left: 0; top: 236px; width: 1080px; height: 800px; overflow: hidden; }}
      #xsCam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 800px; transform-origin: 560px 330px; }}
      #illu {{ position: absolute; left: 60px; top: 170px; font-family: {T['mono']}; font-weight: 700; font-size: 24px; letter-spacing: 3px; color: {'#111' if TH=='B' else '#fff'};
               padding: 8px 14px; border: 2px solid {'#111' if TH=='B' else 'rgba(255,255,255,.7)'}; border-radius: 6px; background: {'#FFC83D' if TH=='B' else 'rgba(0,0,0,.25)'}; }}
      .xl {{ position: absolute; width: 0; height: 0; }}
      .xdot {{ position: absolute; left: -9px; top: -9px; width: 18px; height: 18px; border-radius: 50%; background: {T['ink'] if TH!='B' else '#111'}; border: 4px solid {T['dot'] if TH!='B' else '#FFC83D'}; }}
      .xline {{ position: absolute; width: 3px; margin-left: -1.5px; background: {T['ink'] if TH!='B' else '#111'}; }}
      .xl.dn .xline {{ top: 0 !important; bottom: auto !important; }}
      .xt {{ position: absolute; white-space: nowrap; padding: 8px 16px; border-radius: {T['chiprad']}; transform: translateX(-60%); font-family: {T['body']}; font-weight: 700; font-size: 28px;
             color: {T['chipink'] if TH!='A' else '#fff'}; background: {T['chipbg'] if TH!='A' else 'rgba(7,13,24,.82)'}; border: 2px solid {T['chipbd']}; }}
      .xl.flat .xt {{ font-size: 24px; padding: 4px 12px; }}
      #pip {{ position: absolute; left: 60px; top: 1100px; width: 300px; height: 360px; overflow: hidden; border-radius: {'26px' if TH=='A' else ('4px' if TH=='C' else '10px')};
              border: {'3px solid rgba(255,255,255,.75)' if TH=='A' else ('3px solid #7FD3FF' if TH=='C' else '5px solid #111')}; box-shadow: 0 20px 50px rgba(0,0,0,.35); }}
      #pipv {{ position: absolute; left: -96px; top: -300px; width: 594px; height: 1056px; object-fit: cover; }}
      .cap {{ position: absolute; left: 390px; width: 560px; padding: 22px 28px; border-radius: {T['chiprad']}; background: {T['capbg']}; color: #fff; border: 2px solid {T['chipbd']};
              font-family: {T['body']}; font-weight: 700; font-size: 36px; line-height: 1.2; }}
      .cap em {{ font-style: normal; color: var(--gold); }}
      .cap .n {{ display: block; font-family: {T['mono']}; font-size: 22px; letter-spacing: 3px; color: {T['dot'] if TH!='B' else '#FFC83D'}; margin-bottom: 8px; }}
      .wipe {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-fps="25">
      <video id="base" class="clip full" src="assets/video/master.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1" muted playsinline></video>
      <audio id="dlg" class="clip" src="assets/audio/master.wav" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="2" data-volume="1"></audio>

      <!-- 1. HOOK 0-5.24: teks di belakang subjek (cutout remove-background) + digital push-in -->
      <div id="hook" style="position:absolute;inset:0">
        <div id="hookcam">
          <video id="hbg" class="clip full" src="assets/video/master.mp4" data-start="0" data-duration="{HOOK1:.2f}" data-media-start="0" data-track-index="11" muted playsinline></video>
          <div class="shadeM"></div>
          {hook_behind}
          <video id="hfg" class="clip full" src="assets/video/hook_fg.webm" data-start="0" data-duration="{HOOK1:.2f}" data-media-start="0" data-track-index="12" muted playsinline></video>
        </div>
        {hook_front}
      </div>

      <!-- 2. 5.24-7.40 close-up foil (raw): push-in + metallic sweep -->
      <div id="sw1" class="clip" data-start="{HOOK1:.2f}" data-duration="{FOIL_IN-HOOK1:.2f}" data-track-index="13" style="position:absolute;inset:0;overflow:hidden">
        <div class="sweep" id="sw1b"></div>
      </div>

      <!-- 3. 7.40-10.60 IMG_6991 (tutup swing kamera) + tajuk produk -->
      <div id="pf" style="position:absolute;inset:0;overflow:hidden">
        <video id="v91" class="clip full" src="assets/video/b6991.mp4" data-start="{FOIL_IN:.2f}" data-duration="{FOIL_OUT-FOIL_IN:.2f}" data-media-start="{FOIL_SRC:.2f}" data-track-index="15" muted playsinline></video>
        <div class="shadeM" style="top:420px"></div>
        <div id="pt1" class="ptitle {'metal' if TH!='B' else ''}" style="top:690px;font-size:{112 if TH!='C' else 92}px;{'color:#fff;' if TH=='B' else ''}">ALUMINIUM</div>
        <div id="pt2" class="ptitle" style="top:820px;font-size:{124 if TH!='C' else 100}px;color:var(--gold)">BUBBLE FOIL</div>
        <div class="sweep" id="pfs"></div>
      </div>

      <!-- 4. 11.37-17.10 kad: nak bina rumah? -->
      <div id="c1" class="clip" data-start="11.37" data-duration="5.85" data-track-index="16" style="position:absolute;inset:0">
        <div class="shadeT" style="height:620px"></div>
        <div class="card" id="c1c" style="top:290px">
          <div class="k" id="c1a">Nak bina rumah?</div>
          <div class="s" id="c1b">Belum siap lagi &mdash; <b style="color:var(--gold)">belum terlambat.</b></div>
        </div>
      </div>

      <!-- 5. 17.30-19.60 kinetic: TIPS BINA RUMAH TAK RASA PANAS -->
      <div id="tp" class="clip" data-start="{TIP0:.2f}" data-duration="{TIP1-TIP0:.2f}" data-track-index="17" style="position:absolute;inset:0">
        <div class="shadeT" style="height:700px"></div>
        <div class="kt" style="top:300px;font-size:44px;letter-spacing:8px;color:#fff;font-family:{T['mono']}"><span id="tp0">{'[ TIPS ]' if TH=='C' else 'TIPS'}</span></div>
        <div class="kt" style="top:362px;font-size:84px;color:#fff"><span id="tp1">BINA</span> <span id="tp2">RUMAH</span></div>
        <div class="kt" style="top:456px;font-size:84px;color:var(--gold)"><span id="tp3">TAK</span> <span id="tp4">RASA</span> <span id="tp5">PANAS</span></div>
      </div>

      <!-- 6. 19.60-25.60 IMG_6992 (tutup jump cut 19.88) + label AR tersurih -->
      <div id="r92" style="position:absolute;inset:0;overflow:hidden">
        <video id="v92" class="clip full" src="assets/video/b6992.mp4" data-start="{B92_IN:.2f}" data-duration="{B92_OUT-B92_IN:.2f}" data-media-start="{B92_SRC:.2f}" data-track-index="19" muted playsinline></video>
      </div>
{ar_html(AR92)}

      <!-- 7. 26.16-29.40 cip bajet -->
      <div id="bj" class="clip" data-start="26.10" data-duration="3.35" data-track-index="20" style="position:absolute;inset:0">
        <div class="glass" id="bjc" style="top:300px;font-size:40px"><b>IKUT BAJET</b><span> &middot; boleh pasang ke seluruh area</span></div>
      </div>

      <!-- 8. 29.55-39.70 HERO: ilustrasi teknikal pantulan haba + PiP penyampai -->
      <div id="hero">
        <div id="heroBg"></div>
        <div id="illu">ILUSTRASI TEKNIKAL</div>
        <div id="xsWrap"><div id="xsCam">{svg_hero()}
          <div id="xlab">{labels_xs_html}</div>
          <div id="lrr" class="xl flat" style="left:540px;top:742px"><span class="xt" style="left:0;top:0;transform:translateX(-50%);font-size:30px">RUANG RUMAH</span></div>
        </div></div>
        <div id="pip"><video id="pipv" class="clip" src="assets/video/master.mp4" data-start="{HERO_IN:.2f}" data-duration="{HERO_OUT-HERO_IN:.2f}" data-media-start="{HERO_IN:.2f}" data-track-index="23" muted playsinline></video></div>
        <div class="cap" id="cp1" style="top:1140px"><span class="n">01</span>Haba sinaran matahari <em>memanaskan atap</em></div>
        <div class="cap" id="cp2" style="top:1140px"><span class="n">02</span>Foil <em>memantulkan semula</em> haba sinaran</div>
        <div class="cap" id="cp3" style="top:1140px"><span class="n">03</span>Haba yang masuk ke rumah <em>berkurang</em></div>
      </div>

      <!-- 9. 39.70-42.70 IMG_6993 (satu B-roll berterusan tutup 39.96 / 40.60 / 41.72) + Smart Reminder -->
      <div id="r93" style="position:absolute;inset:0;overflow:hidden">
        <video id="v93" class="clip full" src="assets/video/b6993.mp4" data-start="{B93_IN:.2f}" data-duration="{B93_OUT-B93_IN:.2f}" data-media-start="{B93_SRC:.2f}" data-track-index="25" muted playsinline></video>
        <div class="card" id="rm" style="top:1130px;width:860px">
          <div class="tag">PERINGATAN</div>
          <div class="k">Pasang <em>semasa bina rumah</em></div>
          <div class="s">sebelum atap dipasang</div>
        </div>
      </div>

      <!-- 10. 46.00-49.70 kad semak tips -->
      <div id="ck" class="clip" data-start="46.00" data-duration="3.70" data-track-index="26" style="position:absolute;inset:0">
        <div class="shadeT" style="height:720px"></div>
        <div class="card" id="ckc" style="top:290px">
          <div class="tag">TIPS BINA RUMAH</div>
          <div class="row" id="ck1"><span class="tick">&#10003;</span>Pasang Aluminium Bubble Foil</div>
          <div class="row" id="ck2"><span class="tick">&#10003;</span>Jangan tinggal semasa bina rumah</div>
        </div>
      </div>

      <!-- 11. 50.0-57.44 demo: label AR tersurih pada foil sebenar -->
{ar_html(ARDM)}
      <div id="dm" class="clip" data-start="54.40" data-duration="2.90" data-track-index="32" style="position:absolute;inset:0">
        <div class="glass" id="dmc" style="top:1250px;font-size:40px"><span>Dipasang </span><b>SEBELUM ATAP</b></div>
      </div>

      <!-- topeng peralihan -->
      <div id="wipe1" class="clip wipe" data-start="{HERO_IN-0.02:.2f}" data-duration="0.70" data-track-index="40" style="background:{T['heroBg'] if TH!='A' else 'rgba(7,13,24,.95)'}"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // pintu keterlihatan untuk pembalut yang mengandungi video bertempoh sendiri
      [["#hook", 0, {HOOK1}], ["#pf", {FOIL_IN-0.02}, {FOIL_OUT}], ["#r92", {B92_IN-0.08}, {B92_OUT}], ["#hero", {HERO_IN}, {HERO_OUT}], ["#r93", {B93_IN}, {B93_OUT}]].forEach(([s, a, b]) => {{
        tl.set(s, {{ autoAlpha: 0 }}, 0); tl.set(s, {{ autoAlpha: 1 }}, a); tl.set(s, {{ autoAlpha: 0 }}, b);
      }});
      // HOOK
      tl.fromTo("#hookcam", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {HOOK1:.2f}, ease: "sine.inOut" }}, 0);
{hook_js}
      tl.to("#hook", {{ opacity: 0, duration: 0.18 }}, {HOOK1-0.18:.2f});
      // foil close-up: push-in + sweep
      tl.fromTo("#base", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {FOIL_IN-HOOK1:.2f}, ease: "sine.inOut" }}, {HOOK1:.2f});
      tl.set("#base", {{ scale: 1.0 }}, {FOIL_IN+0.05:.2f});
      tl.fromTo("#sw1b", {{ x: -420 }}, {{ x: 1200, duration: 1.3, ease: "power1.inOut" }}, {HOOK1+0.35:.2f});
      // IMG_6991 masuk: topeng diagonal
      tl.fromTo("#pf", {{ clipPath: "polygon(0% 100%, 0% 100%, 0% 100%)" }}, {{ clipPath: "polygon(0% 100%, 0% -110%, 210% 100%)", duration: 0.42, ease: "power3.inOut" }}, {FOIL_IN:.2f});
      tl.fromTo("#v91", {{ scale: 1.12 }}, {{ scale: 1.02, duration: {FOIL_OUT-FOIL_IN:.2f}, ease: "sine.out" }}, {FOIL_IN:.2f});
      tl.fromTo("#pt1", {{ opacity: 0, y: 40, scale: 1.18 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "power3.out" }}, 7.85);
      tl.fromTo("#pt2", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 8.30);
      tl.fromTo("#pt1", {{ backgroundPosition: "100% 0%" }}, {{ backgroundPosition: "0% 0%", duration: 2.2, ease: "sine.inOut" }}, 7.85);
      tl.fromTo("#pfs", {{ x: -420 }}, {{ x: 1200, duration: 1.2, ease: "power1.inOut" }}, 9.00);
      tl.to("#pf", {{ clipPath: "polygon(100% 0%, 100% -110%, 210% 100%)", duration: 0.4, ease: "power3.inOut" }}, {FOIL_OUT-0.4:.2f});
      // kad 1
      tl.fromTo("#c1c", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 11.40);
      tl.fromTo("#c1b", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }}, 14.00);
      tl.to("#c1", {{ opacity: 0, duration: 0.25 }}, 16.97);
      // kinetic tips
      tl.fromTo("#tp0", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, 17.42);
      tl.fromTo(["#tp1","#tp2","#tp3","#tp4","#tp5"], {{ opacity: 0, y: 46, rotationX: -70 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: 0.36, ease: "back.out(1.8)", stagger: 0.17 }}, 17.50);
      tl.to("#tp5", {{ scale: 1.08, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.out" }}, 19.05);
      // IMG_6992 masuk: topeng tolak dari bawah
      tl.fromTo("#r92", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.32, ease: "power3.inOut" }}, {B92_IN-0.06:.2f});
      tl.to("#r92", {{ clipPath: "inset(0% 0% 100% 0%)", duration: 0.32, ease: "power3.inOut" }}, {B92_OUT-0.32:.2f});
{ar_js(AR92, trk92, B92_IN, B92_IN + 0.8)}
      // bajet
      tl.fromTo("#bjc", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 26.16);
      tl.to("#bj", {{ opacity: 0, duration: 0.25 }}, 29.20);
      // HERO: topeng bulat dari tangan penyampai
      tl.fromTo("#wipe1", {{ clipPath: "circle(0% at 52% 47%)" }}, {{ clipPath: "circle(120% at 52% 47%)", duration: 0.35, ease: "power2.in" }}, {HERO_IN-0.02:.2f});
      tl.to("#wipe1", {{ opacity: 0, duration: 0.3 }}, {HERO_IN+0.36:.2f});
      tl.fromTo("#illu", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {HERO_IN+0.3:.2f});
      tl.fromTo("#xs .drw", {{ strokeDasharray: 1400, strokeDashoffset: 1400 }}, {{ strokeDashoffset: 0, duration: 0.9, ease: "power2.out", stagger: 0.05 }}, {HERO_IN+0.25:.2f});
      tl.fromTo(["#room", "#ceil"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {HERO_IN+0.4:.2f});
      tl.fromTo("#pip", {{ opacity: 0, y: 40, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }}, {HERO_IN+0.4:.2f});
      tl.fromTo(["#lt", "#lf", "#lk", "#lc", "#lrr"], {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.12 }}, {HERO_IN+0.9:.2f});
      tl.fromTo("#sun", {{ opacity: 0, scale: 0.5, transformOrigin: "150px 105px" }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, 30.75);
      tl.to("#sun", {{ rotation: 30, duration: 8, ease: "none", transformOrigin: "150px 105px" }}, 30.75);
      // 01 panas daripada luar (31.0)
      tl.fromTo("#cp1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, 31.00);
      tl.fromTo("#rays .ray", {{ strokeDasharray: 900, strokeDashoffset: 900 }}, {{ strokeDashoffset: 0, duration: 0.8, ease: "power1.in", stagger: 0.14 }}, 31.05);
      tl.fromTo("#tileHot", {{ strokeOpacity: 0 }}, {{ strokeOpacity: 0.55, duration: 0.6 }}, 31.85);
      // zum ke lapisan atap
      tl.to("#lt, #lf, #lk, #lc, #lrr", {{ opacity: 0, duration: 0.2 }}, 32.05);
      tl.to("#xsCam", {{ scale: 1.75, x: -40, y: 70, duration: 0.7, ease: "power2.inOut" }}, 32.10);
      tl.fromTo("#incs .inc", {{ strokeDasharray: 120, strokeDashoffset: 120 }}, {{ strokeDashoffset: 0, duration: 0.5, ease: "power1.in", stagger: 0.12 }}, 32.55);
      // 02 pantul ke balik (33.25)
      tl.to("#cp1", {{ opacity: 0, duration: 0.2 }}, 33.10);
      tl.fromTo("#cp2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, 33.25);
      tl.fromTo("#foilGlow", {{ strokeOpacity: 0 }}, {{ strokeOpacity: 0.55, duration: 0.25, yoyo: true, repeat: 1 }}, 33.25);
      tl.fromTo("#refs .refp", {{ strokeDasharray: 120, strokeDashoffset: 120 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.12 }}, 33.30);
      // zum keluar, sedikit haba ke rumah (34.7)
      tl.to("#xsCam", {{ scale: 1, x: 0, y: 0, duration: 0.7, ease: "power2.inOut" }}, 34.45);
      tl.to("#lf, #lk, #lc, #lrr", {{ opacity: 1, duration: 0.3 }}, 35.0);
      tl.fromTo("#resid", {{ strokeOpacity: 0 }}, {{ strokeOpacity: 0.55, duration: 0.5 }}, 35.10);
      tl.to("#cp2", {{ opacity: 0, duration: 0.2 }}, 35.55);
      tl.fromTo("#cp3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, 35.75);
      tl.to("#room", {{ fill: "{T['roomB']}", duration: 1.4, ease: "sine.inOut" }}, 35.90);
      // melalui bumbung (38.7)
      tl.to("#lt", {{ opacity: 1, duration: 0.3 }}, 38.60);
      tl.to("#tileHot", {{ strokeOpacity: 0.8, duration: 0.25, yoyo: true, repeat: 1 }}, 38.80);
      tl.to("#hero", {{ clipPath: "inset(0% 0% 0% 100%)", duration: 0.35, ease: "power3.inOut" }}, {HERO_OUT-0.35:.2f});
      tl.set("#hero", {{ clipPath: "inset(0% 0% 0% 0%)" }}, {HERO_IN:.2f});
      // IMG_6993 + peringatan
      tl.fromTo("#v93", {{ scale: 1.03 }}, {{ scale: 1.10, duration: {B93_OUT-B93_IN:.2f}, ease: "none" }}, {B93_IN:.2f});
      tl.fromTo("#rm", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 40.60);
      tl.to("#r93", {{ clipPath: "inset(0% 100% 0% 0%)", duration: 0.35, ease: "power3.inOut" }}, {B93_OUT-0.35:.2f});
      // semak tips
      tl.fromTo("#ckc", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 46.03);
      tl.fromTo("#ck1", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3 }}, 46.40);
      tl.fromTo("#ck2", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3 }}, 48.36);
      tl.to("#ck", {{ opacity: 0, duration: 0.25 }}, 49.45);
{ar_js(ARDM, trkdm, 50.0, DEMO_REF)}
      tl.fromTo("#dmc", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 54.44);
      tl.to("#dm", {{ opacity: 0, duration: 0.3 }}, 57.00);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
# pratonton julat: buang <video> di luar julat (elak had saiz pelan render)
import re, os
WIN = os.environ.get('WIN')
if WIN:
    w0, w1 = map(float, WIN.split(','))
    def keep(m):
        a = float(re.search(r'data-start="([\d.]+)"', m.group(0)).group(1)); d = float(re.search(r'data-duration="([\d.]+)"', m.group(0)).group(1))
        return m.group(0) if (a < w1 and a + d > w0) or 'id="base"' in m.group(0) else ''
    page = re.sub(r'<video [^>]*></video>', keep, page)
open('index.html', 'w').write(page)
print('ok', TH, T['name'])
