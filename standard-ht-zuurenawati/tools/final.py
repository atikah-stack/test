"""Final render: 4 parallel chunks (frame-exact boundaries) -> stream-copy concat -> mux with music (A) and without music (N)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import *
from events import all_events
import subprocess, os
FIN = "/home/user/test/standard-ht-zuurenawati/final"; os.makedirs(FIN, exist_ok=True)
segs, dial, tp, track, dur, ev = all_events("B")
N = int(round(dur * FPS)); K = 4; cuts = [round(i * N / K) for i in range(K + 1)]
if sys.argv[1] == "chunk":
    i = int(sys.argv[2]); a, b = cuts[i] / FPS, cuts[i + 1] / FPS
    v = render_range("B", a, b, f"FINAL_c{i}", crf="16", preset="slow", video_only=True)
    print("CHUNK DONE", i, v, cuts[i + 1] - cuts[i])
if sys.argv[1] == "mix":
    for opt in ("A", "N"):
        full_mix("B", opt, track, dur, ev, dial, f"{S}/final_mix_{opt}.wav"); print("MIX DONE", opt)
if sys.argv[1] == "join":
    lst = f"{S}/final_concat.txt"
    open(lst, "w").write("".join(f"file '{S}/tmp_FINAL_c{i}.mp4'\n" for i in range(K)))
    vid = f"{S}/final_video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    for opt, nm in (("A", "MahligaiIdaman_HouseTour_PnZureenawati_FINAL_1080x1920"), ("N", "MahligaiIdaman_HouseTour_PnZureenawati_FINAL_TANPA_MUZIK_1080x1920")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", f"{S}/final_mix_{opt}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", f"afade=t=out:st={dur - 0.3:.3f}:d=0.3", "-t", f"{N / FPS:.4f}",
                        "-metadata", "title=Standard House Tour — Kediaman Pn. Zureenawati (Mahligai Idaman)", "-movflags", "+faststart", f"{FIN}/{nm}.mp4"], check=True)
        print("FINAL", nm)
    print("frames expected", N)
