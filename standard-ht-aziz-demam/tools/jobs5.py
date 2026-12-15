import sys, os; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, S
from events import all_events
v = os.environ["AZ_WRONG"]
segs, track, dur, ev = all_events()
a = [t0 for t0, t1, s in track if s.get("room") == "BILIK AIR 3"][0]
ba3_end = [t1 for t0, t1, s in track if s.get("room") == "BILIK AIR 3"][0]
rk = [t0 for t0, t1, s in track if s.get("room") == "RUANG KELUARGA"][0]
print(v, "BA3 end", ba3_end, "RK start", rk, "gap", rk - ba3_end)
render_range(ba3_end - 1.5, rk + 2.0, f"_wrong_{v}", out_dir=S, audio=False, crf="18")
