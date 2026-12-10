import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import *
import subprocess, os
which = sys.argv[1:]
def want(n): return "all" in which or n in which
if want("stills"):
    outs=[]
    for i,t in enumerate([1.6, 5.8, 12.4, 14.9, 18.6, 24.2]):
        p = render_range("A", t, t+0.2, f"_q{i}")[0]
        png=f"{S}/q_{i}.png"; subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1","-vf","scale=360:-1",png],check=True); os.remove(p); outs.append(png)
    subprocess.run(["ffmpeg","-v","error","-y"]+sum([["-i",o] for o in outs],[])+["-filter_complex","hstack=6",f"{S}/chk_r2.jpg"],check=True)
if want("r1"): render_range("A", 0, 5.6, "R1_hook_5saat")
if want("r2"): render_range("A", 0, 27.73, "R2_presenter_subtitle_bawah")
if want("r3"): render_range("A", 4.7, 13.6, "R3_spesifikasi_atas")
if want("r4"): render_range("A", 13.3, 20.3, "R4_ikon_side_by_side")
if want("r6"): render_range("A", 24.6, 33.0, "R6_transisi_ke_tour")
if want("r5"):
    outs=[]
    for i,t in enumerate([1.6, 7.3, 12.4, 14.9, 18.6, 24.2]):
        p = render_range("A", t, t+0.2, f"_s{i}", safe=True)[0]
        png=f"{S}/safe2_{i}.png"; subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1",png],check=True); os.remove(p); outs.append(png)
    subprocess.run(["ffmpeg","-v","error","-y"]+sum([["-i",o] for o in outs],[])+["-filter_complex","hstack=6,scale=2880:-1",f"{OUT}/R5_safe_zone_semakan.jpg"],check=True)
print("BATCH DONE", which)
