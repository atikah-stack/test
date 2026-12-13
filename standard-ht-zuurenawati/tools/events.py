import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from plan import full, out_of_src, KEEP, HOLD_V, SHIFT
from build import build_track
from rooms import ROOMS
import numpy as np

ROOM = {r[0]: r for r in ROOMS}
LABEL_Y = {1: 1330, 7: 1386, 14: 1386}   # lower band where the upper band holds a key feature (porch roof, chandeliers); others upper-middle band
DEFAULT_LABEL_Y = 600
NO_LABEL = set()   # (Dec 2026) client asked to ADD the labels of Stor, Pantry, Mini Office, Wardrobe -> no exclusions
# rooms that are only passed through during a travel ramp (no reveal hold): label while the camera is inside them (source R range)
PASS_ROOMS = [dict(name="WARDROBE", dim="12’ × 8’", R0=271.2, R1=277.9, before="BILIK AIR 1")]

def subtitles(font="A"):
    """Sentence case, selective keyword highlight, whole-line fade. font: A Plus Jakarta Sans SemiBold, B Manrope Bold, C DM Sans SemiBold"""
    o = out_of_src
    S = [(0.05, o(3.76), "Setiap bilik tidur mempunyai bilik air sendiri.", ["bilik air sendiri"]),
         (o(3.86), o(7.30), "Layout dia tu pon sangat-sangat privacy tau.", ["privacy"]),
         (o(7.56), o(10.24), "Rumah ni, banglo ni, hampir 3,000 kaki,", ["hampir 3,000 kaki"]),
         (o(10.24), o(13.70), "iaitu 2,928 kaki persegi.", ["2,928 kaki persegi"]),
         (o(14.0), o(16.42), "Ada 4 bilik tidur, 4 bilik air.", ["4 bilik tidur", "4 bilik air"]),
         (o(16.52), o(20.62), "Ada satu mini ofis dan satu bilik solat.", ["mini ofis", "bilik solat"]),
         (o(22.88), o(25.14), "Difahamkan juga satu daripada bilik tidur tu", []),
         (o(25.14), o(29.05), "dijadikan bilik kucing yang saiznya mega dan luas.", ["bilik kucing"]),
         (o(29.08), o(30.62), "Jomlah, kita house tour, jom!", [])]
    return [dict(type="sub", t0=round(a, 3), t1=round(b, 3), yb=SUB_YB, text=t, hl=h, f=font) for a, b, t, h in S]

SPEC_Y = 330      # top band (sky), replaces the hook area after 5 s
SUB_YB = 1395     # subtitle block bottom edge (band 1250-1400)

def cards():
    """Client title, then house specifications one idea at a time, synced to speech; previous item leaves before the next appears."""
    o = out_of_src; Y = SPEC_Y
    one = lambda t0, t1, **it: dict(type="spec", t0=round(t0, 3), t1=round(t1, 3), y=Y, fo=0.3, items=[it], sfx="pop")
    return [
        dict(type="client", t0=5.15 + SHIFT, t1=7.95 + SHIFT, y=Y + 10, name="KEDIAMAN PN. ZUREENAWATI", loc="Kok Lanas, Kelantan", sfx="soft"),
        one(8.20 + SHIFT, 9.72 + SHIFT, icon="house", title="Banglo Setingkat"),
        dict(one(9.85 + SHIFT, 13.35 + SHIFT, icon="ruler", value="0", unit="KPS"), count=2928, cdelay=round(o(10.70) - 9.85 - SHIFT, 3), cdur=1.3),
        dict(type="spec", t0=round(o(14.0), 3), t1=round(o(16.42), 3), y=Y, fo=0.3, sfx="pop",
             items=[dict(icon="bed-double", value="4", label="Bilik Tidur"), dict(icon="bath", value="4", label="Bilik Air")]),
        dict(type="spec", t0=round(o(16.52) + 0.1, 3), t1=round(o(20.62), 3), y=Y, fo=0.3, sfx="pop",
             items=[dict(icon="monitor", value="1", label="Mini Office"), dict(icon="prayer-mat", value="1", label="Bilik Solat")]),
        dict(type="usp", t0=round(o(25.14), 3), t1=round(o(29.05), 3), y=Y - 30, fo=0.35, icon="cat", text="BILIK KHAS KUCING", yfrom=11, sfx="pop"),
    ]

def hook():
    return [dict(type="hook", t0=0.12, t1=5.0, y=SPEC_Y + 20, fo=0.45,
                 lines=[dict(t="SETIAP BILIK TIDUR ADA", **HOOK_L1), dict(t="BILIK AIR?? MEWAHHH!!", y=1, **HOOK_L2)])]
# typography refinement 2: both lines taller, line 1 widened; line 2 was already at the 840 px limit so it gains height with slightly tighter tracking
HOOK_L1 = dict(size=56, sx=1.06)               # +7.7 % size, 106 % width
HOOK_L2 = dict(size=66, sx=1.0, ls=-0.03)      # +6.5 % size, tracking -0.03 em keeps the line inside x 120-960 incl. shadow
HOOK_SIZE = (52, 62)   # V1 correction: new copy; old hook was "4 BILIK TIDUR, TAPI SATU / KHAS UNTUK KUCING!" (52 / 70)

def tour_events(track, only_confirmed=True):
    ev = []
    for a, b, s in track:
        if s.get("kind") == "hold":
            no, name, dim, e0, e1, conf = ROOM[s["room"]]
            if only_confirmed and conf != "H": continue
            if name in NO_LABEL: continue
            ev.append(dict(type="room", t0=round(a + 0.18, 3), t1=round(b - 0.02, 3), y=LABEL_Y.get(no, DEFAULT_LABEL_Y), name=name, dim=dim, sfx="pop", room=no))
    from build import seg_pos
    for pr in PASS_ROOMS:
        a, b, s = [x for x in track if x[2].get("tag") == "Laluan → " + pr["before"]][0]
        ts = [a + k / 120 for k in range(int((b - a) * 120))]
        t0 = next(t for t in ts if seg_pos(s, t - a)[0] >= pr["R0"]); t1 = next(t for t in ts if seg_pos(s, t - a)[0] >= pr["R1"])
        ev.append(dict(type="room", t0=round(t0, 3), t1=round(t1, 3), y=DEFAULT_LABEL_Y, name=pr["name"], dim=pr["dim"], sfx="pop", room=pr["name"]))
    return ev

def ending_events(track, variant):
    a, b, s = [x for x in track if x[2].get("kind") == "end"][0]
    return [dict(type="info", t0=a + 0.6, t1=b - 0.15, y=380,
                 rows=[dict(icon="house", t="Banglo Setingkat · <b>2,928 KPS</b>"),
                       dict(icon="bed-double", t="4 Bilik Tidur · 4 Bilik Air", cls="b"),
                       dict(icon="map-pin", t="Kok Lanas, Kelantan", cls="b")]),
            dict(type="price", t0=a + 1.8, t1=b - 0.15, y=1040, label="Harga asas bermula", value="RM483,120", sfx="pop")]

def all_events(variant="B", only_confirmed=True, font="A"):
    segs, dial, tp = full(variant)
    track, dur = build_track(segs)
    ev = hook() + subtitles(font) + cards() + tour_events(track, only_confirmed) + ending_events(track, variant)
    return segs, dial, tp, track, dur, ev

def sfx_events(track, ev, t_drop):
    sx = [(t_drop, "riser", -17), (t_drop, "impact", -19)]
    for a, b, s in track:
        if s.get("kind") in ("travel",) and len(s["pieces"]) >= 3:   # (the Wardrobe pass has 5 pieces: same single whoosh on its first ramp)
            L0, v0, v1 = s["pieces"][0]; T0 = 2 * L0 / (v0 + v1)
            if v1 >= 3.0: sx.append((a + T0 * 0.9, "whoosh", -21))
        if s.get("cut_in"): sx.append((a, "whoosh_s", -18))
        if s.get("xfade"): sx.append((a - 0.15, "whoosh_s", -24))
    for e in ev:
        if e.get("sfx") == "pop": sx.append((e["t0"] + 0.02, "pop", -27))
        if e.get("sfx") == "soft": sx.append((e["t0"] + 0.02, "pop", -31))
    return sx

if __name__ == "__main__":
    segs, dial, tp, track, dur, ev = all_events()
    for e in ev: print(e["type"], e["t0"], e["t1"], e.get("text") or e.get("name") or e.get("title") or e.get("label") or "")
    print(dur)
