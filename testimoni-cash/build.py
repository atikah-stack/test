# Angle 03 Bina Rumah Bayar Cash. Jana index.html (HyperFrames): base.mp4 (gambar) + mix.wav (audio) + grafik & caption.
# Tema (diluluskan): putih / golden yellow #FFC83D / hitam, Montserrat Black untuk tajuk,
# Saiz grafik standard V3 / Angle 01 dikekalkan. Safe zone media sosial: kedudukan dilaras dahulu, bukan saiz:
#  - atas >= 250 px (tab), bawah <= 1470 px (nama/penerangan), lajur ikon kanan x > ~960 pada y ~1000-1650
#    -> caption & grafik pada y > 950 kekal dalam x 130-950; grafik atas (y < 950) boleh guna lebar penuh dengan margin >= 50 px.
# caption Montserrat Bold putih dalam kotak hitam bucu bulat 83%.
import json, html
TL = json.load(open('timeline.json')); TOTAL = TL['total']; DIAL_END = TL['dial_end']

CAPS = [  # (mula, tamat, baris...)  masa filem
    (0.03, 2.42, ['Bila cash ni,', 'kena berhati-hatilah.']),
    (2.45, 4.25, ['Sebab bila kita', 'dah keluarkan']),
    (4.25, 5.58, ['duit kita sendiri,']),
    (5.60, 7.60, ['tapi bila cash ni,']),
    (7.60, 10.45, ['kita punya expertise tu', 'tak sampai tahap tu.']),
    (10.45, 12.78, ['Kita tak tahu stage ke mana,', 'sebab kita dengar.']),
    (12.80, 14.20, ['Orang kata dah claim,']),
    (14.20, 16.42, ['dah sampai stage ni,', 'dah claim.']),
    (16.42, 17.76, ['Tapi sebenarnya tak sampai.']),
    (17.76, 19.78, ['Haa, banyak jadi', 'macam tu lah.']),
    (19.83, 22.58, ['Jadi, kepercayaan tu', 'bila dah ada,']),
    (22.58, 25.62, ['orang kata ada trust,', 'dia tak ada masalah.']),
    (25.67, 27.28, ['Tenang je, tak ada fikir.']),
    (27.28, 30.45, ['Benda ni tak siap ke,', 'dah claim tak siap ke.']),
    (30.52, 32.24, ['So, dengan Mahligai ni', 'tak ada isu tu.']),
    (32.24, 34.15, ['Dia memang betul-betul', 'puas hati.']),
]
for i in range(1, len(CAPS)): assert CAPS[i][0] >= CAPS[i-1][1] - 1e-6, CAPS[i]
assert CAPS[-1][1] <= DIAL_END

HOOK_OUT = 2.70
GW0, GW1 = 4.27, 6.03             # GUNA WANG SENDIRI (atas IMG_3772)
Q0, Q2, Q1 = 13.00, 14.25, 17.70  # BAYARAN DIBUAT, / PROGRESS DAH SAMPAI?
TR0, TR1 = 23.20, 25.67           # KEPERCAYAAN (atas IMG_7111a)
E0 = DIAL_END; FADE = TOTAL - 1.2

def cap_html():
    out = []
    for i, (a, b, lines) in enumerate(CAPS):
        inner = '<br>'.join(html.escape(l) for l in lines)
        out.append(f'      <div id="c{i}" class="cap clip" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="20"><span class="cb">{inner}</span></div>')
    return '\n'.join(out)

def cap_js():
    out = []
    for i, (a, b, _) in enumerate(CAPS):
        out.append(f'      tl.fromTo("#c{i} .cb", {{ scale: 0.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.14, ease: "back.out(2)" }}, {a:.2f});')
    return '\n'.join(out)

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
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: #000; font-family: "MontserratL", Montserrat, sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .hl {{ position: absolute; left: 0; width: 1080px; text-align: center; transform-origin: 50% 50%; font-weight: 900; white-space: nowrap; color: #fff;
             text-shadow: 0 4px 8px rgba(0,0,0,.45), 0 8px 24px rgba(0,0,0,.40); }}
      .hl.gold {{ color: #FFC83D; }}
      #shade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1000px;   /* ikut hook yang diturunkan ke y 490-640 */
               background: linear-gradient(180deg, rgba(10,14,22,.66) 0%, rgba(10,14,22,.52) 45%, rgba(10,14,22,.30) 66%, rgba(10,14,22,0) 100%); }}
      .scrim {{ position: absolute; left: 100px; width: 880px; border-radius: 80px; background: rgba(8,12,20,.55); filter: blur(55px); }}
      .cap {{ position: absolute; left: 0; width: 1080px; top: 1262px; display: flex; justify-content: center; z-index: 30; }}
      .cb {{ display: inline-block; transform-origin: 50% 50%; background: rgba(0,0,0,.83); color: #fff; font-weight: 700; font-size: 50px; line-height: 66px;
             padding: 12px 32px 14px; border-radius: 16px; text-align: center; white-space: nowrap; }}
      #flow {{ position: absolute; left: 145px; width: 790px; transform-origin: 50% 50%; top: 280px; height: 120px; border-radius: 18px; background: rgba(0,0,0,.83);
               display: flex; align-items: center; justify-content: center; gap: 16px; white-space: nowrap; padding-left: 4px; font-weight: 800; font-size: 40px; color: rgba(255,255,255,.37); }}
      #flow .ar {{ font-family: "DejaVu Sans", sans-serif; font-weight: 700; font-size: 38px; }}
      #flow > span {{ white-space: nowrap; display: inline-block; }}
      #tag {{ position: absolute; left: 0; width: 1080px; top: 290px; display: flex; justify-content: center; }}
      #tag .tb {{ transform-origin: 50% 50%; display: inline-flex; align-items: center; gap: 16px; background: rgba(0,0,0,.83); border-radius: 14px; padding: 14px 22px 14px 22px;
                  font-weight: 600; font-size: 34px; color: #fff; }}
      #tag .bar {{ width: 6px; height: 34px; border-radius: 3px; background: #FFC83D; }}
      #endshade {{ position: absolute; inset: 0; background: rgba(0,0,0,.45); }}
      #black {{ position: absolute; inset: 0; background: #000; opacity: 0; }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse 70% 55% at 50% 42%, rgba(0,0,0,0) 45%, rgba(0,0,0,.55) 100%); }}
      #qshade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 560px;
               background: linear-gradient(180deg, rgba(10,14,22,.62) 0%, rgba(10,14,22,.35) 45%, rgba(10,14,22,0) 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <video id="base" class="clip full" src="assets/video/base.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1" muted playsinline></video>
      <audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="2" data-volume="1"></audio>

      <!-- HOOK -->
      <div id="hook" class="clip" data-start="0" data-duration="{HOOK_OUT+0.25:.2f}" data-track-index="10" style="position:absolute;inset:0;z-index:10">
        <div id="shade"></div>
        <!-- hook: Black 900 + stroke sewarna (lebih tebal), margin kiri/kanan ~105 px, dalam crop cover 9:16/4:5/3:4/1:1 -->
        <div id="h1" class="hl gold" style="translate:-1px 0;top:490px;font-size:80px;line-height:1;letter-spacing:-1px;text-indent:-1px;-webkit-text-stroke:2.5px #FFC83D">BINA RUMAH CASH?</div>
        <div id="h2" class="hl" style="translate:-1px 0;top:590px;font-size:53px;line-height:1;letter-spacing:-0.5px;text-indent:-0.5px;-webkit-text-stroke:1.8px #FFFFFF">INI YANG PALING DIRISAUKAN!</div>
      </div>

      <!-- GUNA WANG SENDIRI -->
      <div id="gw" class="clip" data-start="{GW0}" data-duration="{GW1-GW0:.2f}" data-track-index="11" style="position:absolute;inset:0;z-index:10">
        <div class="scrim" style="top:600px;height:330px"></div>
        <div id="gw1" class="hl" style="top:640px;font-size:118px;line-height:1">GUNA WANG</div>
        <div id="gw2" class="hl gold" style="translate:2px 0;top:767px;font-size:118px;line-height:1">SENDIRI</div>
      </div>

      <!-- BAYARAN DIBUAT, PROGRESS DAH SAMPAI? -->
      <div id="q" class="clip" data-start="{Q0}" data-duration="{Q1-Q0:.2f}" data-track-index="12" style="position:absolute;inset:0;z-index:10">
        <div id="vig"></div>
        <div id="qshade"></div>
        <div id="q1" class="hl" style="translate:-1px 0;top:272px;font-size:58px;line-height:1">BAYARAN DIBUAT,</div>
        <div id="q2" class="hl gold" style="top:344px;font-size:58px;line-height:1">PROGRESS DAH SAMPAI?</div>
      </div>

      <!-- KEPERCAYAAN -->
      <div id="tr" class="clip" data-start="{TR0}" data-duration="{TR1-TR0:.2f}" data-track-index="13" style="position:absolute;inset:0;z-index:10">
        <div class="scrim" style="top:270px;height:220px"></div>
        <div id="tr1" class="hl gold" style="top:330px;font-size:98px;line-height:1;letter-spacing:3px;text-indent:3px">KEPERCAYAAN</div>
      </div>

      <!-- PENUTUP (tanpa logo, tanpa CTA) -->
      <div id="end" class="clip" data-start="{E0}" data-duration="{TOTAL-E0:.2f}" data-track-index="15" style="position:absolute;inset:0;z-index:10">
        <div id="endshade"></div>
        <div id="e1" class="hl" style="translate:-1px 0;top:700px;font-size:58px;line-height:1">Bina rumah bukan sekadar</div>
        <div id="e2" class="hl" style="top:772px;font-size:58px;line-height:1">soal bayaran,</div>
        <div id="e3" class="hl gold" style="top:866px;font-size:64px;line-height:1">tetapi soal kepercayaan.</div>
        <div id="black"></div>
      </div>

      <!-- CAPTIONS -->
{cap_html()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // hook: 2 baris pop-up halus berperingkat (animasi asal, paksi di tengah X=540)
      ["#h1", "#h2"].forEach((s, i) => {{
        tl.fromTo(s, {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "back.out(1.7)" }}, [0.08, 0.55][i]);
      }});
      tl.to("#hook", {{ opacity: 0, duration: 0.25, ease: "sine.in" }}, {HOOK_OUT});
      // GUNA WANG SENDIRI
      tl.fromTo("#gw .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {GW0});
      tl.fromTo(["#gw1", "#gw2"], {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)", stagger: 0.14 }}, {GW0 + 0.02:.2f});
      tl.to("#gw", {{ opacity: 0, duration: 0.2 }}, {GW1 - 0.2:.2f});
      // soalan: suspens ringan (vignette perlahan, baris 2 masuk pada "dah sampai stage ni", denyut halus)
      tl.fromTo(["#vig", "#qshade"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "sine.out" }}, {Q0});
      tl.fromTo("#q1", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, {Q0 + 0.1:.2f});
      tl.fromTo("#q2", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, {Q2});
      tl.to("#q2", {{ scale: 1.04, duration: 0.18, ease: "sine.out", yoyo: true, repeat: 1 }}, 16.45);
      tl.to("#q", {{ opacity: 0, duration: 0.25 }}, {Q1 - 0.25:.2f});
      // KEPERCAYAAN: suasana tenang
      tl.fromTo("#tr .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {TR0});
      tl.fromTo("#tr1", {{ opacity: 0, scale: 0.88 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }}, {TR0});
      tl.to("#tr", {{ opacity: 0, duration: 0.25 }}, {TR1 - 0.25:.2f});
      // penutup + fade-out sinematik
      tl.fromTo("#endshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {E0});
      tl.fromTo(["#e1", "#e2", "#e3"], {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power2.out", stagger: 0.3 }}, {E0 + 0.25:.2f});
      tl.to("#black", {{ opacity: 1, duration: 1.2, ease: "sine.inOut" }}, {FADE:.2f});
      // captions: pop-up gaya sitcom
{cap_js()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(page)
print('ok', len(CAPS), 'captions')
