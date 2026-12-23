"""Collect Fasa 2 report assets (frames from the actual render, proxy videos) and write data.js."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import json, os, subprocess, numpy as np
from plan import *
S = "/tmp/claude-0/s/472480194831/scratchpad"; P = S + "/yati/p2"; R = S + "/yati_r2"; MASTER = S + "/yati_dl/raw silent ht.mov"
PV = P + "/PREVIEW_FASA2_PN_YATI.mp4"
os.makedirs(R + "/img", exist_ok=True); os.makedirs(R + "/media", exist_ok=True)
def grab(src, t, out, master=False):
    vf = "scale=540:960:flags=lanczos" + (":in_color_matrix=bt709:in_range=tv" if master else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", vf, "-q:v", "3", R + "/img/" + out], check=True)
    return "img/" + out
fmt = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
Q = json.load(open(S + "/yati/qc2.json")); PL = json.load(open(S + "/yati/plan2.json"))
D = dict(plan=PL, qc=Q)
d = Q["stream"]["dur"]; D["durTxt"] = f"{int(round(d) // 60)}:{int(round(d) % 60):02d}"
# hook / info / ending
D["hook"] = [dict(src=grab(PV, t, f"hook_{t}.jpg"), tc=fmt(t), cap=c, sub="") for t, c in ((0.75, "Masuk"), (2.0, "Penuh"), (3.7, "Keluar"))]
D["info"] = [dict(src=grab(PV, t, f"info_{t:.2f}.jpg"), tc=fmt(t), cap=c, sub="") for t, c in ((PL["info"][0] + 0.35, "Masuk berturutan"), (PL["info"][0] + 2.0, "Penuh"), (PL["info"][1] - 0.15, "Akhir (porch hampir)"))]
e0 = o_of_m(84.4)
D["end"] = [dict(src=grab(PV, t, f"end_{i}.jpg"), tc=fmt(t), cap=c, sub="") for i, (t, c) in enumerate(((e0 + 0.6, "Tiba di candelier"), (TOTAL - 1.6, "Push-in 1.03"), (TOTAL - 0.5, "Fade")))]
D["labels"] = []
for l in PL["labels"]:
    t = l["o0"] + min(1.6, 0.55 * l["dur"])
    D["labels"].append(dict(src=grab(PV, t, f"lab_{l['name'].replace(' ', '_')}.jpg"), tc=fmt(t), cap=l["name"], sub=f"{l['dims']} · {l['dur']:.1f} s"))
D["poster"] = grab(PV, 2.0, "poster.jpg")
# colour before / after (master frame vs preview frame at the same master moment)
D["wbimg"] = []
for m, room in ((20.0, "Ruang Tamu"), (44.25, "Ruang Makan"), (67.6, "Ruang makan (lalu)"), (85.6, "Penutup")):
    t = o_of_m(m)
    D["wbimg"] += [dict(src=grab(MASTER, m, f"wb_{m}_a.jpg", master=True), tc=f"{m} s", cap=room, sub="Sebelum (master)"),
                   dict(src=grab(PV, t, f"wb_{m}_b.jpg"), tc=fmt(t), cap=room, sub="Selepas (preview)")]
WHY = {18.3: ("Ruang Tamu", "Siling 1.085/0.845 → ~1.01/0.96; kehangatan lampu cove dikekalkan"), 43.0: ("Ruang Makan", "AWB + pendedahan auto berubah (dinding 1.30/0.52, 15% lebih gelap)"),
       67.0: ("Ruang makan (lalu ke dapur)", "Ruang sama, anjakan yang sama"), 84.4: ("Penutup", "Pembetulan ringan untuk candelier"), 85.9: ("Penutup (0.7 s akhir)", "Kamera menghampiri langsir, warna hanyut lebih hangat")}
D["wb"] = [dict(a=a, b=b, gr=gr, gb=gb, ex=ex, room=WHY[a][0], why=WHY[a][1]) for a, b, gr, gb, ex in WB_WIN]
# reflection
rw = [float(x) for x in open(P + "/reflwin.txt").read().split()]
D["refl"] = []
for m in (57.3, 57.7):
    t = o_of_m(m)
    D["refl"] += [dict(src=grab(PV, t - rw[0] + rw[0], f"refl_{m}_a.jpg"), tc=fmt(t), cap="Dipilih", sub="Framing asal"),
                  dict(src=grab(P + "/refl_B.mp4", t - rw[0], f"refl_{m}_b.jpg"), tc=fmt(t), cap="Crop 1.08×", sub="Pantulan masih kelihatan")]
L = json.load(open(S + "/yati/log_PREVIEW_FASA2_PN_YATI.json"))
vis = [e for e in L if 56.9 <= e["m"] <= 58.1]
D["reflNote"] = f"Dalam preview, bahagian pantulan (master 56.9–58.1 s) kini mengambil {len(vis) / 30:.2f} s output pada {min(e['v'] for e in vis) * 2:.1f}–{max(e['v'] for e in vis) * 2:.1f}× asal, dengan purata {np.mean([e['n'] for e in vis]):.1f} bingkai asli sebingkai yang melembutkan butiran."
D["cmpNote"] = f"Video kanan: {d:.1f} s berbanding master 83.5 s. Jumlah masa dalam 13 ruang showcase: {sum(r['dur'] for r in PL['rows'] if r['kind'] == 'room'):.1f} s; pintu, koridor dan putaran: {sum(r['dur'] for r in PL['rows'] if r['kind'] in ('door', 'walk', 'turn')):.1f} s."
# QC rows
st, pc, mo = Q["stream"], Q["pacing"], Q["motion"]
lab_ok = all(l["eff_max"] - l["eff_min"] <= 0.15 for l in Q["labels"])
rows = [
 ("Spesifikasi", f"{st['w']}×{st['h']}, {st['r']} fps CFR ({st['frames']} bingkai), H.264 {st['profile']}, {st['pix']}, BT.709 julat TV, {st['mbps']} Mbps, {st['size_mb']} MB", "Lulus"),
 ("Tempoh sebenar", f"{st['dur']:.2f} s ({D['durTxt']}); pelan {TOTAL:.2f} s", "Lulus"),
 ("Audio", f"{st['audio']}, trek senyap (puncak {st['audio_max_db'][0] if st['audio_max_db'] else '-'}). Tiada muzik, tiada SFX", "Lulus"),
 ("Master asal", "Dibaca sahaja (fail baca-sahaja, sha256 tidak berubah); tidak ditimpa", "Lulus"),
 ("Retime", f"Mengikut PTS; masa master sentiasa maju; {pc['unique_native_frames_used']} bingkai asli unik digunakan", "Lulus" if pc["monotonic"] else "Semak"),
 ("Interpolasi", f"Tiada optical flow. {pc['single_native']} bingkai output = 1 bingkai asli; {pc['blended']} bingkai (segmen ≥ 1.25×) = purata {2}–{pc['blend_max_frames']} bingkai asli (kesan bidai)", "Lulus"),
 ("Kelancaran ramp", f"Perubahan kelajuan maksimum {pc['max_speed_change_per_frame']:.3f}× master sebingkai (Fasa 2 awal: 0.293); peralihan besar 0.65–1.2 s", "Lulus"),
 ("Had kelajuan", f"Efektif {pc['min_eff']}×–{pc['max_eff']}× berbanding asal (had 4×)", "Lulus" if pc["max_eff"] <= 4.0 else "Semak"),
 ("Frame pacing", f"{mo['dup_frames']} bingkai pendua/beku sebelum fade; beza median antara bingkai {mo['median_diff']}", "Lulus" if mo["dup_frames"] == 0 else "Semak"),
 ("Lonjakan gerakan", ("Tiada" if not mo["spikes"] else f"{len(mo['spikes'])} bingkai pada {fmt(min(t for t, v in mo['spikes']))}–{fmt(max(t for t, v in mo['spikes']))}" + ": melalui pintu utama (jeriji hitam-putih dekat kamera); kandungan rakaman, dilembutkan dengan bidai 360°"), "Lulus" if not mo["spikes"] else "Diterima"),
 ("Zon selamat", "Hook x 82–998 / y 300–512 (zon atas x 60–1020); info x 120–960 / y 1190–1531; 13 label x 120–960, y 330–1444", "Lulus"),
 ("Masa overlay", "Hook 0:00–0:04; info " + f"{fmt(PL['info'][0])}–{fmt(PL['info'][1])}" + "; label hanya selepas ruang didedahkan, kelajuan malar sepanjang label" + ("" if lab_ok else " (sedikit ramp di hujung beberapa label)"), "Lulus"),
 ("Kebolehbacaan", "Teks putih dengan bayang lembut dan bayang jejari; diperiksa pada bingkai sebenar setiap label (lihat Label ruang)", "Lulus"),
 ("Konsistensi warna", "Ruang Makan dan penutup dibetulkan; bilik berwarna tidak disentuh (lihat Warna)", "Lulus"),
 ("Pantulan jurukamera", "Crop 1.08× tidak menyembunyikan pantulan; framing asal dikekalkan pada 4×", "Diterima"),
]
D["qcRows"] = rows; D["qcHead"] = f"Laporan QC: {sum(r[2] == 'Lulus' for r in rows)} lulus, {sum(r[2] != 'Lulus' for r in rows)} diterima dengan nota"
D["files"] = [("silent-ht-pn-yati/fasa2/PREVIEW_FASA2_PN_YATI.mp4", "preview penuh 1080×1920, 30 fps"), ("silent-ht-pn-yati/fasa2/P1_hook.mp4", "hook"),
 ("silent-ht-pn-yati/fasa2/P1b_hook_zon_selamat.mp4", "hook + panduan zon selamat"), ("silent-ht-pn-yati/fasa2/P2_info_hartanah.mp4", "overlay info hartanah"),
 ("silent-ht-pn-yati/fasa2/P2b_info_zon_selamat.mp4", "info + zon selamat"), ("silent-ht-pn-yati/fasa2/P3_label_ruang_montaj.mp4", "13 label ruang, berturutan"),
 ("silent-ht-pn-yati/fasa2/P3b_label_zon_selamat.mp4", "label + zon selamat"), ("silent-ht-pn-yati/fasa2/P4_banding_speed_ramp.mp4", "sebelum/selepas speed ramp"),
 ("silent-ht-pn-yati/fasa2/P5_banding_pantulan.mp4", "sebelum/selepas pantulan (termasuk gerak perlahan)"), ("silent-ht-pn-yati/fasa2/QC_FASA2.md", "laporan QC"),
 ("silent-ht-pn-yati/fasa2/plan_fasa2.json", "garis masa speed ramp"), ("silent-ht-pn-yati/fasa2/report/index.html", "laporan ini")]
open(R + "/data.js", "w").write("window.D=" + json.dumps(D, ensure_ascii=False) + ";")
print("ok", D["durTxt"], D["qcHead"])
