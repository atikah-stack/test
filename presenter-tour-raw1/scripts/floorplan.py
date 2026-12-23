# Clean vector reconstruction of the supplied ground-floor plan (IMG_4227). Coordinates = pixels of the source drawing (1320x1817),
# 25 px ~ 1 ft (from the drawing's 5' dimension: 642->767). Output: plan.json (geometry for animation) + clean SVGs.
import json,sys,math
# wall rects (x0,y0,x1,y1, gaps[(a,b)] along length, group)
W=[
 # ---- external envelope (walk order, clockwise from top-left)
 (204,186,1036,198,[(398,434),(596,674),(860,940)],'ext'),
 (1024,186,1036,1136,[(500,545),(700,792),(964,1054)],'ext'),
 (1024,1124,1132,1136,[],'ext'),
 (1120,1124,1132,1474,[(1212,1252),(1334,1412)],'ext'),
 (637,1461,1132,1474,[(688,730),(884,924)],'ext'),
 (638,1124,651,1474,[],'ext'),
 (302,1221,640,1233,[(396,436),(486,628)],'ext'),
 (302,884,314,1233,[(932,972),(1140,1176)],'ext'),
 (302,884,404,896,[],'ext'),
 (400,655,406,896,[],'rail'),
 (204,642,497,655,[],'ext'),
 (206,186,218,655,[(244,278),(329,401),(504,590)],'ext'),
 # ---- internal partitions
 (326,198,338,242,[],'int'),          # wash | bath3
 (218,318,298,328,[],'int'),          # wash | kitchen
 (323,306,497,318,[],'int'),          # bath3 | kitchen
 (494,198,506,486,[],'int'),          # kitchen | bedroom4
 (494,474,680,486,[],'int'),          # bedroom4 | dining
 (759,198,772,486,[],'int'),          # bedroom4 | bedroom3
 (850,474,1024,486,[],'int'),         # bedroom3 | bath2
 (855,550,868,606,[],'int'),          # bath2 left
 (850,595,1024,606,[],'int'),         # bath2 | bedroom2
 (759,593,772,896,[],'int'),          # dining | bedroom2
 (757,884,1024,896,[],'int'),         # bedroom2 | family
 (404,884,653,896,[],'int'),          # balcony/dining | living
 (494,593,506,678,[],'int'),          # kitchen-dining stub
 (730,1124,1024,1136,[],'int'),       # family | master
 (976,1268,987,1461,[],'int'),        # master | bath1
 (1051,1268,1120,1280,[],'int'),      # master | bath1 (top)
]
def segs(r):
    x0,y0,x1,y1,gaps,grp=r; out=[]
    if x1-x0>=y1-y0:
        y=(y0+y1)/2; t=y1-y0; a=x0
        for g0,g1 in sorted(gaps)+[(x1,x1)]:
            if g0>a: out.append(dict(x1=a,y1=y,x2=g0,y2=y,w=t,g=grp))
            a=g1
    else:
        x=(x0+x1)/2; t=x1-x0; a=y0
        for g0,g1 in sorted(gaps)+[(y1,y1)]:
            if g0>a: out.append(dict(x1=x,y1=a,x2=x,y2=g0,w=t,g=grp))
            a=g1
    return out
walls=[s for r in W for s in segs(r)]
# windows: (orientation, fixed, a, b, thickness centre)
win=[]
for x0,y0,x1,y1,gaps,grp in W:
    for a,b in gaps:
        if (x0,y0)==(206,186) and a==329: continue      # D2 door, not window
        if (x0,y0)==(302,1221) and a==486: continue     # D1 door
        if x1-x0>=y1-y0: win.append(dict(h=1,c=(y0+y1)/2,a=a,b=b,t=y1-y0))
        else: win.append(dict(h=0,c=(x0+x1)/2,a=a,b=b,t=x1-x0))
# doors: hinge, leaf end, arc end (arc centred on hinge)
doors=[
 dict(n='D1a',h=(486,1221),l=(486,1150),e=(557,1221)), dict(n='D1b',h=(628,1221),l=(628,1150),e=(557,1221)),
 dict(n='D2',h=(218,401),l=(288,401),e=(218,331)),
 dict(n='D3-4',h=(756,480),l=(756,404),e=(680,480)),
 dict(n='D3-3',h=(775,480),l=(775,404),e=(851,480)),
 dict(n='D3-2',h=(775,600),l=(775,676),e=(851,600)),
 dict(n='D4-2',h=(862,550),l=(918,550),e=(862,494)),
 dict(n='D4-3',h=(332,298),l=(388,298),e=(332,242)),
 dict(n='Dm',h=(733,1130),l=(733,1204),e=(659,1130)),
 dict(n='D4-1',h=(1049,1274),l=(1049,1336),e=(987,1274)),
]
# sliding door dining|balcony, fixtures
sliding=[(497,690,497,780),(503,770,503,872)]
fixtures=dict(
 counter=[(218,498),(266,498),(266,580),(364,580),(364,642)],
 sink=(226,518,262,575), hob=(271,599,345,638),
 wc=[(422,238,15,19),(943,552,14,17),(1082,1370,17,14)],
 basin=[(345,205,32,26),(872,563,30,26),(1090,1290,26,30)],
)
steps=[(471,1233,471,1280),(471,1258,628,1258),(471,1280,628,1280)]
porch=dict(rect=(212,1233,638,1562),cols=[(212,1226),(212,1562),(645,1562)])
rooms={
 'master':[(651,1136),(1120,1136),(1120,1268),(976,1268),(976,1461),(651,1461)],
 'bed2':[(772,606),(1024,606),(1024,884),(772,884)],
 'bed3':[(772,198),(1024,198),(1024,474),(772,474)],
 'bed4':[(506,198),(759,198),(759,474),(506,474)],
 'bath1':[(987,1280),(1120,1280),(1120,1461),(987,1461)],
 'bath2':[(868,486),(1024,486),(1024,595),(868,595)],
 'bath3':[(338,198),(494,198),(494,306),(338,306)],
}
labels=[('MASTER|BEDROOM',825,1290,'master'),('BEDROOM|2',898,735,'bed2'),('BEDROOM|3',898,325,'bed3'),('BEDROOM|4',632,325,'bed4'),
 ('BATH 1',1053,1440,'bath1'),('BATH 2',972,532,'bath2'),('BATH 3',430,292,'bath3'),('WASH',268,262,None),('KITCHEN',385,445,None),
 ('DINING|AREA',632,730,None),('BALCONY',452,770,'v'),('LIVING|AREA',476,1030,None),('FAMILY|AREA',890,1000,None),('PORCH',425,1400,None)]
VB=(188,172,1148,1582)
plan=dict(walls=walls,windows=win,doors=doors,sliding=sliding,fixtures=fixtures,steps=steps,porch=porch,rooms=rooms,labels=labels,viewBox=VB)
json.dump(plan,open(sys.argv[1]+'/plan.json','w'))
# ---------- static clean SVG
def svg(col='#fff',bg=None,lab=True,ref=None,op=1):
    x0,y0,x1,y1=VB; o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1-x0} {y1-y0}" width="{x1-x0}" height="{y1-y0}">']
    if ref: o.append(f'<image href="{ref}" x="0" y="0" width="1320" height="1817" opacity=".55"/>')
    if bg: o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{bg}"/>')
    o.append(f'<g stroke="{col}" fill="none" stroke-linecap="square" opacity="{op}">')
    for s in walls:
        w=s['w'] if s['g']!='rail' else 4
        o.append(f'<line x1="{s["x1"]}" y1="{s["y1"]}" x2="{s["x2"]}" y2="{s["y2"]}" stroke-width="{w}" stroke-linecap="butt"/>')
    for w in win:
        for d in (-w['t']/2+1.5,0,w['t']/2-1.5):
            if w['h']: o.append(f'<line x1="{w["a"]}" y1="{w["c"]+d}" x2="{w["b"]}" y2="{w["c"]+d}" stroke-width="1.6"/>')
            else: o.append(f'<line x1="{w["c"]+d}" y1="{w["a"]}" x2="{w["c"]+d}" y2="{w["b"]}" stroke-width="1.6"/>')
    for d in doors:
        (hx,hy),(lx,ly),(ex,ey)=d['h'],d['l'],d['e']; r=math.hypot(lx-hx,ly-hy)
        cross=(lx-hx)*(ey-hy)-(ly-hy)*(ex-hx); sweep=1 if cross>0 else 0
        o.append(f'<line x1="{hx}" y1="{hy}" x2="{lx}" y2="{ly}" stroke-width="3"/><path d="M{lx},{ly} A{r},{r} 0 0 {sweep} {ex},{ey}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    for a in sliding: o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}" stroke-width="3"/>')
    f=fixtures; o.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in f["counter"])}" stroke-width="2"/>')
    x,y,X,Y=f['sink']; o.append(f'<rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" rx="4" stroke-width="1.6"/>')
    x,y,X,Y=f['hob']; o.append(f'<rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" stroke-width="1.6"/>'+''.join(f'<circle cx="{cx}" cy="{cy}" r="8" stroke-width="1.4"/>' for cx in (290,326) for cy in (610,627)))
    for cx,cy,rx,ry in f['wc']: o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke-width="1.6"/>')
    for cx,cy,w_,h_ in f['basin']: o.append(f'<rect x="{cx-w_/2}" y="{cy-h_/2}" width="{w_}" height="{h_}" rx="5" stroke-width="1.6"/>')
    for a in steps: o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}" stroke-width="1.6"/>')
    x,y,X,Y=porch['rect']; o.append(f'<path d="M{x},{y} V{Y} H{X}" stroke-width="2" stroke-dasharray="10 7"/>')
    for cx,cy in porch['cols']: o.append(f'<rect x="{cx-13}" y="{cy-13}" width="26" height="26" stroke-width="2.5"/>')
    o.append('</g>')
    if lab:
        o.append(f'<g fill="{col}" font-family="Poppins, Montserrat, sans-serif" font-weight="600" text-anchor="middle" letter-spacing="1.5">')
        for t,x,y,k in labels:
            fs=17 if t.startswith('BATH') or t=='WASH' else 21
            if k=='v': o.append(f'<text x="{x}" y="{y}" font-size="17" transform="rotate(90 {x} {y})" dominant-baseline="middle">{t}</text>')
            elif '|' in t: a,b=t.split('|'); o.append(f'<text x="{x}" y="{y}" font-size="21">{a}</text><text x="{x}" y="{y+26}" font-size="21">{b}</text>')
            else: o.append(f'<text x="{x}" y="{y}" font-size="{fs}">{t}</text>')
        o.append('</g>')
    o.append('</svg>'); return '\n'.join(o)
D=sys.argv[1]
open(D+'/PELAN_LANTAI_BERSIH_putih_transparent.svg','w').write(svg())
open(D+'/PELAN_LANTAI_BERSIH_preview_gelap.svg','w').write(svg(bg='#22303c'))
open(D+'/_overlay_check.svg','w').write(svg(col='#e0005a',ref=sys.argv[2],lab=False,op=.85))
print(len(walls),'wall segs',len(win),'windows',len(doors),'doors')
