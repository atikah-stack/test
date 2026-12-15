import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, S
import subprocess
from events import all_events
job = sys.argv[1]
if job == "pres": render_range(0, 20.5, "P1_presenter_clean_cut")
if job.startswith("tour") and job[4:].isdigit():
    _, _, dur, _ = all_events(); i = int(job[4:]); K = 4; a0 = 19.0
    cuts = [round((a0 + (dur - a0) * j / K) * 30) / 30 for j in range(K + 1)]
    render_range(cuts[i], cuts[i + 1], f"_tour{i}", out_dir=S, crf="19", audio=False)
if job == "tourjoin":
    open(f"{S}/tourA.txt", "w").write("".join(f"file '{S}/_tour{i}.mp4'\n" for i in range(4)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/tourA.txt", "-c", "copy", "-movflags", "+faststart",
                    "/home/user/test/standard-ht-aziz-demam/preview/P4_house_tour_preview.mp4"], check=True); print("joined")
