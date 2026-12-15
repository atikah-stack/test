import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, S
import subprocess, os
O = "/home/user/test/standard-ht-aziz-demam/preview3_hook_revisi"; os.makedirs(O, exist_ok=True)
def covers(t, name, folder, force=False):
    flt = (lambda e: e["type"] == "hook" and (e.update(t1=t + 1) is None)) if force else (lambda e: e["type"] == "hook")
    v = render_range(t, t + 1 / 30, name, ev_filter=flt, crf="1", preset="veryfast", video_only=True, out_dir=S)
    D = O + "/" + folder; os.makedirs(D, exist_ok=True)
    for vf, fn in [(None, "COVER_9x16_1080x1920.jpg"), ("crop=1080:1350:0:150", "COVER_4x5_1080x1350.jpg"),
                   ("crop=1080:1440:0:120", "COVER_3x4_1080x1440.jpg"), ("crop=1080:1080:0:200", "COVER_1x1_1080x1080.jpg")]:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v] + (["-vf", vf] if vf else []) + ["-frames:v", "1", "-q:v", "1", "-qmin", "1", D + "/" + fn], check=True)
    os.remove(v)
job = sys.argv[1]
if job == "hook":
    render_range(0, 6.0, "P1_hook_DEMAM_PON_GAGAH_v4", out_dir=O)
if job == "safe":
    render_range(0, 5.0, "P1b_hook_zon_selamat_v4", out_dir=O, safe=True)
if job == "cover":
    covers(1.10, "_covP4", "cover"); covers(4.30, "_covP4alt", "cover/alternatif_senyum_4.3s", True)
