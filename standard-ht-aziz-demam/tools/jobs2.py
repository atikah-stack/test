import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, S, OUT
import subprocess
job = sys.argv[1]
if job == "pres": render_range(0, 20.5, "P1_presenter_clean_cut")
if job == "hook":
    render_range(0, 5.0, "P2_hook_DEMAM_PUN_GAGAH")
    render_range(0, 5.0, "P2b_hook_zon_selamat", safe=True)
if job == "spec":
    render_range(8.2, 18.3, "P3_spesifikasi_keluasan_bilik")
    render_range(8.2, 18.3, "P3b_spesifikasi_zon_selamat", safe=True)
if job == "label":
    render_range(34.6, 42.0, "P5_label_ruang_zon_selamat", safe=True, audio=False)
if job == "cover":
    v = render_range(4.3, 4.3 + 1 / 30, "_coverB", ev_filter=lambda e: e["type"] == "hook" and (e.update(t1=6.5) is None), crf="1", preset="veryfast", video_only=True)
    O = OUT + "/cover"; import os; os.makedirs(O, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-frames:v", "1", "-q:v", "1", "-qmin", "1", O + "/COVER_9x16_1080x1920.jpg"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-frames:v", "1", "-vf", "crop=1080:1350:0:150", "-q:v", "1", "-qmin", "1", O + "/COVER_4x5_1080x1350.jpg"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-frames:v", "1", "-vf", "crop=1080:1440:0:120", "-q:v", "1", "-qmin", "1", O + "/COVER_3x4_1080x1440.jpg"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-frames:v", "1", "-vf", "crop=1080:1080:0:200", "-q:v", "1", "-qmin", "1", O + "/COVER_1x1_1080x1080.jpg"], check=True)
    print("covers done")
