import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
import events
from preview import render_range, S
import subprocess
OUT = "/home/user/test/standard-ht-zuurenawati/preview/pembetulan_v1"
def k1():
    NEW = (dict(events.HOOK_L1), dict(events.HOOK_L2))
    events.HOOK_L1, events.HOOK_L2 = dict(size=52), dict(size=62)
    render_range("B", 0, 6.0, "_hk_old", out_dir=S, names={"A": "_hk_old"})
    events.HOOK_L1, events.HOOK_L2 = NEW
    render_range("B", 0, 6.0, "PV4_hook_typography_baharu", out_dir=OUT, names={"A": "PV4_hook_typography_baharu"})
    render_range("B", 2.5, 2.5 + 1 / 30, "_cov_fix2", ev_filter=lambda e: e["type"] == "hook", crf="1", preset="veryfast", video_only=True)
def k2():
    parts = [(39.6, 43.2, "STOR"), (107.6, 111.0, "PANTRY"), (115.0, 120.6, "WARDROBE"), (132.8, 136.6, "MINI_OFFICE")]
    for a, b, n in parts:
        render_range("B", a, b, f"_pv5_{n}", out_dir=S, names={"A": f"_pv5_{n}"})
    open(f"{S}/pv5.txt", "w").write("".join(f"file '{S}/_pv5_{n}.mp4'\n" for a, b, n in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/pv5.txt", "-c", "copy", "-movflags", "+faststart",
                    f"{OUT}/PV5_empat_label_tambahan.mp4"], check=True)
    print("PV5 done")
{"k1": k1, "k2": k2}[sys.argv[1]]()
