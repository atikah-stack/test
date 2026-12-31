#!/usr/bin/env python3
"""Generate index.html (HyperFrames) from work/map.json + edl.py."""
import json, bisect
from edl import LABELS, SUBS

m = json.load(open('work/map.json')); FPS = m['fps']; frames = m['frames']; C = {c['id']: c for c in m['clips']}
TOTAL = round(len(frames) / FPS, 4)
def ot(cid, s):
    c = C[cid]; srcs = [frames[c['f0'] + k][1] for k in range(c['n'])]
    return round((c['f0'] + bisect.bisect_left(srcs, s)) / FPS, 3)
A0 = C['intro_b']['out_in'] - C['intro_b']['src_in']   # audio/subtitle offset (src -> out)
def so(s): return round(s + A0, 3)

HOOK_S = 51   # px, line 1 (line 2 = 115%) -> widths ~782 / ~714 px, measured with real Montserrat

labels = []
for no, name, dims, cid, s, hold in LABELS:
    t = ot(cid, s); labels.append((no, name, dims, t, hold))

OA = C['intro_a']['out_in'] - C['intro_a']['src_in']
def sp_(x): return round(x + (OA if x < C['intro_a']['src_out'] else A0), 3)
subs = [(sp_(a), sp_(b), txt) for a, b, txt in SUBS]
W = lambda s: round(s + A0, 3)
T_name = (sp_(9.98), round(sp_(9.98) + 2.6, 3))
T_area = W(17.14); T_bed = W(20.23); T_bath = W(21.76); T_specs_end = C['intro_b']['out_out']
P0, P1 = C['price']['out_in'], C['price']['out_out']

PIN = '<svg viewBox="0 0 24 24" width="44" height="44"><path fill="#FFC83D" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>'
BED = '<svg viewBox="0 0 48 32" width="66" height="44"><g fill="none" stroke="#FFC83D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4v25M3 22h42v7M45 22v-6a5 5 0 0 0-5-5H21v11"/><circle cx="12" cy="15" r="4"/></g></svg>'
BATH = '<svg viewBox="0 0 48 36" width="62" height="44"><g fill="none" stroke="#FFC83D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17h42M6 17v6a8 8 0 0 0 8 8h20a8 8 0 0 0 8-8v-6M12 31l-2 4M36 31l2 4M10 17V7a4 4 0 0 1 8 0"/><path d="M15 10h6"/></g></svg>'

h = []
h.append(f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; z-index:1; }}
.lay {{ position:absolute; z-index:5; pointer-events:none; }}
#hook {{ left:0; top:0; width:1080px; height:1040px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center;
        }}
#hook .l1 {{ font:800 {HOOK_S}px/1.12 Montserrat, sans-serif; color:#FFFFFF; white-space:nowrap; text-shadow:0 2px 4px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.35); }}
#hook .l2 {{ font:900 {HOOK_S*1.15:.2f}px/1.12 Montserrat, sans-serif; color:#FFC83D; white-space:nowrap; text-shadow:0 2px 4px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.35); }}
.sub {{ left:90px; width:900px; top:1290px; height:150px; display:flex; align-items:center; justify-content:center; text-align:center;
       font:600 46px/1.25 Poppins, sans-serif; color:#fff; text-shadow:0 1px 3px rgba(0,0,0,.85), 0 0 10px rgba(0,0,0,.35); }}
#subgrad {{ left:0; top:1180px; width:1080px; height:740px; background:linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,.28)); }}
.sky {{ left:0; width:1080px; text-align:center; color:#fff; text-shadow:0 2px 8px rgba(0,0,0,.45); }}
#name {{ top:250px; }}
#name .n {{ font:700 64px/1.1 Poppins, sans-serif; }}
#name .loc {{ margin-top:10px; display:flex; justify-content:center; align-items:center; gap:10px; font:600 44px/1.1 Poppins, sans-serif; }}
#area {{ top:230px; font:700 92px/1 Poppins, sans-serif; }}
#area .u {{ font:600 52px Poppins, sans-serif; color:#FFC83D; margin-left:14px; }}
.spec {{ font:600 50px/1 Poppins, sans-serif; display:flex; justify-content:center; align-items:center; gap:18px; }}
#bed {{ top:370px; }} #bath {{ top:448px; }}
#price {{ top:300px; }}
#price .k {{ font:600 50px/1.2 Poppins, sans-serif; }}
#price .v {{ font:800 112px/1.05 Montserrat, sans-serif; color:#FFC83D; }}
#lgrad {{ left:0; top:120px; width:820px; height:440px; background:radial-gradient(ellipse 520px 220px at 230px 390px, rgba(0,0,0,.30), rgba(0,0,0,0) 75%); }}
.lab {{ left:100px; top:330px; color:#fff; text-shadow:0 2px 8px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.4); }}
.lab .r {{ font:700 58px/1.15 Poppins, sans-serif; white-space:nowrap; }}
.lab .d {{ font:600 48px/1.2 Poppins, sans-serif; color:#FFC83D; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="vw" style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:1;overflow:hidden;transform-origin:540px 960px"><video id="base" class="clip" src="assets/video/base.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1" muted playsinline></video></div>
<audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="2" data-volume="1"></audio>
<div id="hook" class="lay clip" data-start="0" data-duration="4" data-track-index="3"><div class="l1">TERSERGAM INDAH BANGLO</div><div class="l2">MODEN TRADISIONAL!</div></div>
<div id="subgrad" class="lay clip" data-start="4" data-duration="{subs[-1][1]+0.3-4:.3f}" data-track-index="4"></div>
''')
for i, (a, b, t) in enumerate(subs):
    h.append(f'<div id="s{i}" class="lay sub clip" data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="5">{t}</div>\n')
SG = 'left:0;top:0;width:1080px;height:1000px;background:radial-gradient(ellipse 560px 250px at 540px 340px, rgba(0,0,0,.32) 0%, rgba(0,0,0,.13) 55%, rgba(0,0,0,0) 100%)'
sky_spans = [('sg1', T_name[0], T_name[1]), ('sg2', T_area, T_specs_end), ('sg3', P0, P1)]
for gid, a, b in sky_spans:
    h.append(f'<div id="{gid}" class="lay clip" data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="11" style="{SG}"></div>\n')
h.append(f'<div id="name" class="lay sky clip" data-start="{T_name[0]}" data-duration="{round(T_name[1]-T_name[0],3)}" data-track-index="6"><div class="n">En. Syakirin</div><div class="loc">{PIN}<span>Wakaf Tapai, Terengganu</span></div></div>\n')
h.append(f'<div id="area" class="lay sky clip" data-start="{T_area}" data-duration="{round(T_specs_end-T_area,3)}" data-track-index="6"><span id="num">0</span><span class="u">kps</span></div>\n')
h.append(f'<div id="bed" class="lay sky spec clip" data-start="{T_bed}" data-duration="{round(T_specs_end-T_bed,3)}" data-track-index="7">{BED}<span>4 Bilik Tidur</span></div>\n')
h.append(f'<div id="bath" class="lay sky spec clip" data-start="{T_bath}" data-duration="{round(T_specs_end-T_bath,3)}" data-track-index="8">{BATH}<span>3 Bilik Air</span></div>\n')
h.append(f'<div id="price" class="lay sky clip" data-start="{P0}" data-duration="{round(P1-P0,3)}" data-track-index="6"><div class="k">Harga asas bermula</div><div class="v">RM361,000</div></div>\n')
for no, name, dims, t, hold in labels:
    h.append(f'<div id="lg{no}" class="lay clip" data-start="{t}" data-duration="{hold}" data-track-index="9" style="left:0;top:0;width:1080px;height:1100px;background:radial-gradient(ellipse 560px 260px at 300px 420px, rgba(0,0,0,.28) 0%, rgba(0,0,0,.12) 55%, rgba(0,0,0,0) 100%)"></div>\n')
    h.append(f'<div id="lb{no}" class="lay lab clip" data-start="{t}" data-duration="{hold}" data-track-index="10"><div class="r">{name}</div><div class="d">{dims}</div></div>\n')
js = []
js.append(f'tl.set({{}}, {{}}, {TOTAL});')
js.append(f'tl.to("#vw", {{scale:1.04, duration:0.6, ease:"power1.inOut"}}, {sp_(6.2)}); tl.set("#vw", {{scale:1}}, {C["ins_A"]["out_in"]});')
js.append(f'tl.to("#vw", {{scale:1.045, duration:0.6, ease:"power1.inOut"}}, {W(22.75)}); tl.set("#vw", {{scale:1}}, {C["price"]["out_in"]});')
for i, (a, b, t) in enumerate(subs):
    js.append(f'tl.fromTo("#s{i}", {{opacity:0}}, {{opacity:1, duration:0.12, ease:"none", immediateRender:false}}, {a});')
for sel, t0, t1 in [('#name', *T_name), ('#area', T_area, T_specs_end), ('#bed', T_bed, T_specs_end), ('#bath', T_bath, T_specs_end), ('#price', P0, P1)]:
    js.append(f'tl.fromTo("{sel}", {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.3, ease:"power2.out", immediateRender:false}}, {t0});')
    js.append(f'tl.to("{sel}", {{opacity:0, duration:0.25, ease:"power1.in"}}, {round(t1-0.25,3)});')
for gid, a, b in sky_spans:
    js.append(f'tl.fromTo("#{gid}", {{opacity:0}}, {{opacity:1, duration:0.3, ease:"none", immediateRender:false}}, {a});')
    js.append(f'tl.to("#{gid}", {{opacity:0, duration:0.25, ease:"none"}}, {round(b-0.25,3)});')
js.append(f'const cnt = {{v:0}}; tl.to(cnt, {{v:2187, duration:0.5, ease:"power2.out", onUpdate:()=>{{document.getElementById("num").textContent=Math.round(cnt.v).toLocaleString("en-US");}}}}, {T_area});')
for no, name, dims, t, hold in labels:
    for sel in (f'#lb{no}', f'#lg{no}'):
        js.append(f'tl.fromTo("{sel}", {{opacity:0, y:{8 if sel.startswith("#lb") else 0}}}, {{opacity:1, y:0, duration:0.35, ease:"power2.out", immediateRender:false}}, {t});')
        js.append(f'tl.to("{sel}", {{opacity:0, duration:0.3, ease:"power1.in"}}, {round(t+hold-0.3,3)});')
h.append('<script>\nwindow.__timelines = window.__timelines || {};\nconst tl = gsap.timeline({ paused: true });\n' + '\n'.join(js) + '\nwindow.__timelines["main"] = tl;\n</script>\n</div>\n</body>\n</html>\n')
open('index.html', 'w').write(''.join(h))
json.dump({'labels': labels, 'subs': subs, 'name': T_name, 'area': T_area, 'bed': T_bed, 'bath': T_bath, 'price': [P0, P1], 'total': TOTAL}, open('work/gfx_times.json', 'w'), indent=1)
# speed check under each label
for no, name, dims, t, hold in labels:
    f0, f1 = int(t * FPS), int((t + hold) * FPS)
    sp = [(frames[k + 1][1] - frames[k][1]) * FPS for k in range(f0, f1 - 1)]
    print(f'{no:2d} {name:18s} {t:7.2f}-{t+hold:7.2f} speed {min(sp):.2f}-{max(sp):.2f}  clip-end {C[[c for c in C if C[c]["out_in"]<=t<C[c]["out_out"]][0]]["out_out"]:.2f}')
print('total', TOTAL)
