"""V2 overlay events (output seconds). Dialogue-synced items are written in SOURCE seconds and mapped through the edit."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
from plan import full, out_of_src, ROOMS, TEASER
from build import build_track

ROOM = {r[0]: r for r in ROOMS}
TOP_Y = 330          # top band: hook -> client -> counter -> specs
SUB_YB = 1395        # subtitle block bottom edge
LABEL_Y = {1: 1300}  # porch: lower band (roof/fan above); all others upper-middle band
DEFAULT_LABEL_Y = 600

# (source start, source end, [(word, source time, highlight)])  -- sentence case, dialect kept as spoken ("hok")
SUBS = [
    (0.05, 2.68, [("Haa,", 0.0, 0), ("hok", .70, 0), ("mana-mana", .94, 0), ("hok", 1.54, 0), ("bela", 1.70, 1), ("kucing,", 2.22, 1)]),
    (2.70, 4.84, [("minat", 2.70, 0), ("kucing", 3.16, 0), ("ataupun", 3.60, 0), ("kucing", 3.92, 1), ("lovers", 4.32, 1), ("tu,", 4.58, 0)]),
    (4.98, 6.30, [("patut", 4.98, 0), ("tengok", 5.50, 0), ("video", 5.82, 0), ("ni.", 6.04, 0)]),
    (6.38, 7.52, [("Sebab", 6.38, 0), ("apa", 6.74, 0), ("saya", 6.88, 0), ("patut", 7.02, 0), ("tengok?", 7.26, 0)]),
    (7.54, 8.70, [("Sebab", 7.54, 0), ("rumah", 7.82, 0), ("belakang", 7.98, 0), ("saya", 8.24, 0), ("ni", 8.44, 0)]),
    # the presenter's spoken figure is kept as said, plain white (not highlighted) so the corrected counter stays dominant
    (8.70, 12.04, [("berkeluasan", 8.70, 0), ("2,829", 9.40, 0), ("kaki", 11.02, 0), ("persegi.", 11.50, 0)]),
    (12.14, 15.56, [("Ada", 12.14, 0), ("4", 12.64, 1), ("bilik,", 13.04, 1), ("termasuk", 13.42, 0), ("1", 13.84, 0), ("bilik", 14.0, 0), ("khas", 14.34, 0),
                    ("untuk", 14.60, 0), ("bilik", 14.76, 1), ("kucing", 15.12, 1), ("lah.", 15.48, 0)]),
    (16.26, 19.68, [("4", 16.28, 1), ("bilik", 16.36, 1), ("air,", 16.64, 1), ("1", 17.0, 1), ("mini", 17.48, 1), ("office", 17.88, 1), ("dan", 18.22, 0), ("juga", 18.34, 0),
                    ("1", 18.58, 1), ("surau.", 18.90, 1)]),
    (19.78, 21.18, [("Nak", 19.78, 0), ("tengok", 19.98, 0), ("bahagian", 20.40, 0), ("dalam", 20.66, 0), ("macam", 20.82, 0), ("mana?", 21.0, 0)]),
    (21.30, 22.10, [("Jom", 21.30, 0), ("ikut", 21.52, 0), ("saya!", 21.70, 0)]),
]

def subtitles(style="s1", teaser=False):
    o = lambda x: out_of_src(x, teaser); ev = []
    for a, b, ws in SUBS:
        t0, t1 = o(a), o(b)
        ev.append(dict(type="sub", t0=round(t0, 3), t1=round(t1, 3), yb=SUB_YB, style=style,
                       words=[[w, round(o(s) - t0, 3), 0, h] for w, s, h in ws]))
    return ev

HOOK_LAYOUT = "A"   # A: sky above the roof (4:5 centre-safe); B: inside the 1:1 centre crop (y >= 420)
HOOK_Y = {"A": 296, "B": 432}
def hook():
    return [dict(type="hook3", t0=0.10, t1=5.0, y=HOOK_Y[HOOK_LAYOUT], fo=0.45, maxw=800,
                 lines=[dict(t="KALAU KORANG", w=600, size=54),
                        dict(t="CAT LOVERS,", w=800, size=82, y=1, sx=1.08, ls=0.02, pulse=0.03),
                        dict(t="WAJIB TENGOK RUMAH NI!", w=700, size=58)])]

def cards(teaser=False):
    o = lambda x: out_of_src(x, teaser); Y = TOP_Y
    c0 = o(8.75)
    return [
        dict(type="client", t0=5.2, t1=round(c0 - 0.25, 3), y=Y + 10, fo=0.4, name="KEDIAMAN PN. ZUREENAWATI", loc="Kok Lanas, Kelantan"),
        # area: counter starts with the spoken figure (9.40) and lands on the true area 2,928 as it ends (~11.0); correction note follows
        dict(type="counter", t0=round(c0, 3), t1=round(o(12.70), 3), y=Y, title="KELUASAN SEBENAR RUMAH", count=2928, unit="KPS",
             cdelay=round(o(9.40) - c0, 3), cdur=1.6, ndelay=round(o(11.05) - c0, 3), note="Pembetulan keluasan: <b>2,928 KPS</b>"),
        dict(type="spec", t0=round(o(12.76), 3), t1=round(o(15.56) + 0.12, 3), y=Y, fo=0.3,
             items=[dict(icon="bed-double", value="4", label="Bilik Tidur"), dict(icon="cat", value="1", label="Bilik Khas Kucing", d=round(o(13.84) - o(12.76), 3))]),
        dict(type="spec", t0=round(o(16.26), 3), t1=round(o(18.45), 3), y=Y, fo=0.3,
             items=[dict(icon="bath", value="4", label="Bilik Air"), dict(icon="monitor", value="1", label="Mini Office", d=round(o(17.0) - o(16.26), 3))]),
        dict(type="spec", t0=round(o(18.55), 3), t1=round(o(20.40), 3), y=Y, fo=0.3, items=[dict(icon="prayer-mat", value="1", label="Bilik Solat")]),
    ]

def tour_events(track):
    ev = []
    for a, b, s in track:
        if s.get("kind") == "hold" and s.get("room"):
            no, name, dim, e0, e1 = ROOM[s["room"]]
            if no == 18:      # USP slow reveal: badge first, then the room label
                ev.append(dict(type="usp", t0=round(a + 0.3, 3), t1=round(b - 0.1, 3), y=300, fo=0.4, icon="cat", text="BILIK KHAS KUCING", yfrom=11))
                ev.append(dict(type="room", t0=round(a + 1.5, 3), t1=round(b - 0.05, 3), y=640, name=name, dim=dim, room=no))
            elif s.get("ending") == "A":
                ev.append(dict(type="room", t0=round(a + 0.25, 3), t1=round(a + 2.7, 3), y=DEFAULT_LABEL_Y, name=name, dim=dim, room=no))
                ev += closing(a + 3.0, b + 0.2)     # info + price fade out as the outro dissolves in
            else:
                ev.append(dict(type="room", t0=round(a + 0.25, 3), t1=round(b - 0.05, 3), y=LABEL_Y.get(no, DEFAULT_LABEL_Y), name=name, dim=dim, room=no))
        if s.get("ending") == "B": ev += closing(a + 0.9, b)
    return ev

def closing(t, b):
    return [dict(type="info", t0=round(t, 3), t1=round(b - 0.1, 3), y=330,
                 rows=[dict(icon="house", t="Banglo Setingkat · <b>2,928 KPS</b>"), dict(icon="map-pin", t="Kok Lanas, Kelantan", cls="b")]),
            dict(type="price", t0=round(t + 0.45, 3), t1=round(b - 0.1, 3), y=500, label="Harga asas bermula", value="RM483,120")]
    # wordmark removed: the supplied Mahligai Idaman outro video closes the film

def all_events(ending="A", teaser=False, style="s1"):
    segs, dial, tp = full(ending, teaser)
    track, dur = build_track(segs)
    ev = hook() + subtitles(style, teaser) + cards(teaser) + tour_events(track)
    return segs, dial, tp, track, dur, ev

if __name__ == "__main__":
    segs, dial, tp, track, dur, ev = all_events()
    for e in ev: print(e["type"], e["t0"], e["t1"], e.get("name") or e.get("label") or e.get("title") or " ".join(w[0] for w in e.get("words", [])))
    print(dur)
