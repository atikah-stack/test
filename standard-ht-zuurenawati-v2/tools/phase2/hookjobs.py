import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import events
from preview import render_range
def j1():
    events.HOOK_LAYOUT = "A"
    render_range(0, 6.0, "P05_hook_tanpa_teaser", mix="dial")
    render_range(0, 7.4, "P05_hook_dengan_teaser_kucing", teaser=True, mix="dial")
    events.HOOK_LAYOUT = "B"
    render_range(0, 6.0, "P05_hook_susunan_B_tengah_1x1", mix="dial")
    events.HOOK_LAYOUT = "A"
    render_range(0, 16.0, "P15_zon_selamat", mix="dial", safe=True)
def j2():
    events.HOOK_LAYOUT = "A"
    for st in ("s1", "s2", "s3"):
        render_range(0, 22.1, f"P06_subtitle_gaya_{st.upper()}", style=st, mix="dial")
{"j1": j1, "j2": j2}[sys.argv[1]]()
