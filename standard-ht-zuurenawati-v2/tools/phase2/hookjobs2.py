import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import events
from preview import render_range
events.HOOK_LAYOUT = "A"
def j1():
    render_range(0, 6.0, "P05_hook_tanpa_teaser", mix="dial")
    render_range(0, 7.4, "P05_hook_dengan_teaser_kucing", teaser=True, mix="dial")
    render_range(0, 16.0, "P15_zon_selamat", mix="dial", safe=True)
    render_range(2.5, 2.54, "_cover", mix=None, ev_filter=lambda e: e["type"] == "hook3")
def j2():
    for st in ("s1", "s2"):
        render_range(0, 22.1, f"P06_subtitle_gaya_{st.upper()}", style=st, mix="dial")
def j3():
    render_range(0, 22.1, "P06_subtitle_gaya_S3", style="s3", mix="dial")
{"j1": j1, "j2": j2, "j3": j3}[sys.argv[1]]()
