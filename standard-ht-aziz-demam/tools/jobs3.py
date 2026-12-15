import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engA")
from preview import render_range, dialogue, S, OUT
from events import all_events
import subprocess
job = sys.argv[1]; _, _, dur, _ = all_events(); K = 4
cuts = [round(dur * j / K * 30) / 30 for j in range(K + 1)]
if job.startswith("full") and job[4:].isdigit():
    i = int(job[4:]); render_range(cuts[i], cuts[i + 1], f"_full{i}", out_dir=S, crf="18", audio=False)
if job == "fulljoin":
    open(f"{S}/fullB.txt", "w").write("".join(f"file '{S}/_full{i}.mp4'\n" for i in range(K)))
    mix = dialogue(f"{S}/azizA_dialog_v2_{dur:.2f}.wav", dur)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/fullB.txt", "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                    f"{S}/P2_FULL_master.mp4"], check=True); print("joined", dur)
