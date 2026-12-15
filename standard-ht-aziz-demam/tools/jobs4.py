import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, S, OUT
import subprocess, os
job = sys.argv[1]
def covers(t, name, folder, force=False):
    flt = (lambda e: e["type"] == "hook" and (e.update(t1=t + 1) is None)) if force else (lambda e: e["type"] == "hook")
    v = render_range(t, t + 1 / 30, name, ev_filter=flt, crf="1", preset="veryfast", video_only=True)
    O = OUT + "/" + folder; os.makedirs(O, exist_ok=True)
    for vf, fn in [(None, "COVER_9x16_1080x1920.jpg"), ("crop=1080:1350:0:150", "COVER_4x5_1080x1350.jpg"),
                   ("crop=1080:1440:0:120", "COVER_3x4_1080x1440.jpg"), ("crop=1080:1080:0:200", "COVER_1x1_1080x1080.jpg")]:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v] + (["-vf", vf] if vf else []) + ["-frames:v", "1", "-q:v", "1", "-qmin", "1", O + "/" + fn], check=True)
    os.remove(v)
if job == "cover":
    covers(1.10, "_covP2", "cover")                                     # real video frame inside the hook window (hook fully revealed 0.97-3.65 s)
    covers(4.30, "_covP2alt", "cover/alternatif_senyum_4.3s", True)    # designed thumbnail (smile) - hook composited, not a video frame
if job == "safe1":
    render_range(0, 5.0, "P2b_hook_zon_selamat", safe=True)
    render_range(14.8, 18.3, "P3b_spesifikasi_zon_selamat", safe=True)
if job == "safe2":
    render_range(126.4, 134.2, "P5b_ruang_stor_zon_selamat", safe=True, audio=False)
    render_range(140.6, 146.84, "P6b_penutup_zon_selamat", safe=True, audio=False)
