import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range
from events import all_events
_, track, dur, ev = all_events()
R = {e["name"]: e for e in ev if e["type"] == "room"}
for n, tag in [("PORCH", "porch"), ("BILIK AIR 3", "bilik_air_3"), ("RUANG DAPUR", "ruang_dapur")]:
    e = R[n]; render_range(e["t0"] - 0.3, e["t1"] + 0.2, f"P4b_label_{tag}_zon_selamat", safe=True, audio=False)
