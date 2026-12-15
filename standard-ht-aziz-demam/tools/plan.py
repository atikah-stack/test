"""Aziz Demam — master edit plan (EDL). Every preview is an excerpt of this one timeline."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from core import build_track, seg_dur

HOLD = 1.2      # room showcase speed (brief: 1.0-1.2x)
RAMP = 0.5      # output seconds per ease ramp
VMAX = 3.0      # travel cap (brief: 2.0-3.0x)

def travel(D, vin, vout, hi=VMAX, lo=2.0, target=2.2):
    vmax = max(lo, min(hi, D / target))
    La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    while La + Ld > D * 0.9 and vmax > max(vin, vout) + 0.05:
        vmax -= 0.1; La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    if La + Ld > D: return [(D, vin, vout)]
    return [(La, vin, vmax), (D - La - Ld, vmax, vmax), (Ld, vmax, vout)]

# ---------------- presenter clean cut (source seconds of the raw file) ----------------
KEEP = [(0.00, 9.17), (10.44, 11.19), (11.60, 21.45)]
REMOVED = [(9.17, 10.44, "jeda + “aa… di mana,” (penyambung/filler) — dibuang, ayat bermula terus dengan “Keluasan rumah ni”"),
           (11.19, 11.60, "“berkeluasan” (ulangan “keluasan”) — dibuang, terus ke “2,289 kaki persegi”")]
def o(src):
    t = 0.0
    for a, b in KEEP:
        if a <= src <= b: return t + src - a
        t += b - a
    raise ValueError(src)
T_PRES = sum(b - a for a, b in KEEP)          # 19.77 s; the last keep continues into the walk to the house (no cut)

# B-roll inserts over the presenter (output seconds) — audio continues underneath (J/L cuts)
BROLL = [
    dict(t0=6.70, t1=8.30, src="X1", R0=0.25, v=1.0, zoom=[(0, (1.00, .45, .5)), (1.6, (1.04, .45, .5))], tag="Exterior 1 (IMG_1384): “house tour rumah di belakang abang ni”"),
    dict(t0=8.30, t1=12.95, src="X2", R0=0.8, v=1.0, zoom=[(0, (1.0, .5, .55)), (4.65, (1.05, .5, .55))], tag="Exterior 2 (IMG_1402): keluasan + kaunter 2,289 KPS (menutup 2 potongan audio)"),
    dict(t0=15.05, t1=16.48, src="BT", R0=0.30, v=1.0, zoom=[(0, (1.0, .5, .5)), (1.43, (1.03, .5, .5))], tag="Bilik tidur (IMG_1324): “ada 5 bilik tidur”"),
    dict(t0=16.48, t1=18.15, src="BA", R0=1.20, v=1.0, zoom=[(0, (1.0, .5, .5)), (1.67, (1.03, .5, .5))], tag="Bilik air (IMG_1327): “3 bilik air”"),
]
PUSH = [(0, (1.0, .5, .42)), (6.7, (1.06, .5, .40))]   # subtle digital push-in on the opening storytelling

def presenter_section():
    segs = []
    for k, (a, b) in enumerate(KEEP):
        segs.append(dict(src="M", R0=a, pieces=[(b - a, 1.0, 1.0)], tag=f"Presenter keep {k + 1}", kind="presenter", blur=False))
    track, _ = build_track(segs); out = []
    cuts = sorted(BROLL, key=lambda x: x["t0"])
    def pres_piece(s, a, t_from, t_to):     # presenter sub-piece covering output t_from..t_to
        return dict(s, R0=s["R0"] + (t_from - a), pieces=[(t_to - t_from, 1.0, 1.0)], t_out=t_from)
    pieces = []
    for (a, b, s) in track: pieces.append((a, b, s))
    t = 0.0; i = 0
    edges = sorted(set([0.0, T_PRES] + [a for a, b, s in track] + [x["t0"] for x in cuts] + [x["t1"] for x in cuts]))
    for t0, t1 in zip(edges, edges[1:]):
        br = [x for x in cuts if x["t0"] <= t0 + 1e-6 and x["t1"] >= t1 - 1e-6]
        if br:
            x = br[0]
            out.append(dict(src=x["src"], R0=x["R0"] + (t0 - x["t0"]) * x["v"], pieces=[((t1 - t0) * x["v"], x["v"], x["v"])], zoom=[(k - (t0 - x["t0"]), z) for k, z in x["zoom"]],
                            tag=x["tag"], kind="broll", blur=False))
        else:
            a, b, s = [p for p in track if p[0] <= t0 + 1e-6 and p[1] >= t1 - 1e-6][0]
            seg = pres_piece(s, a, t0, t1)
            seg["zoom"] = [(k - t0, z) for k, z in PUSH] if t0 < 6.7 else []   # after the first B-roll the presenter returns at full frame (the cut hides the reset)
            out.append(seg)
    return out

# ---------------- house tour (raw file, source seconds) ----------------
# (name or None, R_start, R_end) of each showcase hold at 1.2x; travel between holds is ramped (2.0-3.0x)
ROOMS = [
    ("ANJUNG",        34.0, 38.0),
    ("PINTU UTAMA",   41.4, 45.4),
    ("RUANG TAMU",    47.4, 54.4),
    ("BILIK TIDUR 1", 68.0, 74.0),
    ("BILIK AIR 1",   81.0, 86.6),
    ("BILIK TIDUR 2", 101.0, 106.0),
    ("BILIK AIR 2",   114.0, 119.0),
    ("BILIK TIDUR 3", 128.0, 133.0),
    ("BILIK TIDUR 4", 150.4, 155.4),
    ("BILIK TIDUR 5", 162.0, 166.6),
    ("BILIK AIR 3",   175.4, 180.6),
    (None,            190.0, 194.6),   # open dining / kitchen area (no label until confirmed)
    ("DAPUR",         200.0, 206.0),
    (None,            217.0, 221.0),   # tiled utility area (no label until confirmed)
    (None,            232.4, 236.0),   # second kitchen counter (no label until confirmed)
]
END = (237.0, 245.4)   # ending: Aziz "pengsan" on the living-room floor

def tour():
    segs = []; R = KEEP[-1][1]
    # walk to the house: continues the last presenter shot, eases up from 1.0x
    for k, (name, a, b) in enumerate(ROOMS):
        vin = 1.0 if k == 0 else HOLD
        segs.append(dict(src="M", R0=R, pieces=travel(a - R, vin, HOLD, hi=2.2 if k < 3 else VMAX), tag=f"Laluan → {name or 'ruang'}", kind="travel"))
        segs.append(dict(src="M", R0=a, pieces=[(b - a, HOLD, HOLD)], tag=f"REVEAL {name or 'ruang (tanpa label)'}", kind="hold", room=name, blur=False))
        R = b
    a, b = END
    if a - R > 0.05: segs.append(dict(src="M", R0=R, pieces=travel(a - R, HOLD, 1.0, hi=2.2), tag="Laluan → penutup", kind="travel"))
    segs.append(dict(src="M", R0=a, pieces=[(b - a, 1.0, 1.0)], zoom=[(0, (1.0, .5, .55)), (b - a, (1.06, .5, .58))], tag="Penutup: Aziz “pengsan” di ruang tamu", kind="end", fade_out=1.0, blur=False))
    return segs

def full():
    return presenter_section() + tour()

if __name__ == "__main__":
    track, dur = build_track(full())
    for a, b, s in track:
        print(f"{a:7.2f}-{b:7.2f} ({b - a:5.2f}s) {s['src']:2} R0={s['R0']:7.2f} {s['tag']}  " + " ".join(f"[{L:.2f}R {v0:.1f}->{v1:.1f}]" for L, v0, v1 in s["pieces"]))
    print("TOTAL", round(dur, 2), "presenter", round(T_PRES, 2))
