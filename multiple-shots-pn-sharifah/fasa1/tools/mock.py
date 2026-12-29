import json, os, re, sys
E = "/tmp/claude-0/s/472480194831/scratchpad/engS"; I = "/tmp/claude-0/s/472480194831/scratchpad/lucide/package/icons"
def icon(n, size, color="#FFFFFF", sw=1.8):
    s = open(f"{I}/{n}.svg").read(); inner = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
HEAD = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Mont;src:url('file://{E}/Montserrat-VF.ttf');font-weight:100 900}}
@font-face{{font-family:Pop;src:url('file://{E}/Poppins-SemiBold.ttf');font-weight:600}}
@font-face{{font-family:Pop;src:url('file://{E}/Poppins-Bold.ttf');font-weight:700}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
.bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.sh{{text-shadow:0 3px 12px rgba(0,0,0,.46),0 1px 3px rgba(0,0,0,.38)}}
.ic{{filter:drop-shadow(0 2px 6px rgba(0,0,0,.45));flex:none}}
--y{{}}
:root{{--y:#FFC83D}}
.hook{{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:Mont;line-height:1;white-space:nowrap}}
.hook .l1{{display:inline-block;font-weight:800;color:#fff}} .hook .l2{{display:inline-block;font-weight:900;color:var(--y);margin-top:16px}}
.shade{{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(rgba(0,0,0,.30),rgba(0,0,0,0))}}
.shadeb{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.34))}}
.mg{{position:absolute;font-family:Pop;color:#fff}}
.row{{display:flex;align-items:center;gap:22px}}
.lbl{{font-weight:600;font-size:34px;letter-spacing:2px}} .big{{font-weight:700;line-height:1}}
.bar{{width:64px;height:5px;background:var(--y);border-radius:3px;margin:16px 0}}
.g{{position:absolute;border:3px dashed;box-sizing:border-box;font:600 22px Pop;padding:6px}}
</style></head><body>"""
def hook_html(bg, guides=False, s1=None):
    g = ""
    if guides:
        g = """<div class="g" style="left:60px;top:240px;width:960px;height:1440px;border-color:#43E97B;color:#43E97B">KULIT / COVER 3:4 (y 240–1680)</div>
<div class="g" style="left:0;top:0;width:1080px;height:220px;border-color:#FF5A5A;color:#FF5A5A;border-style:solid;background:rgba(255,90,90,.12)">UI ATAS (0–220)</div>
<div class="g" style="left:0;top:1500px;width:1080px;height:420px;border-color:#FF5A5A;color:#FF5A5A;border-style:solid;background:rgba(255,90,90,.12)">UI BAWAH / KAPSYEN (1500–1920)</div>
<div class="g" style="left:900px;top:700px;width:180px;height:800px;border-color:#FF5A5A;color:#FF5A5A;border-style:solid;background:rgba(255,90,90,.12)">BUTANG</div>
<div class="g" style="left:60px;top:260px;width:960px;height:240px;border-color:#3DB8FF;color:#3DB8FF;text-align:right">ZON HOOK x 60–1020</div>"""
    return HEAD + f"""<img class="bg" src="file://{bg}"><div class="shade"></div>
<div class="hook sh"><span class="l1 lt" id="l1">4 BILIK TIDUR, 4 BILIK AIR</span><br><span class="l2 lt" id="l2">SIAP ADA BILIK SOLAT!</span></div>{g}
<script>
// largest size where both lines fit 940 px wide (x 70-1010); line 2 = 1.20 x line 1; no compression or letter-spacing change
function fit(){{const a=document.getElementById('l1'),b=document.getElementById('l2');let s=90;
 for(;s>30;s-=1){{a.style.fontSize=s+'px';b.style.fontSize=(s*1.2)+'px';if(a.getBoundingClientRect().width<=940&&b.getBoundingClientRect().width<=940)break;}}}}
</script></body></html>"""
def mg_html(bg, kind):
    y = "#FFC83D"
    if kind == "loc":
        body = f"""<div class="mg sh" style="left:84px;top:1160px"><div class="row">{icon('map-pin',64,y)}<div><div class="lt big" style="font-size:58px">SELISING</div>
<div class="lt lbl" style="margin-top:10px">PASIR PUTEH, KELANTAN</div></div></div></div>"""
    elif kind == "price":
        body = f"""<div class="mg sh" style="left:84px;top:1110px"><div class="row">{icon('tag',46,'#fff')}<div class="lt lbl">HARGA ASAS BERMULA</div></div><div class="bar"></div>
<div class="lt big" style="font-size:118px;color:{y}">RM384,000</div></div>"""
    elif kind == "kps":
        body = f"""<div class="mg sh" style="left:84px;top:1130px"><div class="row">{icon('scaling',60,y)}<div><span class="lt big" style="font-size:112px">2,324</span>
<span class="big" style="font-size:52px;color:{y};margin-left:12px">KPS</span></div></div><div class="lt lbl" style="margin-top:26px;opacity:.92">KELUASAN BINAAN</div></div>"""
    elif kind == "bed":
        body = f"""<div class="mg sh" style="left:84px;top:1180px"><div class="row">{icon('bed-double',84,y)}<div><span class="lt big" style="font-size:112px;color:{y}">4</span>
<span class="big" style="font-size:54px;margin-left:14px">BILIK TIDUR</span></div></div></div>"""
    elif kind == "bath":
        body = f"""<div class="mg sh" style="left:84px;top:1180px"><div class="row">{icon('bath',84,y)}<div><span class="lt big" style="font-size:112px;color:{y}">4</span>
<span class="big" style="font-size:54px;margin-left:14px">BILIK AIR</span></div></div></div>"""
    elif kind == "info":
        rows = [("bed-double", "4", "BILIK TIDUR"), ("bath", "4", "BILIK AIR"), ("moon-star", "1", "BILIK SOLAT")]
        r = "".join(f"""<div class="row" style="margin:0 0 30px"><div style="width:76px;display:flex;justify-content:center">{icon(i,66,'#fff')}</div>
<span class="lt big" style="font-size:84px;color:{y};width:62px;text-align:center">{n}</span><span class="big" style="font-size:52px">{t}</span></div>""" for i, n, t in rows)
        body = f"""<div class="mg sh" style="left:84px;top:1010px">{r}</div>"""
    return HEAD + f"""<img class="bg" src="file://{bg}"><div class="shadeb"></div>{body}</body></html>"""
jobs = []
F = f"{E}/fr"; M = f"{E}/mock"
for name, html in [("hook", hook_html(f"{F}/hook.png")), ("hook_zon", hook_html(f"{F}/hook.png", True))]:
    open(f"{M}/{name}.html", "w").write(html); jobs.append(dict(html=f"{M}/{name}.html", out=f"{M}/{name}.png"))
for kind, bg in [("loc", "loc"), ("price", "price"), ("kps", "kps"), ("bed", "bed"), ("info", "info"), ("bath", "bath")]:
    open(f"{M}/mg_{kind}.html", "w").write(mg_html(f"{F}/{bg}.png", kind)); jobs.append(dict(html=f"{M}/mg_{kind}.html", out=f"{M}/mg_{kind}.png"))
json.dump(jobs, open(f"{M}/jobs.json", "w"))
