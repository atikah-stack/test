import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from build import render_overlay
from events import all_events
segs, dial, tp, track, dur, ev = all_events("B")
render_overlay(ev, 0.04, "_lintall")
