import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import os, subprocess
from preview import render_range, full_mix, OUT, S
from events import all_events

def mixes():
    for ending, teaser, opts in (("A", False, ["dial", "M1", "M2", "M3"]), ("A", True, ["dial"]), ("B", False, ["M2"])):
        segs, dial, tp, track, dur, ev = all_events(ending, teaser)
        for o in opts:
            p = f"{S}/mix2_{ending}{'T' if teaser else ''}_{o}.wav"
            if not os.path.exists(p): full_mix(o, ending, teaser, track, dur, dial, p); print("mix", p, flush=True)

def track_of(ending="A", teaser=False):
    return all_events(ending, teaser)[3]

def q1():
    render_range(0, 6.0, "P05_hook_tanpa_teaser", mix="dial")
    render_range(0, 7.4, "P05_hook_dengan_teaser_kucing", teaser=True, mix="dial")
    for st in ("s1", "s2", "s3"):
        render_range(0, 22.1, f"P06_subtitle_gaya_{st.upper()}", style=st, mix="dial")
    render_range(6.3, 15.75, "P07_pembetulan_keluasan", mix="dial")
    render_range(8.5, 13.45, "P08_kaunter_animasi", mix="dial", ev_filter=lambda e: e["type"] == "counter")

def q2():
    render_range(12.9, 20.7, "P09_ikon_spesifikasi_sebelah_menyebelah", mix="dial")
    render_range(29.6, 48.6, "P10_speed_ramp_antara_ruang", mix="M2", hud=True)
    render_range(104.6, 117.9, "P12_sorotan_bilik_kucing", mix="M2")
    render_range(14.0, 44.0, "P13_muzik", mix=["M1", "M2", "M3"],
                 names={"M1": "P13_muzik_M1_Upbeat_Lifestyle_Werq", "M2": "P13_muzik_M2_Chill_House_Chill_Wave", "M3": "P13_muzik_M3_Modern_Architectural_Inspired"})

def q2b():
    render_range(29.6, 48.6, "P10_speed_ramp_antara_ruang", mix="M2", hud=True)
    render_range(104.6, 117.9, "P12_sorotan_bilik_kucing", mix="M2")
    render_range(14.0, 44.0, "P13_muzik", mix=["M1", "M2", "M3"],
                 names={"M1": "P13_muzik_M1_Upbeat_Lifestyle_Werq", "M2": "P13_muzik_M2_Chill_House_Chill_Wave", "M3": "P13_muzik_M3_Modern_Architectural_Inspired"})

def q3():
    tr = track_of("A")
    render_range(119.3, 132.65, "P14_penutup_A_courtyard", ending="A", mix="M2")
    render_range(119.3, 134.8, "P14_penutup_B_bookend_eksterior", ending="B", mix="M2")
    render_range(0, 16.0, "P15_zon_selamat", mix="dial", safe=True)
    # label reel: every room's slow reveal with its label (excerpts, hard cuts between rooms)
    parts = []
    for a, b, s in tr:
        if s.get("kind") == "hold" and s.get("room"):
            no = s["room"]; e = min(b, a + 3.2) if no == 20 else b
            parts += render_range(max(0, a - 0.2), e + 0.15, f"_lbl_{no:02d}", mix=None)
    lst = f"{S}/lbl_list.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", f"{OUT}/P11_label_20_ruang.mp4"], check=True)
    for p in parts: os.remove(p)
    print("label reel done", flush=True)

if __name__ == "__main__":
    {"mix": mixes, "q1": q1, "q2": q2, "q2b": q2b, "q3": q3}[sys.argv[1]]()
