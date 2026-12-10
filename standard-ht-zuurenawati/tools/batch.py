import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import *
import subprocess, os
which = sys.argv[1:] or ["all"]
def want(n): return "all" in which or n in which
from events import all_events as _ae
_tr = _ae("A")[3]; _dur = _ae("A")[4]
def T(tag, edge=0):
    for a, b, s_ in _tr:
        if s_["tag"].startswith(tag): return (a, b)[edge]
    raise KeyError(tag)
J = []
if want("01"): render_range("A", 0, 4.2, "01_hook_gate_reveal")
if want("02"): render_range("A", 0, 27.73, "02_dialog_presenter_bersih")
if want("03"): render_range("A", 7.0, 16.3, "03_animasi_spek_rumah")
if want("04"): render_range("A", 24.6, 33.0, "04_transisi_presenter_ke_tour", mixes=("A","B","C"))
if want("05"): render_range("A", T("Laluan → BILIK KUCING")-0.3, T("REVEAL 2",1)+0.2, "05_reveal_bilik_kucing")
if want("06"): render_range("A", T("Laluan → BILIK TIDUR UTAMA")+1.0, T("REVEAL 19",1)+0.4, "06_overlay_ukuran_bilik")
if want("07"): render_range("A", T("Laluan → RUANG TAMU"), T("REVEAL 8",1), "07_reveal_ruang_tamu")
if want("08"): render_range("A", T("Laluan → RUANG MAKAN"), T("REVEAL 17",1), "08_reveal_dapur")
if want("09"): render_range("A", T("Laluan → BILIK AIR 1"), T("REVEAL 20",1)+0.5, "09_reveal_bilik_air_utama")
if want("10"): render_range("A", T("REVEAL 20",1)-0.6, T("REVEAL 21",1), "10_ramp_akhir_dibetulkan")
if want("11"): render_range("A", T("Penutup A")-0.3, _dur, "11_animasi_harga_asas")
if want("13"):
    render_range("A", T("REVEAL 21"), _dur, "13A_penutup_mini_office")
    render_range("B", T("REVEAL 21"), 999, "13B_penutup_bookend_luar")
if want("12"):
    parts=[]
    for i,(a,b) in enumerate([(3.6,7.0),(T("REVEAL 7"),T("REVEAL 7",1)),(T("REVEAL 15"),T("REVEAL 15",1)),(T("REVEAL 20"),T("REVEAL 20",1))]):
        parts += render_range("A", a, b, f"_w{i}", split=True)
    lst=f"{S}/wlist.txt"; open(lst,"w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{OUT}/12_warna_sebelum_selepas.mp4"],check=True)
    for p in parts: os.remove(p)
if want("safe"):
    outs=[]
    for i,t in enumerate([1.6, 11.8, T("REVEAL 7")+1.2, _dur-1.6]):
        p = render_range("A", t, t+0.2, f"_s{i}", safe=True)[0]
        png=f"{S}/safe_{i}.png"; subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-frames:v","1",png],check=True); os.remove(p); outs.append(png)
    subprocess.run(["ffmpeg","-v","error","-y"]+sum([["-i",o] for o in outs],[])+["-filter_complex","hstack=4,scale=2160:-1",f"{OUT}/00_safe_zone.jpg"],check=True)
print("BATCH DONE", which)
