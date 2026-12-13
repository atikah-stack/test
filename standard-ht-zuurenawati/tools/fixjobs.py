import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import render_range, S
import subprocess
OUT = "/home/user/test/standard-ht-zuurenawati/preview/pembetulan_v1"
def j1():
    render_range("B", 0, 6.0, "PV1_hook_baharu", out_dir=OUT, names={"A": "PV1_hook_baharu"})
    render_range("B", 0, 6.0, "PV1_hook_baharu_zon_selamat", safe=True, out_dir=OUT, names={"A": "PV1_hook_baharu_zon_selamat"})
    render_range("B", 2.5, 2.5 + 1 / 30, "_cov_fix", ev_filter=lambda e: e["type"] == "hook", crf="1", preset="veryfast", video_only=True)
def j2():
    render_range("B", 0, 8.6, "PV2_dialog_bilik_air_sendiri", out_dir=OUT, names={"A": "PV2_dialog_bilik_air_sendiri"})
def j3():
    parts = [(38.2, 43.0, "STOR"), (106.3, 110.8, "PANTRY"), (114.9, 119.6, "WARDROBE"), (127.6, 136.65, "MINI_OFFICE")]
    for a, b, n in parts:
        render_range("B", a, b, f"_pv3_{n}", out_dir=S, names={"A": f"_pv3_{n}"})
    open(f"{S}/pv3.txt", "w").write("".join(f"file '{S}/_pv3_{n}.mp4'\n" for a, b, n in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/pv3.txt", "-c", "copy", "-movflags", "+faststart",
                    f"{OUT}/PV3_empat_ruang_tanpa_label.mp4"], check=True)
    print("PV3 done")
{"j1": j1, "j2": j2, "j3": j3}[sys.argv[1]]()
