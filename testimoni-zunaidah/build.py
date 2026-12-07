# Jana index.html (HyperFrames): base.mp4 (gambar) + mix.wav (audio) + grafik & caption.
# Tema (diluluskan): putih / golden yellow #FFC83D / hitam, Montserrat Black untuk tajuk,
# caption Montserrat Bold putih dalam kotak hitam bucu bulat 83%.
import json, html
TL = json.load(open('timeline.json')); TOTAL = TL['total']; DIAL_END = TL['dial_end']

CAPS = [  # (mula, tamat, baris...)  masa filem
    (0.08, 2.29, ['Kalau 10 per 10,']),
    (2.29, 3.23, ['saya bagi 11']),
    (3.30, 5.94, ['Tapi yang surprise elemen dia']),
    (5.94, 8.06, ['yang kita tak jangkalah,']),
    (8.10, 9.50, ['di luar jangkaan kita,']),
    (9.50, 11.33, ['is After-sales service dia']),
    (11.40, 13.80, ['Kita tak expect,', 'kita kebiasaannya, biasa']),
    (13.83, 15.10, ['developer ni biasa']),
    (15.10, 17.86, ["lepas serah kunci, that's it"]),
    (17.90, 19.50, ['Bila kita cakap je,']),
    (19.50, 22.39, ['tindakan tu diambil cepat']),
    (22.45, 24.10, ['Hari ni ada defect,']),
    (24.10, 26.28, ['kita ni, bagi tahu je,']),
    (26.30, 28.16, ['esok lusa dah sampai dah,']),
    (28.16, 29.16, ['dah siap dah']),
    (29.24, 31.66, ['So, something yang extra lah']),
    (31.70, 34.50, ['So, sangat-sangat berpuas hati']),
    (34.55, 37.96, ['Memang… memang', 'puas hati betul']),
]
for i in range(1, len(CAPS)): assert CAPS[i][0] >= CAPS[i-1][1] - 1e-6, CAPS[i]
assert CAPS[-1][1] <= DIAL_END

HOOK_OUT = 3.62; POP = 2.33
AS0, AS1 = 9.60, 11.36            # AFTER-SALES SERVICE (atas IMG_3772)
TP0, TP1 = 19.57, 22.40           # TINDAKAN PANTAS
FL0, FL1 = 22.60, 29.16           # LAPOR -> TINDAKAN -> SELESAI
FL_STEPS = [23.75, 26.32, 28.46]
TG0, TG1 = 29.64, 31.66           # tag hadiah tilam (serentak "something")
E0 = DIAL_END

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
      #shade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 820px;
               background: linear-gradient(180deg, rgba(10,14,22,.66) 0%, rgba(10,14,22,.40) 30%, rgba(10,14,22,.12) 65%, rgba(10,14,22,0) 100%); }}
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
      #endshade {{ position: absolute; inset: 0; background: rgba(0,0,0,.47); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <video id="base" class="clip full" src="assets/video/base.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1" muted playsinline></video>
      <audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="2" data-volume="1"></audio>

      <!-- HOOK -->
      <div id="hook" class="clip" data-start="0" data-duration="{HOOK_OUT+0.25:.2f}" data-track-index="10" style="position:absolute;inset:0;z-index:10">
        <div id="shade"></div>
        <div id="h1" class="hl" style="top:262px;font-size:62px;line-height:1">SERVIS AFTER-SALES</div>
        <div id="h2" class="hl gold" style="top:330px;font-size:94px;line-height:1">KLIEN BAGI</div>
        <div id="h3" class="hl gold" style="translate:2px 0;top:416px;font-size:178px;line-height:1">11/10!</div>
      </div>

      <!-- AFTER-SALES SERVICE -->
      <div id="as" class="clip" data-start="{AS0}" data-duration="{AS1-AS0:.2f}" data-track-index="11" style="position:absolute;inset:0;z-index:10">
        <div class="scrim" style="top:600px;height:330px"></div>
        <div id="as1" class="hl gold" style="translate:2px 0;top:640px;font-size:118px;line-height:1">AFTER-SALES</div>
        <div id="as2" class="hl" style="top:767px;font-size:118px;line-height:1">SERVICE</div>
      </div>

      <!-- TINDAKAN PANTAS -->
      <div id="tp" class="clip" data-start="{TP0}" data-duration="{TP1-TP0:.2f}" data-track-index="12" style="position:absolute;inset:0;z-index:10">
        <div class="scrim" style="top:260px;height:360px"></div>
        <div id="tp1" class="hl" style="translate:4px 0;top:300px;font-size:130px;line-height:1">TINDAKAN</div>
        <div id="tp2" class="hl gold" style="translate:-2px 0;top:440px;font-size:130px;line-height:1">PANTAS</div>
      </div>

      <!-- LAPOR -> TINDAKAN -> SELESAI -->
      <div id="flow" class="clip" data-start="{FL0}" data-duration="{FL1-FL0:.2f}" data-track-index="13" style="z-index:10">
        <span id="f0">LAPOR</span><span class="ar" id="a0">→</span><span id="f1">TINDAKAN</span><span class="ar" id="a1">→</span><span id="f2">SELESAI <span class="ar">✓</span></span>
      </div>

      <!-- TAG HADIAH -->
      <div id="tag" class="clip" data-start="{TG0}" data-duration="{TG1-TG0:.2f}" data-track-index="14" style="z-index:10">
        <span class="tb"><span class="bar"></span>Hadiah tilam rumah baharu</span>
      </div>

      <!-- PENUTUP (tanpa logo) -->
      <div id="end" class="clip" data-start="{E0}" data-duration="{TOTAL-E0:.2f}" data-track-index="15" style="position:absolute;inset:0;z-index:10">
        <div id="endshade"></div>
        <div id="e1" class="hl" style="top:780px;font-size:70px;line-height:1">PENYERAHAN KUNCI</div>
        <div id="e2" class="hl" style="top:863px;font-size:70px;line-height:1">BUKAN PENGAKHIRAN</div>
        <div id="e3" class="hl gold" style="top:946px;font-size:70px;line-height:1">PERKHIDMATAN KAMI.</div>
      </div>

      <!-- CAPTIONS -->
{cap_html()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // hook: baris 1-2 pop-up halus; 11/10! pop-up serentak "saya bagi 11"
      tl.fromTo("#h1", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, 0.10);
      tl.fromTo("#h2", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, 0.30);
      tl.set("#h3", {{ opacity: 0 }}, 0);
      tl.fromTo("#h3", {{ opacity: 0, scale: 0.88 }}, {{ opacity: 1, scale: 1.06, duration: 0.2, ease: "power2.out", immediateRender: false }}, {POP});
      tl.to("#h3", {{ scale: 1, duration: 0.2, ease: "power2.inOut" }}, {POP + 0.2:.2f});
      tl.to("#hook", {{ opacity: 0, duration: 0.25, ease: "sine.in" }}, {HOOK_OUT});
      // AFTER-SALES SERVICE
      tl.fromTo(["#as1", "#as2"], {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)", stagger: 0.12 }}, {AS0 + 0.02:.2f});
      tl.fromTo("#as .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {AS0});
      // TINDAKAN PANTAS
      tl.fromTo("#tp .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {TP0});
      tl.fromTo(["#tp1", "#tp2"], {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)", stagger: 0.12 }}, {TP0});
      tl.to("#tp", {{ opacity: 0, duration: 0.2 }}, {TP1 - 0.2:.2f});
      // LAPOR -> TINDAKAN -> SELESAI (langkah aktif emas)
      tl.fromTo("#flow", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {FL0});
      const steps = {json.dumps(FL_STEPS)};
      steps.forEach((t, i) => {{
        tl.set("#f" + i, {{ color: "#FFC83D" }}, t);
        if (i > 0) {{ tl.set("#f" + (i - 1), {{ color: "#FFFFFF" }}, t); tl.set("#a" + (i - 1), {{ color: "#FFFFFF" }}, t); }}
        tl.fromTo("#f" + i, {{ scale: 0.9 }}, {{ scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, t);
      }});
      tl.to("#flow", {{ opacity: 0, duration: 0.2 }}, {FL1 - 0.2:.2f});
      // tag hadiah tilam
      tl.fromTo("#tag .tb", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.8)" }}, {TG0});
      tl.to("#tag .tb", {{ opacity: 0, duration: 0.2 }}, {TG1 - 0.2:.2f});
      // penutup
      tl.fromTo("#endshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {E0});
      tl.fromTo(["#e1", "#e2", "#e3"], {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out", stagger: 0.25 }}, {E0 + 0.25:.2f});
      // captions: pop-up gaya sitcom
{cap_js()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(page)
print('ok', len(CAPS), 'captions')
