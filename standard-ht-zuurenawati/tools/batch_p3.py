import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import *
from events import all_events
import subprocess, os
which = sys.argv[1:]
def want(n): return "all" in which or n in which
segs, dial, tp, track, dur, ev = all_events("B")
HOLD = {s["room"]: (a, b) for a, b, s in track if s.get("kind") == "hold"}
END = [(a, b) for a, b, s in track if s.get("kind") == "end"][0]
P3 = "/home/user/test/standard-ht-zuurenawati/preview/phase3"; os.makedirs(P3, exist_ok=True)
def stills(ts, out, safe=False, font="A", w=360, per_row=99):
    outs = []
    for i, t in enumerate(ts):
        p = render_range("B", t, t + 0.1, f"_p3s{i}", safe=safe, font=font, out_dir=S)[0]
        png = f"{S}/p3s_{i}.png"; subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1","-vf",f"scale={w}:-1",png],check=True); os.remove(p); outs.append(png)
    while len(outs) % min(per_row, len(outs)): outs.append(outs[-1])
    n = min(per_row, len(outs)); rows = len(outs) // n
    fc = "".join(f"[{r*n+i}:v]" for r in range(rows) for i in range(n))
    fc = ";".join(f"{''.join(f'[{r*n+i}:v]' for i in range(n))}hstack={n}[r{r}]" for r in range(rows)) + (";" + "".join(f"[r{r}]" for r in range(rows)) + f"vstack={rows}" if rows > 1 else "")
    if rows == 1: fc = fc.replace("[r0]", "")
    subprocess.run(["ffmpeg","-v","error","-y"]+sum([["-i",o] for o in outs],[])+["-filter_complex",fc,out],check=True)
if want("chk"):   # quick look: hook, client, counter, dual, solat, usp
    stills([2.0, 6.6, 12.4, 15.2, 18.8, 24.6], f"{S}/p3_chk1.jpg")
if want("chk2"):  # room labels + ending
    stills([HOLD[r][0] + 1.6 for r in (1, 6, 8, 9, 14, 16)] + [END[0] + 0.35, END[1] - 1.2], f"{S}/p3_chk2.jpg")
if want("labels"):
    stills([HOLD[r][0] + 1.6 for r in sorted(HOLD) if r in {x["room"] for x in ev if x["type"] == "room"}], f"{P3}/P7b_label_ruang_15_bingkai.jpg", w=360, per_row=8)
if want("p1a"): render_range("B", 0, 27.73, "P1A_subtitle_PlusJakartaSans_UTAMA", font="A", out_dir=P3)
if want("p1b"): render_range("B", 0, 27.73, "P1B_subtitle_Manrope", font="B", out_dir=P3)
if want("p1c"): render_range("B", 0, 27.73, "P1C_subtitle_DMSans", font="C", out_dir=P3)
if want("p2"): render_range("B", 4.3, 8.4, "P2_kad_identiti_klien", out_dir=P3)
if want("p3"): render_range("B", 15.9, 20.45, "P3_ikon_sejadah_bilik_solat", out_dir=P3)
if want("p4"): render_range("B", 13.3, 20.45, "P4_dua_spesifikasi_side_by_side", out_dir=P3)
if want("p5"): render_range("B", 46.2, 67.0, "P5_label_ruang_speed_ramp", out_dir=P3)
if want("p6"): render_range("B", HOLD[21][0] - 1.6, dur, "P6_penutup_13B_bookend_exterior", out_dir=P3)
if want("cover"):
    p = render_range("B", 2.6, 2.7, "_cover", out_dir=S, ev_filter=lambda e: e["type"] == "hook")[0]
    subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1","-q:v","2",f"{P3}/P1_cover_hook_9x16.jpg"],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1","-vf","crop=1080:1440:0:240","-q:v","2",f"{P3}/P1_cover_hook_3x4.jpg"],check=True); os.remove(p)
if want("safe"):
    stills([2.6, 6.6, 12.4, 18.8, 24.9, HOLD[7][0] + 1.6, HOLD[8][0] + 1.6, END[1] - 1.2], f"{P3}/P0_safe_zone_semakan.jpg", safe=True, w=540, per_row=4)
print("BATCH DONE", which)
