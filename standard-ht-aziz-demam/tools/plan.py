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
# Preview 3: (label or None, R_start, R_end[, speed]) — labels verified against the camera journey in the raw file
ROOMS = [
    ("PORCH",             34.0, 38.0),    # under the porch roof, facing the main door (was ANJUNG)
    (None,                41.4, 45.4),    # main door opening — footage kept, PINTU UTAMA label removed
    ("RUANG TAMU",        47.4, 54.2),    # cove-lit ceiling zone
    ("RUANG MAKAN",       55.2, 59.0),    # open area past the cove ceiling, Aziz gestures (new hold, was travel)
    ("BILIK TIDUR UTAMA", 68.0, 74.0),    # was BILIK TIDUR 1
    ("BILIK AIR 1",       81.0, 86.6),
    ("BILIK TIDUR 2",    101.0, 106.0),
    ("BILIK AIR 2",      114.0, 119.0),
    ("BILIK TIDUR 3",    128.0, 133.0),
    ("BILIK TIDUR 4",    150.4, 155.4),
    ("BILIK TIDUR 5",    162.0, 166.6),
    ("BILIK AIR 3",      175.4, 180.6),
    ("RUANG KELUARGA",   190.0, 194.6),   # open family area beside the kitchen
    ("RUANG DAPUR",      198.4, 203.6),   # counter + double sink under the window (starts earlier so the window stays clear of the label)
    ("RUANG DOBI",       215.9, 218.7, 1.0),   # herringbone-tiled room behind the brown door: tap point + floor trap (1.0x for reading time)
    ("RUANG STOR",       220.4, 224.7),   # paint-container room entered from the dobi; includes Aziz wiping his nose
]
# wrong-room detour after BILIK AIR 3 (Aziz leaves the bathroom, goes into the bedroom/side door and comes back out, src 182.44-188.0)
import os
WRONG = os.environ.get("AZ_WRONG", "B")
WRONG_CUT = {"A": (182.44, 189.56),   # cut on motion: into the whip as Aziz turns towards the family area
             "B": (182.44, 188.00),   # direction-matched match cut: Aziz walking towards camera -> Aziz walking towards camera through the doorway
             "P2": None}[WRONG]
END = (238.6, 244.3)   # ending: Aziz "pengsan" on the living-room floor (Preview 2: 5.7 s, from first clear view of him lying down)

# ---- Preview 2: adaptive travel ramps where the camera whips (flagged at output 75.8 / 83.5 / 85.6 / 130.4-132.4 s in Preview 1) ----
# speed follows measured frame-to-frame change of the raw footage: calm walking stays 3.0x, whips ease down to 2.0x,
# with an acceleration limit (same as the standard 0.5 s 1.2->3.0 ramp) so speed changes stay smooth. No frames removed.
import numpy as np
_MOT = np.load("/tmp/claude-0/s/472480194831/scratchpad/engA/motion.npy")       # (src_t, disp, mean abs diff) at 25 fps
ADAPT = {119.0: [], 133.0: [], 224.7: []}   # travel start -> forced slow spans (Preview 3: nose wipe now inside the RUANG STOR hold)
DREF, VLO, ACC, BIN = 8.0, 2.0, (VMAX - HOLD) / RAMP, 0.2
def adaptive(a, b, vin, vout, slow=()):
    n = max(2, int(round((b - a) / BIN))); e = np.linspace(a, b, n + 1); L = (b - a) / n
    t, d = _MOT[:, 0], _MOT[:, 2]
    v = np.empty(n + 1)
    for i, x in enumerate(e):
        m = (t >= x - 0.3) & (t <= x + 0.3); diff = d[m].max() if m.any() else 0
        v[i] = np.clip(VMAX * DREF / max(diff, 1e-3), VLO, VMAX)
    for s0, s1, vs in slow: v[(e >= s0 - 1e-6) & (e <= s1 + 1e-6)] = vs
    v[0], v[-1] = vin, vout
    for _ in range(3):                                     # acceleration limit, forward + backward (only ever lowers speed)
        for i in range(1, n + 1): v[i] = min(v[i], v[i - 1] + ACC * 2 * L / (v[i] + v[i - 1]))
        for i in range(n - 1, -1, -1): v[i] = min(v[i], v[i + 1] + ACC * 2 * L / (v[i] + v[i + 1]))
    return [(L, float(v[i]), float(v[i + 1])) for i in range(n)]

def tour():
    segs = []; R = KEEP[-1][1]
    for k, room in enumerate(ROOMS):
        name, a, b = room[:3]; vh = room[3] if len(room) > 3 else HOLD
        vin = 1.0 if k == 0 else segs[-1]["pieces"][-1][2]
        if WRONG_CUT and R == 180.6:               # Preview 3: remove the detour with a cut, keep ramps on both sides
            c0, c1 = WRONG_CUT
            segs.append(dict(src="M", R0=R, pieces=travel(c0 - R, vin, 2.0, hi=2.0), tag=f"Keluar BILIK AIR 3 (OUT {c0})", kind="travel"))
            segs.append(dict(src="M", R0=c1, pieces=travel(a - c1, 2.0, vh, hi=2.0), tag=f"Potong {WRONG} (IN {c1}) → {name}", kind="travel"))
        else:
            pc = adaptive(R, a, vin, vh, ADAPT[R]) if R in ADAPT else travel(a - R, vin, vh, hi=2.2 if k < 4 else VMAX)
            if a - R > 0.05: segs.append(dict(src="M", R0=R, pieces=pc, tag=f"Laluan → {name or 'ruang'}" + (" [ramp adaptif]" if R in ADAPT else ""), kind="travel"))
        segs.append(dict(src="M", R0=a, pieces=[(b - a, vh, vh)], tag=f"REVEAL {name or 'pintu utama (tanpa label)'}", kind="hold", room=name, blur=False))
        R = b
    a, b = END
    pc = adaptive(R, a, HOLD, 1.0, ADAPT[R]) if R in ADAPT else travel(a - R, HOLD, 1.0, hi=2.2)
    segs.append(dict(src="M", R0=R, pieces=pc, tag="Laluan → penutup (lalu semula dapur, tanpa label)" + (" [ramp adaptif]" if R in ADAPT else ""), kind="travel"))
    segs.append(dict(src="M", R0=a, pieces=[(b - a, 1.0, 1.0)], zoom=[(0, (1.0, .5, .55)), (b - a, (1.03, .5, .56))], tag="Penutup: Aziz “pengsan” di ruang tamu", kind="end", fade_out=1.0, blur=False))
    return segs

def full():
    return presenter_section() + tour()

if __name__ == "__main__":
    track, dur = build_track(full())
    for a, b, s in track:
        print(f"{a:7.2f}-{b:7.2f} ({b - a:5.2f}s) {s['src']:2} R0={s['R0']:7.2f} {s['tag']}  " + " ".join(f"[{L:.2f}R {v0:.1f}->{v1:.1f}]" for L, v0, v1 in s["pieces"]))
    print("TOTAL", round(dur, 2), "presenter", round(T_PRES, 2))
