import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import json
import final as F
from build import seg_end
from plan import broll_window
def mmss(t): return f"{int(t//60)}:{t%60:05.2f}"
segs, dial, tp, track, dur, ev = F.timeline()
lbl = {e["room"]: e for e in ev if e["type"] == "room"}
L=[]; p=L.append
p("| # | Output | Tempoh | Sumber (s) | Kelajuan | Bahagian |\n|---|---|---|---|---|---|")
for i, (a, b, s) in enumerate(track, 1):
    vs=[v for _,v0,v1 in s["pieces"] for v in (v0,v1)]
    if s["kind"]=="outro": sp="1.00× (24 fps asal)"; src="outro 0.00–4.17"
    else:
        sp=f"{vs[0]:.2f}×" if max(vs)-min(vs)<0.01 else f"{vs[0]:.2f}× → maks {max(vs):.2f}× → {vs[-1]:.2f}×"; src=f"{s['E0']:.2f}–{seg_end(s):.2f}"
    p(f"| {i} | {mmss(a)}–{mmss(b)} | {b-a:.2f} s | {src} | {sp} | {s['tag']} |")
bw=broll_window(False)
p(f"\nB-roll drone (overlay, audio presenter berterusan): {mmss(bw[0])}–{mmss(bw[1])} ({bw[1]-bw[0]:.2f} s, 240 frame, dissolve masuk 0.3 s, clean cut keluar).")
p(f"\n**Durasi akhir: {dur:.2f} s ({mmss(dur)})**")
p("\n| # | Ruang | Ukuran | Label (output) | Reveal sumber (s) | Kelajuan reveal |\n|---|---|---|---|---|---|")
for a, b, s in track:
    if s.get("room"):
        e = lbl[s["room"]]; p(f"| {s['room']} | {e['name']} | {e['dim']} | {mmss(e['t0'])}–{mmss(e['t1'])} | {s['E0']:.2f}–{seg_end(s):.2f} | {s['pieces'][0][1]:.2f}× |")
p("\n| Grafik | Output | Kandungan |\n|---|---|---|")
for e in ev:
    if e["type"] in ("room","sub"): continue
    txt={"hook3":"KALAU KORANG / CAT LOVERS, / WAJIB TENGOK RUMAH NI!","client":e.get("name","")+" · "+e.get("loc",""),"counter":"KELUASAN SEBENAR RUMAH · 2,928 KPS · Pembetulan keluasan: 2,928 KPS",
         "spec":" | ".join(f"{i['value']} {i['label']}" for i in e.get("items",[])),"usp":"ikon kucing + BILIK KHAS KUCING","info":"Banglo Setingkat · 2,928 KPS · Kok Lanas, Kelantan","price":"Harga asas bermula RM483,120"}.get(e["type"],e["type"])
    p(f"| {e['type']} | {mmss(e['t0'])}–{mmss(e['t1'])} | {txt} |")
p("\n| Subtitle | Output | Teks |\n|---|---|---|")
for i,e in enumerate([e for e in ev if e["type"]=="sub"],1):
    p(f"| {i} | {mmss(e['t0'])}–{mmss(e['t1'])} | {' '.join(w[0] for w in e['words'])} |")
au=json.load(open("/tmp/claude-0/s/472480194831/scratchpad/final/audio.json"))
p("\n| SFX (Version A sahaja) | Output | Tujuan |\n|---|---|---|")
for k,t,w in au["cues"]: p(f"| {k} | {mmss(t)} | {w} |")
open("/tmp/claude-0/s/472480194831/scratchpad/final/timeline.md","w").write("\n".join(L)); print("\n".join(L[:3])); print(len(L))
