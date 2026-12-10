import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from events import all_events
from plan import KEEP, REMOVED, HERO
from build import piece_T
from src import PTS
from rooms import ROOMS
def E(R): return PTS[min(len(PTS)-1,int(round(R*25)))]
def exist(e):
    return 1.0 if e<30.85 else (1.70 if e<197.5 else (4.8 if e<198.0 else 4.08))
def mmss(t): return f"{int(t//60)}:{t%60:05.2f}"
segs,dial,tp,track,dur,ev=all_events("A",only_confirmed=False)
rows=[]
for n,(a,b,s) in enumerate(track,1):
    R0=s["R0"]; R=R0; sp=[]; 
    for L,v0,v1 in s["pieces"]:
        sp.append(f"{v0:.1f}×" if abs(v0-v1)<1e-6 else f"{v0:.1f}→{v1:.1f}× (ease)")
        R+=L
    e0,e1=E(R0),E(R)
    ex=exist((e0+e1)/2)
    ovs=[x for x in ev if x["t0"]<b and x["t1"]>a]
    ovt=[]
    for x in ovs:
        if x["type"]=="room": ovt.append(f"Label: {x['name']} / {x['dim']}")
        elif x["type"]=="card": ovt.append("Kad: "+(x.get("title") or (str(x.get('count') or x.get('value'))+' '+x.get('label',''))))
        elif x["type"]=="hook": ovt.append("Hook")
        elif x["type"]=="spec": ovt.append("Spek: "+" + ".join((str(i.get("title") or ((str(x.get("count")) if x.get("count") else i.get("value"))+" "+(i.get("unit") or i.get("label") or ""))).strip()) for i in x["items"]))
        elif x["type"]=="usp": ovt.append("USP: "+x["text"])
        elif x["type"]=="price": ovt.append("Harga asas")
        elif x["type"]=="info": ovt.append("Ringkasan spek")
    if any(x["type"]=="sub" for x in ovs): ovt.insert(0,"Subtitle")
    fx=[]
    z=s.get("zoom",[])
    if z and (z[0][1][0]!=1.0 or len(z)>1): fx.append("punch-in %.2f×"%z[0][1][0] if len(z)==1 else "push-in %.2f→%.2f×"%(z[0][1][0],z[-1][1][0]))
    if s.get("kind")=="travel": fx.append("blend frame asli (motion blur)")
    if s.get("cut_in"): fx.append(s["cut_in"])
    if s.get("fade_out"): fx.append("fade ke hitam")
    if s.get("dim"): fx.append("redup 38% di bawah teks")
    rows.append(f"| {n} | {mmss(a)}–{mmss(b)} | {b-a:.2f} | {e0:.2f}–{e1:.2f} | {ex:.2f}× | {' · '.join(sp)} | {s['tag']} | {'; '.join(ovt) or '—'} | {'; '.join(fx) or '—'} |")
print("\n".join(rows))
print("\nDUR",dur)
print("\nREMOVED:")
for a,b,w in REMOVED: print(f"| {a:.2f}–{b:.2f} | {b-a:.2f} | {w} |")
print("\nSUBS:")
for x in ev:
    if x["type"]=="sub": print(f"| {mmss(x['t0'])}–{mmss(x['t1'])} | {x['text']} | {', '.join(x['hl']) or '—'} |")
