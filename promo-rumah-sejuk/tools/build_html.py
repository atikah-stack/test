import json
segs=json.load(open('tools/segs.json')); TALK=json.load(open('tools/total.json'))['TALK']
r=lambda x: round(x,3)
def M(c,x):
    for s in segs:
        if s['clip']==c and s['a']-1e-6<=x<=s['b']+1e-6: return r(s['start']+x-s['a'])
    # snap to nearest piece edge inside the same clip
    best=min((s for s in segs if s['clip']==c), key=lambda s: min(abs(x-s['a']),abs(x-s['b'])))
    return r(best['start'] if abs(x-best['a'])<abs(x-best['b']) else best['start']+best['dur'])
POSTER=3.6; OUT=2.0
END=r(TALK+POSTER+OUT)
# overlays: (id, file, start, end, z)
OV=[('ov-bata1','bata1.mp4',M('2',17.66),M('2',19.80)),
    ('ov-bata2','bata2.mp4',M('2',22.74),M('2',24.28)),
    ('ov-foil1','foil1.mp4',M('2',24.52),M('2',28.40)),
    ('ov-bata3','bata3.mp4',M('2',28.76),M('2',31.18)),
    ('ov-foil2','foil2.mp4',M('2',31.18),M('2',33.32)),
    ('ov-bata4','bata4.mp4',M('4',2.10),M('4',3.95)),
    ('ov-foil3','foil3.mp4',M('4',3.95),M('4',6.25))]
PO0,PO1=M('2',11.40),M('2',13.75)
vid=[]
for s in segs:
    vid.append(f'      <div id="cam-p{s["i"]:02d}" class="cam" style="z-index:{s["i"]+1}"><video id="p{s["i"]:02d}" class="clip shot" src="assets/shots/p{s["i"]:02d}.mp4" data-start="{s["start"]}" data-duration="{s["dur"]}" data-media-start="0" data-track-index="{1+s["i"]%2}" muted playsinline></video></div>')
for k,(i,f,a,b) in enumerate(OV):
    vid.append(f'      <div id="cam-{i}" class="cam" style="z-index:{20+k}"><video id="{i}" class="clip shot" src="assets/shots/{f}" data-start="{a}" data-duration="{r(b-a)}" data-media-start="0" data-track-index="3" muted playsinline></video></div>')
SFX=[('pop.mp3',0.05,0.72,0.22),('pop.mp3',0.38,0.72,0.18),('impact-bass-1.mp3',PO0,1.5,0.14),
     ('pop.mp3',M('2',15.22),0.72,0.16),('pop.mp3',M('2',21.10),0.72,0.16),('pop.mp3',M('3',5.82),0.72,0.16),
     ('pop.mp3',M('4',10.38),0.72,0.24),('whoosh-short.mp3',r(TALK-0.12),0.57,0.18),('whoosh-short.mp3',r(TALK+POSTER-0.1),0.57,0.12)]
aud="\n".join(f'      <audio id="fx{k}" class="clip" src="assets/{n}" data-start="{t}" data-duration="{d}" data-track-index="{10+k%2}" data-volume="{v}"></audio>' for k,(n,t,d,v) in enumerate(SFX))
cams=",".join(f'["#cam-p{s["i"]:02d}",{s["start"]},{s["dur"]}]' for s in segs)
P1=M('1',8.18); P1e=M('1',10.42)
P5=M('4',10.26); P6=M('4',14.70)
open('index.html','w').write(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam {{ position: absolute; inset: 0; transform-origin: 50% 38%; }}
      .shot {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join(vid)}
      <audio id="talk" class="clip" src="assets/shots/talk.m4a" data-start="0" data-duration="{TALK}" data-track-index="8" data-volume="1"></audio>
{aud}
      <div id="poster" data-composition-id="poster" data-composition-src="compositions/poster.html" data-start="{PO0}" data-duration="{r(PO1-PO0)}" data-track-index="4" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 35"></div>
      <div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{TALK}" data-track-index="5" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 40"></div>
      <div id="subs" data-composition-id="subs" data-composition-src="compositions/subs.html" data-start="0" data-duration="{TALK}" data-track-index="6" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index: 50"></div>
      <div id="poster2" data-composition-id="poster" data-composition-src="compositions/poster.html" data-start="{TALK}" data-duration="{POSTER}" data-track-index="4" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 60"></div>
      <div id="outro" data-composition-id="outro" data-composition-src="compositions/outro.html" data-start="{r(TALK+POSTER)}" data-duration="{OUT}" data-track-index="7" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 70"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // light alternating push on each talent piece
      [{cams}].forEach(([id, t, d], i) => {{
        const z = Math.min(0.012 * d, 0.04);
        tl.fromTo(id, {{ scale: i % 2 ? 1.0 + z : 1.0 }}, {{ scale: i % 2 ? 1.0 : 1.0 + z, duration: d, ease: "none" }}, t);
      }});
      // punch-in: "nak suruh rumah tu sejuk sikit"
      tl.to("#cam-p00", {{ scale: 1.14, duration: 0.25, ease: "power3.out" }}, {P1});
      // punch-in: "lima orang yang terawal" .. "klik link"
      tl.to("#cam-p11", {{ scale: 1.12, duration: 0.25, ease: "power3.out" }}, {P5});
      tl.to("#cam-p11", {{ scale: 1.0, duration: 0.35, ease: "power2.inOut" }}, {P6});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
# ---------- subtitles ----------
C=[('1',2.02,3.90,"Haa, <b>aircond</b> tu aircond lah,"),('1',3.98,6.16,"tapi tuan-puan ada terfikir dah"),('1',6.16,8.16,"nak berapa tahun kita buat rumah ni sebelum siap tu,"),('1',8.18,10.30,"nak suruh rumah tu <b>sejuk sikit?</b>"),
   ('2',0.40,2.12,"Janganlah rumah lengkap dengan pagar,"),('2',2.12,3.96,"siap gini <b>baru nak fikir</b>."),('2',3.96,6.05,"Masa bina tu kena fikir dah."),
   ('2',6.30,8.60,"Lalu ni tuan-puan,"),('2',8.60,10.40,"mana-mana pelanggan kita bina rumah dengan kita,"),('2',10.42,11.42,"boleh ni dah dapat"),('2',11.42,13.60,"<b>Promosi Pakej Rumah Sejuk</b>!"),
   ('2',14.33,17.25,"Mana-mana ambil <b>Pakej Silver</b> seperti ni,"),('2',17.66,19.80,"kita bagi <b>bata merah</b> dekat bahagian luar."),
   ('2',19.92,22.70,"Lepas tu kalau ambil <b>Pakej Gold</b> seperti ni,"),('2',22.74,24.20,"dapat <b>bata merah</b> dekat bahagian luar"),('2',24.52,28.30,"dan juga pemasangan <b>aluminium bubble foil</b> dekat bahagian atap."),
   ('2',28.76,31.18,"Dekat dinding pun kita <b>kurangkan haba</b>,"),('2',31.18,33.30,"dekat atap pun kita <b>kurangkan haba</b>."),
   ('3',1.25,2.36,"Haa, mari-mari kita tengok,"),('3',2.36,3.82,"ini bukan cerita seram, dia gelap sikit."),('3',3.82,5.70,"Lagu ni lah tuan-puan, kalau kita pasang"),('3',5.70,7.98,"<b>aluminium bubble foil</b>."),('3',8.60,10.62,"Kita pasang <b>sebelum kita pasang atap</b>."),
   ('4',1.36,3.90,"Kalau nak <b>upgrade</b> sendiri bata merah,"),('4',3.90,6.25,"nak beli pula aluminium bubble foil tu,"),('4',6.30,8.70,"<b>makan modal</b> jugak, tuan-puan weh!"),
   ('4',9.04,10.38,"Untuk promosi ni,"),('4',10.38,11.94,"kita nak <b>lima orang yang terawal</b> sahaja, deh."),('4',11.94,13.84,"Mana-mana orang <b>Kelate, Terengganu</b>,"),('4',13.84,14.70,"kalau nak bina rumah,"),('4',14.70,16.28,"<b>klik link bawah</b> selalu, deh.")]
rows=[]
for k,(c,a,b,t) in enumerate(C):
    s0,s1=M(c,a),M(c,b)
    cls='cap clip'+(' up' if PO0<=s0<PO1 else '')
    rows.append((k,s0,s1,t,cls))
divs="\n".join(f'    <div id="c{k}" class="{cls}" data-start="{a}" data-duration="{r(b-a)}"><span class="cap-in">{t}</span></div>' for k,a,b,t,cls in rows)
ids=",".join(f'["#c{k}",{a}]' for k,a,b,t,cls in rows)
open('compositions/subs.html','w').write(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; font-family: "Montserrat", sans-serif; }}
    .cap {{ position: absolute; left: 80px; top: 1340px; width: 840px; text-align: center; }}
    .cap.up {{ top: 1530px; }}
    .cap-in {{ display: inline-block; color: #fff; font-weight: 800; font-size: 46px; line-height: 1.2; -webkit-text-stroke: 7px rgba(0,0,0,0.85); paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,0.45); }}
    .cap-in b {{ color: #f6c33b; font-weight: 900; }}
  </style>
  <div id="root" data-composition-id="subs" data-width="1080" data-height="1920">
{divs}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    [{ids}].forEach(([id, t]) => {{
      tl.fromTo(id + " .cap-in", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.13, ease: "power2.out" }}, t);
    }});
    window.__timelines["subs"] = tl;
  </script>
</template>
''')
g=dict(HE=1.95,S0=M('2',15.22),S1=M('2',18.34),S2=M('2',19.92),G0=M('2',21.10),G1=M('2',22.96),G2=M('2',25.76),G3=M('2',28.40),
       F0=M('3',5.82),F1=M('3',8.06),N0=M('4',10.38),N1=M('4',11.94))
tpl=open('tools/gfx_template.html').read()
import re
tpl=re.sub(r'\{\{=(.*?)\}\}', lambda m: str(r(eval(m.group(1),{},g))), tpl)
for k,v in g.items(): tpl=tpl.replace('{{'+k+'}}',str(v))
open('compositions/gfx.html','w').write(tpl)
print(json.dumps(dict(END=END,TALK=TALK,PO0=PO0,PO1=PO1,**g)))
