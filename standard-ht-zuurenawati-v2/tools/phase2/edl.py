import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
from events import all_events
from build import seg_end
def mmss(t): return f"{int(t//60)}:{t%60:05.2f}"
segs, dial, tp, track, dur, ev = all_events("A")
lbl = {e["room"]: e for e in ev if e["type"] == "room"}
print("| # | Output | Tempoh | Sumber (E) | Kelajuan | Bahagian |\n|---|---|---|---|---|---|")
for i, (a, b, s) in enumerate(track, 1):
    seq = [f"{v:.2f}×" for L, v0, v1 in s["pieces"] for v in (v0, v1)]
    sp = " → ".join(x for i, x in enumerate(seq) if i == 0 or x != seq[i - 1])
    print(f"| {i} | {mmss(a)}–{mmss(b)} | {b-a:.2f} s | {s['E0']:.2f}–{seg_end(s):.2f} | {sp} | {s['tag']} |")
print()
_, _, _, trB, durB, _ = all_events("B")
_, _, _, trT, durT, _ = all_events("A", True)
_, _, _, trBT, durBT, _ = all_events("B", True)
print("DUR A", round(dur,2), mmss(dur), "B", round(durB,2), mmss(durB), "A+T", round(durT,2), mmss(durT), "B+T", round(durBT,2), mmss(durBT))
pres = sum(b-a for a,b,s in track if s["kind"]=="presenter"); trav = sum(b-a for a,b,s in track if s["kind"]=="travel"); hold = sum(b-a for a,b,s in track if s["kind"]=="hold")
print("presenter", round(pres,2), "travel", round(trav,2), "reveal", round(hold,2))
print("\n| # | Ruang | Label (output) | Sumber reveal (E) | Kelajuan reveal |\n|---|---|---|---|---|")
for a, b, s in track:
    if s.get("room"):
        e = lbl[s["room"]]; print(f"| {s['room']} | {e['name']} {e['dim']} | {mmss(e['t0'])}–{mmss(e['t1'])} | {s['E0']:.2f}–{seg_end(s):.2f} | {s['pieces'][0][1]:.2f}× |")
