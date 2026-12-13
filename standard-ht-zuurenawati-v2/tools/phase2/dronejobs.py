import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import events
from preview import render_range
events.HOOK_LAYOUT = "A"
def d1():
    render_range(0, 24.0, "P16_opening_drone", mix=["dial", "M2"], broll=True,
                 names={"dial": "P16_opening_drone_dialog_sahaja", "M2": "P16_opening_drone_dengan_muzik_sementara_M2"})
def d2():
    render_range(7.4, 16.2, "P16_opening_drone_zon_selamat", mix="dial", broll=True, safe=True)
{"d1": d1, "d2": d2}[sys.argv[1]]()
