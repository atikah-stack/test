"""Aziz Demam — overlay events (output seconds), all derived from the clean-cut map o(src) and the tour track."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from plan import full, o, KEEP, BROLL
from core import build_track

SUB_YB = 1400
HOOK_Y = 300
HOOK_CY = 381      # Preview 1 hook block was y 300-462: the revised (shorter) block keeps the same visual centre above Aziz's head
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
    # Preview 4: the whole hook block sits inside the white gable box HOOK_BOX (x0, y0, x1, y1), centred in it with a
    # 45 px inner margin. Revision: line 1 ExtraBold 800 white (slightly smaller), line 2 Black 900 yellow, dominant;
    # both auto-fit to the box width (no stretch).
    x0, y0, x1, y1 = HOOK_BOX
    return [dict(type="hook", t0=0.15, t1=t1, y=y0, cy=(y0 + y1) // 2, fo=0.45, box=list(HOOK_BOX), gap=HOOK_GAP,
                 maxw=(x1 - x0) - 2 * HOOK_PAD,
                 lines=[dict(t="DEMAM PON GAGAH", size=round(58 * HOOK_SCALE), w=800),
                        dict(t="NAK HOUSE TOUR!", size=round(69 * HOOK_SCALE), w=900, y=1)])]
HOOK_BOX = (150, 280, 930, 480)   # gable face under the roof (frame px); see PREVIEW-4 note
HOOK_PAD = 12      # +10% scale: line 2 is ~752 px wide in the 780 px box
HOOK_SCALE = 1.10   # approved design (58/69 px) scaled +10% as one group: 64/76 px
HOOK_GAP = -29   # CSS margin of line 2 (tuned so the measured ink gap is ~10 px)

def specs():
    x2 = [b for b in BROLL if b["src"] == "X2"][0]; ba = [b for b in BROLL if b["src"] == "BA"][0]; bt = [b for b in BROLL if b["src"] == "BT"][0]
    return [
        # "Keluasan" at src 10.46 -> label; number counts while "dua ribu dua ratus lapan puluh sembilan" is spoken (src 11.64-13.08)
        dict(type="area", t0=round(o(10.50), 3), t1=x2["t1"] - 0.05, y=360, fo=0.4, label="KELUASAN RUMAH", unit="KPS", count=2289,
             cdelay=round(o(11.64) - o(10.50), 3), cdur=round(o(13.08) - o(11.64), 3)),
        # Preview 2: individual reveals, same centred position/size. "5" at src 17.20 over the bedroom B-roll, cleared at the cut;
        # "3" at src 18.26 over the bathroom B-roll until the cut back to Aziz.
        dict(type="spec", t0=round(o(17.20) - 0.05, 3), t1=round(bt["t1"] - 0.02, 3), y=400, fo=0.2,
             items=[dict(icon="bed-double", value="5", label="BILIK TIDUR")]),
        dict(type="spec", t0=round(max(ba["t0"] + 0.03, o(18.26) - 0.05), 3), t1=round(ba["t1"] - 0.04, 3), y=400, fo=0.3,
             items=[dict(icon="bath", value="3", label="BILIK AIR")]),
    ]

LABEL_Y = 520
# Confirmed room dimensions (client, Preview 3). Overlay shows ONLY name + dimensions in feet (no per-room KPS, no totals).
ROOM_DIMS = {
    "PORCH": "15’ × 11’", "RUANG TAMU": "16’ × 15’", "RUANG MAKAN": "15’ × 11’", "BILIK TIDUR UTAMA": "17’ × 14’",
    "BILIK AIR 1": "9’ × 6’", "BILIK TIDUR 2": "12’ × 12’", "BILIK AIR 2": "8’ × 5’", "BILIK TIDUR 3": "12’ × 12’",
    "BILIK TIDUR 4": "12’ × 11’", "BILIK TIDUR 5": "12’ × 11’", "BILIK AIR 3": "7’ × 5’", "RUANG KELUARGA": "13’ × 12’",
    "RUANG DAPUR": "13’ × 12’", "RUANG DOBI": "8’ × 5’", "RUANG STOR": "9’ × 6’",
}
ROOM_Y = {"BILIK AIR 3": 740,     # below the high window, above Aziz (window would sit behind the default position)
          "RUANG DAPUR": 330}     # above the window over the sinks
def room_labels(track):
    ev = []
    for a, b, s in track:
        if s.get("kind") == "hold" and s.get("room"):
            ev.append(dict(type="room", t0=round(a + 0.15, 3), t1=round(b - 0.10, 3), y=ROOM_Y.get(s["room"], LABEL_Y), name=s["room"], dims=ROOM_DIMS[s["room"]], fo=0.35))
    return ev

END_Y = 470
def ending(track, dur):
    """Comedy callback: let the viewer see Aziz lying on the floor first (~1.4 s), then a playful pop-up; fades out with the picture."""
    a = [x for x in track if x[2].get("kind") == "end"][0][0]
    return [dict(type="end", t0=round(a + 1.4, 3), t1=round(dur - 0.02, 3), y=END_Y, fo=1.0, maxw=840, gap=-16,
                 lines=[dict(t="MISI HOUSE TOUR", size=54, w=500), dict(t="SELESAI! \U0001F605", size=100, w=900, y=1)])]

def all_events():
    segs = full(); track, dur = build_track(segs)
    return segs, track, dur, hook() + subtitles() + specs() + room_labels(track) + ending(track, dur)

if __name__ == "__main__":
    segs, track, dur, ev = all_events()
    for e in ev: print(e["type"], e["t0"], e["t1"], e.get("text") or e.get("name") or e.get("label") or "")
    print(dur)
