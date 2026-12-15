"""Aziz Demam — overlay events (output seconds), all derived from the clean-cut map o(src) and the tour track."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from plan import full, o, KEEP, BROLL
from core import build_track

SUB_YB = 1400
HOOK_Y = 300
# corrected subtitles (source seconds of the raw file). Conversational Kelantan-flavoured Malay kept as spoken.
SUBS = [
    (0.00, 2.30, "Hari ni abang kena demam, tuan puan."),          # one short dialect word after "kena" is unclear (see note) - not subtitled
    (2.66, 4.24, "Maklumlah, musim-musim hujan ni kan."),
    (4.28, 6.34, "Tapi tak apalah, hari ni abang gagahkan jua"),
    (6.34, 9.05, "untuk house tour rumah di belakang abang ni."),
    (10.46, 14.12, "Keluasan rumah ni, 2,289 kaki persegi."),
    (14.20, 15.74, "Hok bestnya rumah ni, tuan puan."),
    (15.76, 16.86, "Dengan keluasan macam ni,"),
    (16.88, 19.36, "ada 5 bilik tidur, 3 bilik air."),
    (19.48, 21.36, "Jom tengok abang review rumah ni, jom!"),
]

def subtitles():
    return [dict(type="sub", t0=round(o(a) + (0.04 if a else 0.05), 3), t1=round(o(b), 3), yb=SUB_YB, text=t) for a, b, t in SUBS]

def hook(t1=4.10):
    return [dict(type="hook", t0=0.15, t1=t1, y=HOOK_Y, fo=0.45, maxw=790,
                 lines=[dict(t="DEMAM PUN GAGAH", size=86), dict(t="NAK HOUSE TOUR!", size=96, y=1)])]

def specs():
    x2 = [b for b in BROLL if b["src"] == "X2"][0]; ba = [b for b in BROLL if b["src"] == "BA"][0]
    return [
        # "Keluasan" at src 10.46 -> label; number counts while "dua ribu dua ratus lapan puluh sembilan" is spoken (src 11.64-13.08)
        dict(type="area", t0=round(o(10.50), 3), t1=x2["t1"] - 0.05, y=360, fo=0.4, label="KELUASAN RUMAH", unit="KPS", count=2289,
             cdelay=round(o(11.64) - o(10.50), 3), cdur=round(o(13.08) - o(11.64), 3)),
        # "5" at src 17.20, "3" at src 18.26: bedroom item first, bathroom item joins beside it, both stay until the cut back to Aziz
        dict(type="spec", t0=round(o(17.20) - 0.05, 3), t1=ba["t1"] - 0.04, y=400, fo=0.3,
             items=[dict(icon="bed-double", value="5", label="BILIK TIDUR"), dict(icon="bath", value="3", label="BILIK AIR", d=round(o(18.26) - o(17.20), 3))]),
    ]

LABEL_Y = 640
def room_labels(track):
    ev = []
    for a, b, s in track:
        if s.get("kind") == "hold" and s.get("room"):
            ev.append(dict(type="room", t0=round(a + 0.15, 3), t1=round(b - 0.05, 3), y=LABEL_Y, name=s["room"], fo=0.35))
    return ev

def all_events():
    segs = full(); track, dur = build_track(segs)
    return segs, track, dur, hook() + subtitles() + specs() + room_labels(track)

if __name__ == "__main__":
    segs, track, dur, ev = all_events()
    for e in ev: print(e["type"], e["t0"], e["t1"], e.get("text") or e.get("name") or e.get("label") or "")
    print(dur)
