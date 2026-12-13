"""V1 REVISED FINAL (Dec 2026): same export settings as the original V1 final (CRF 16 preset slow, H.264 High BT.709, AAC 192k 48 kHz),
new output folder so the original final/ files are never overwritten. Version 2 = presenter only (no music, no SFX), as asked."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import *
from events import all_events
import subprocess, os
import audio as AU
FIN = "/home/user/test/standard-ht-zuurenawati/final_v1_revised"; os.makedirs(FIN, exist_ok=True)
segs, dial, tp, track, dur, ev = all_events("B")
N = int(round(dur * FPS)); K = 4; cuts = [round(i * N / K) for i in range(K + 1)]
NAMES = {"A": "MahligaiIdaman_HouseTour_PnZureenawati_V1_REVISED_FINAL_1080x1920",
         "D": "MahligaiIdaman_HouseTour_PnZureenawati_V1_REVISED_FINAL_TANPA_MUZIK_SFX_1080x1920"}
if sys.argv[1] == "chunk":
    i = int(sys.argv[2]); a, b = cuts[i] / FPS, cuts[i + 1] / FPS
    v = render_range("B", a, b, f"REV_c{i}", crf="16", preset="slow", video_only=True)
    print("CHUNK DONE", i, v, cuts[i + 1] - cuts[i])
if sys.argv[1] == "mix":
    print("A", full_mix("B", "A", track, dur, ev, dial, f"{S}/rev_mix_A.wav"))
    print("D", AU.master(f"{S}/rev_mix_D.wav", AU.dialogue(dial, dur), None, None, dur))   # presenter only
    print("MIX DONE")
if sys.argv[1] == "join":
    lst = f"{S}/rev_concat.txt"
    open(lst, "w").write("".join(f"file '{S}/tmp_REV_c{i}.mp4'\n" for i in range(K)))
    vid = f"{S}/rev_video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    for opt, nm in NAMES.items():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", f"{S}/rev_mix_{opt}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", f"apad,afade=t=out:st={dur - 0.3:.3f}:d=0.3", "-t", f"{N / FPS:.4f}",
                        "-metadata", "title=Standard House Tour V1 Revised — Kediaman Pn. Zureenawati (Mahligai Idaman)", "-movflags", "+faststart", f"{FIN}/{nm}.mp4"], check=True)
        print("FINAL", nm)
    print("frames expected", N)
