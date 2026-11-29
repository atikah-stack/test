#!/usr/bin/env python3
"""Mahligai Idaman x Gubah Bina - Open Day (corporate cut): 1080x1920, 60 fps, ~50 s.
Overlays play at 1x or 0.5x only, so every output frame maps to a whole source frame (no judder).

The presenter take is trimmed of its silent lead-in, four empty pauses and the tail after "bye"
(SEGS, source seconds); every time below is written in SOURCE seconds and mapped with T(). Overlay footage from the Drive folder covers
the lines it illustrates (muted). The Open Day poster appears once, as a 4 s outro after "bye". Safe zone: top 15% (Y < 288) and bottom 20% (Y > 1536) carry nothing.
"""
import json, re

WHT, YEL, INK = "#FFFFFF", "#FFD54A", "#15171B"
SAFE_TOP, SAFE_BOT = 288, 1380   # social safe area: x 60-940 (right side keeps clear of the TikTok/Reels buttons), y 288-1380
SEGS = [(1.52, 5.87), (6.02, 8.30), (8.61, 34.95), (35.17, 42.72), (42.87, 47.95)]
starts, t = [], 0.0
for a, b in SEGS:
    starts.append(round(t, 3)); t += b - a
TALK = round(t, 3)
OUTRO = 4.0   # poster only after 'bye', 4 s
FILM = round(TALK + OUTRO, 2)


def T(src):
    """source second -> film second (inside a removed gap snaps to the next segment)"""
    for (a, b), st in zip(SEGS, starts):
        if src < a:
            return st
        if src <= b:
            return round(st + src - a, 3)
    return TALK

# overlays: (clip, film start, film end, media start, speed)
OV = [   # every overlay holds >= ~2 s so it reads, not flickers
    ("paving-1", 6.55, 8.30, 0.0, 1.0),     # "apa kata kita lengkapkan sekali" - finished paving (Gubah Bina photo)
    ("IMG_1884", 14.45, 17.40, 1.0, 1.0),   # "kerjasama dengan Gubah Bina" - Gubah Bina logo wall
    ("IMG_1885", 18.90, 21.00, 0.6, 1.0),   # "pakar pemasangan paving block" - sample
    ("IMG_1894", 21.00, 23.00, 0.8, 1.0),   # hexagon sample
    ("IMG_1906", 23.00, 25.10, 0.5, 1.0),   # "melalui kerjasama ni, pelanggan MI" - consultation
    ("paving-2", 28.00, 30.00, 0.0, 1.0),   # "untuk pemasangan paving block" - finished paving photo
    ("drone-vert", 30.00, 31.90, 1.0, 1.0), # "maka banglo tuan-puan semua" - drone over a paved yard
    ("drone-land", 31.90, 34.95, 0.5, 1.0), # "halamannya lebih luas, menarik serta lengkap" - aerial of the paved house
]
vids = [f'      <video id="t{k}" class="clip full tal" src="assets/video/talent.mp4" data-start="{st}" data-duration="{round(b - a, 3)}" '
        f'data-media-start="{a}" data-track-index="1" playsinline data-has-audio="true" data-volume="1" data-fade-in="0.03" data-fade-out="0.03"></video>'
        for k, ((a, b), st) in enumerate(zip(SEGS, starts))]
OV = [(c, T(s), T(e), m, r) for c, s, e, m, r in OV]
for i, (c, s, e, m, r) in enumerate(OV):
    vids.append(f'      <div id="w{i}" class="bw"><video id="o{i}" class="clip full" src="assets/video/{c}.mp4" data-start="{s}" '
                f'data-duration="{round(e - s, 3)}" data-media-start="{m}" data-playback-rate="{r}" data-track-index="2" muted playsinline></video></div>')
# fade out only when the next overlay does not start right away (contiguous ones cross-fade)
push = [(i, s, round(e - s, 3), 0 if i + 1 < len(OV) and abs(OV[i + 1][1] - e) < 0.05 else 1) for i, (c, s, e, m, r) in enumerate(OV)]
talz = [(k, st, round(b - a, 3)) for k, ((a, b), st) in enumerate(zip(SEGS, starts))]

AUD = [f'      <audio id="bgm" class="clip" src="assets/bgm/track.mp3" data-start="0" data-duration="{FILM}" data-track-index="7" data-volume="0.07" data-fade-out="1.5"></audio>']


def sfx(name, f, at, d, v, film=False):
    at = at if film else T(at)
    AUD.append(f'      <audio id="sx-{name}" class="clip" src="assets/sfx/{f}.mp3" data-start="{round(at, 3)}" '
               f'data-duration="{d}" data-track-index="{4 + len(AUD) % 3}" data-volume="{v}"></audio>')


for a in [("hook", "impact-bass-1", 0.2, 1.6, 0.2), ("hk2", "pop", 1.6, 0.72, 0.18),
          ("o1", "whoosh-short", 6.5, 0.57, 0.15), ("od", "whoosh", 8.9, 0.57, 0.17), ("odp", "pop", 9.6, 0.72, 0.18),
          ("gb", "whoosh-short", 14.4, 0.57, 0.15), ("gbp", "impact-bass-2", 14.6, 2.0, 0.18),
          ("pv", "whoosh-short", 18.85, 0.57, 0.15), ("pvp", "pop", 19.4, 0.72, 0.17),
          ("hi", "whoosh", 26.8, 0.57, 0.17), ("hip", "impact-bass-1", 26.97, 1.6, 0.22),
          ("ls", "whoosh-short", 29.95, 0.57, 0.14), ("lsp", "pop", 32.65, 0.72, 0.16),
          ("jg", "whoosh", 35.2, 0.57, 0.16), ("jgp", "pop", 35.7, 0.72, 0.17),
          ("x", "whoosh-short", 42.95, 0.57, 0.15), ("xp", "pop", 43.3, 0.72, 0.18),
          ]:
    sfx(*a)
sfx("out", "whoosh", TALK - 0.25, 0.57, 0.2, True); sfx("out2", "sparkle", TALK + 0.4, 1.6, 0.18, True)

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
      .bw {{ position: absolute; inset: 0; overflow: hidden; z-index: 2; }}
      #wt {{ position: absolute; inset: 0; overflow: hidden; z-index: 1; }}
      #shade {{ position: absolute; inset: 0; z-index: 3; pointer-events: none;
        background:
          linear-gradient(180deg, rgba(0,0,0,0) 58%, rgba(0,0,0,.06) 62%, rgba(0,0,0,.17) 66.5%, rgba(0,0,0,.28) 71%, rgba(0,0,0,.32) 76%, rgba(0,0,0,.38) 82%, rgba(0,0,0,.47) 90%, rgba(0,0,0,.56) 100%),
          linear-gradient(180deg, rgba(12,14,18,.62) 0%, rgba(12,14,18,.5) 22%, rgba(12,14,18,.28) 33%, rgba(12,14,18,0) 44%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{FILM}" data-width="1080" data-height="1920">
      <div id="wt">
{chr(10).join(vids[:len(SEGS)])}
      </div>
{chr(10).join(vids[len(SEGS):])}
      <div id="shade" class="clip" data-start="0" data-duration="{TALK}"></div>
      <div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{FILM}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
{chr(10).join(AUD)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // overlays: soft 0.3 s dissolve in (over the previous shot), slow push, dissolve out to the presenter
      {json.dumps(push)}.forEach(([i, s, d, fo]) => {{
        tl.fromTo("#w" + i, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "sine.inOut" }}, s);
        tl.fromTo("#o" + i, {{ scale: 1.06 }}, {{ scale: 1.0, duration: d, ease: "none" }}, s);
        if (fo) tl.to("#w" + i, {{ opacity: 0, duration: 0.3, ease: "sine.inOut" }}, s + d - 0.3);
      }});
      // presenter segments alternate framing so each tightened cut reads as a camera move
      {json.dumps(talz)}.forEach(([k, s, d]) => {{
        const z = k % 2 ? 1.07 : 1.0;
        tl.fromTo("#t" + k, {{ scale: z }}, {{ scale: z + 0.03, duration: d, ease: "none" }}, s);
      }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)

H, J, BOXES = [], [], []
# Corporate social-safe layout: x 100-900 (right 180 px clear for app buttons), y 250-1500.
SAFE_TOP, SAFE_BOT, SAFE_L, SAFE_R = 250, 1500, 180, 900   # centred on x=540: 720 wide, right 180 px clear


def tin(sel, at, kind="up", d=0.5):
    frm = {"up": "{ opacity: 0, y: 18 }", "fade": "{ opacity: 0 }"}[kind]
    J.append(f'tl.fromTo("{sel}", {frm}, {{ opacity: 1, y: 0, duration: {d}, ease: "power2.out" }}, {round(at, 3)});')


def hide(sel):
    J.append(f'tl.set("{sel}", {{ opacity: 0 }}, 0);')


def fit(text, size, k=0.72, maxw=700):
    lines = re.sub(r"<[^>]+>", "", text.replace("<br/>", "\n")).replace("&amp;", "&").split("\n")
    return int(min(size, maxw / (k * max(len(l) for l in lines))))


HEAD_TOP = 360


def head(gid, s, e, white, yellow, wsize=64, ysize=88):
    s, e = T(s), T(e)
    BOXES.append((gid, HEAD_TOP, 300))
    H.append(f'    <div class="grp clip" id="{gid}" data-start="{s}" data-duration="{round(e - s, 3)}" style="top:{HEAD_TOP}px">'
             f'<div class="hw" id="{gid}w" style="font-size:{fit(white, wsize)}px">{white}</div>'
             f'<div class="hy" id="{gid}y" style="font-size:{fit(yellow, ysize)}px">{yellow}</div></div>')
    tin(f"#{gid}w", s); hide(f"#{gid}y"); tin(f"#{gid}y", s + 0.2)
    J.append(f'tl.to("#{gid}", {{ opacity: 0, duration: 0.3, ease: "power1.in" }}, {round(e - 0.3, 3)});')


head("g1", 1.60, 6.45, "RUMAH DAH SIAP,", "HALAMAN BELUM<br/>LENGKAP?")
head("g2", 9.55, 14.30, "OPEN DAY", "MAHLIGAI IDAMAN")
head("g4", 19.30, 23.00, "PAKAR PEMASANGAN", "PAVING BLOCK")
head("g5", 26.90, 30.00, "HARGA ISTIMEWA", "UNTUK PELANGGAN MI")
head("g6", 32.60, 34.95, "HALAMAN LEBIH", "LUAS &amp; MENARIK")

# Open Day details: flat typography, small pin icons, no boxes
PIN = f'<svg viewBox="0 0 48 64" width="30" height="40"><path d="M24 1C11.3 1 1 11.3 1 24c0 16.5 23 39 23 39s23-22.5 23-39C47 11.3 36.7 1 24 1z" fill="{YEL}"/><circle cx="24" cy="24" r="8.5" fill="#0E1014"/></svg>'
BOXES.append(("g7", HEAD_TOP, 660))
H.append(f'''    <div class="grp clip" id="g7" data-start="{T(35.17)}" data-duration="{round(T(38.95) - T(35.17), 3)}" style="top:{HEAD_TOP}px">
      <div class="hw" id="g7h" style="font-size:58px">JOM HADIR</div><div class="hy" id="g7y" style="font-size:80px">OPEN DAY 2026</div>
      <div class="loc" id="g7a">{PIN}<div><div class="lt">Grand Riverview Hotel, Kota Bharu</div><div class="ld">10 Disember 2026 (Khamis)</div></div></div>
      <div class="loc" id="g7b">{PIN}<div><div class="lt">Duyong Marina &amp; Resort, K. Terengganu</div><div class="ld">19 Disember 2026 (Sabtu)</div></div></div>
      <div class="note" id="g7c">Yuran <b>RM49</b> · Boleh bawa pasangan<br/><b>100 slot</b> setiap lokasi</div>
    </div>''')
tin("#g7h", T(35.17)); hide("#g7y"); tin("#g7y", T(35.37))
for sel, at in [("#g7a", 35.9), ("#g7b", 36.6), ("#g7c", 37.3)]:
    hide(sel); tin(sel, T(at))
J.append(f'tl.to("#g7", {{ opacity: 0, duration: 0.3 }}, {round(T(38.95) - 0.3, 3)});')

# final poster: full frame, exactly 4 s, nothing on top
H.append(f'    <div class="clip poster" id="poster" data-start="{TALK}" data-duration="{OUTRO}"><img class="pblur" src="assets/img/poster.jpg" alt="" /><img class="pimg" src="assets/img/poster.jpg" alt="" /></div>')
BOXES.append(("poster", 275, 1200))

# subtitles: Montserrat Medium, white, selected keywords in yellow, no boxes, slightly below centre
SUBS = [
    (1.52, "Rumah dah siap cantik dah,"), (3.44, "tapi halaman tu kan macam kurang menyerlah."),
    (6.22, "Apa kata kita lengkapkan sekali?"), (8.00, "Bersempena dengan **Open Day Mahligai Idaman**,"),
    (11.11, "kami akan membawakan sesuatu yang istimewa"), (13.01, "buat pelanggan kami,"),
    (14.00, "yang mana Mahligai Idaman bakal menjalinkan kerjasama"), (17.00, "dengan **Gubah Bina**,"),
    (18.00, "iaitu pakar pemasangan **paving block**"), (21.00, "untuk halaman rumah anda."),
    (23.00, "Melalui kerjasama ni, pelanggan Mahligai Idaman"), (25.97, "bakal menikmati **harga istimewa**"),
    (28.01, "untuk pemasangan paving block."), (30.00, "Maka banglo tuan-puan semua,"),
    (31.89, "halamannya **lebih luas, menarik** serta lengkap."), (35.00, "Jadi **jangan lepaskan peluang**"),
    (36.75, "untuk hadir ke Open Day Mahligai Idaman."), (39.00, "Untuk maklumat lanjut tentang Open Day,"),
    (41.66, "boleh rujuk poster ni."), (43.00, "**Mahligai Idaman x Gubah Bina**,"),
    (44.62, "jumpa anda dekat sana."), (46.00, "Bye!"),
]
SUB_TOP, SUB_H = 1330, 160
BOXES.append(("subs", SUB_TOP, SUB_H))
cues = []
for i, (s, t) in enumerate(SUBS):
    e = SUBS[i + 1][0] if i + 1 < len(SUBS) else 47.95
    s, e = T(s), T(e)
    html = "".join(f'<b>{x}</b>' if k % 2 else x for k, x in enumerate(t.split("**")))
    cues.append(f'      <div class="cue clip" id="c{i}" data-start="{s}" data-duration="{round(e - s, 3)}"><span>{html}</span></div>')
    J.append(f'tl.fromTo("#c{i} span", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {s});')
H.append('    <div class="subs">\n' + "\n".join(cues) + '\n    </div>')   # last child = top layer

for bid, top, h in BOXES:
    assert SAFE_TOP <= top and top + h <= SAFE_BOT, (bid, top, h)

SH = "text-shadow: 0 2px 4px rgba(0,0,0,.45), 0 4px 18px rgba(0,0,0,.5);"
CSS = f'''
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: Montserrat, sans-serif; color: {WHT}; }}
    .grp {{ position: absolute; left: {SAFE_L}px; width: {SAFE_R - SAFE_L}px; display: flex; flex-direction: column; align-items: center; }}
    .hw {{ font-weight: 700; line-height: 1.08; letter-spacing: .005em; text-align: center; white-space: nowrap; color: {WHT}; {SH} }}
    .hy {{ font-weight: 700; line-height: 1.04; letter-spacing: -.005em; text-align: center; white-space: nowrap; color: {YEL}; margin-top: 4px; {SH} }}
    .loc {{ display: flex; align-items: center; justify-content: center; gap: 12px; margin-top: 24px; text-align: left; }}
    .lt {{ font-weight: 600; font-size: 27px; color: {WHT}; white-space: nowrap; {SH} }}
    .ld {{ font-weight: 700; font-size: 33px; color: {YEL}; margin-top: 2px; {SH} }}
    .note {{ margin-top: 24px; font-weight: 600; font-size: 27px; line-height: 1.35; color: {WHT}; text-align: center; {SH} }}
    .note b {{ color: {YEL}; font-weight: 700; }}
    .poster {{ position: absolute; inset: 0; background: #0E1014; }}
    .pblur {{ position: absolute; inset: -60px; width: 1200px; height: 2040px; object-fit: cover; filter: blur(34px) brightness(.45); }}
    .pimg {{ position: absolute; left: 202px; top: 275px; width: 675px; height: 1200px; object-fit: contain; border-radius: 10px; box-shadow: 0 16px 50px rgba(0,0,0,.5); }}
    .subs {{ position: absolute; left: {SAFE_L}px; width: {SAFE_R - SAFE_L}px; top: {SUB_TOP}px; height: {SUB_H}px; }}
    .cue {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; }}
    .cue span {{ display: block; max-width: 720px; font-weight: 500; font-size: 42px; line-height: 1.3; color: #FFFFFF; opacity: 1; text-shadow: 0 2px 3px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.35); -webkit-font-smoothing: antialiased; }}
    .cue b {{ color: {YEL}; font-weight: 600; }}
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
print("film", FILM)
