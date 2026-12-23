import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import json
from plan import *
S = "/tmp/claude-0/s/472480194831/scratchpad"
D = json.loads(open(S + "/yati_r2/data.js").read()[len("window.D="):-1]); Q = D["qc"]; PL = D["plan"]
fmt = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
L = ["# QC Fasa 2 — Silent House Tour Pn. Yati (preview kelulusan, bukan render akhir)", "",
     f"Fail: `PREVIEW_FASA2_PN_YATI.mp4` — {Q['stream']['dur']:.2f} s ({D['durTxt']}), {Q['stream']['frames']} bingkai, 1080×1920, 30 fps CFR. Tiada muzik, tiada SFX. Master asal tidak diubah.", "",
     "## Keputusan semakan", "", "| Semakan | Keputusan | Status |", "|---|---|---|"]
L += [f"| {a} | {b} | {c} |" for a, b, c in D["qcRows"]]
L += ["", "## Garis masa speed ramp (master → output)", "", "| Master (s) | Babak | Master × | Efektif × | Output | Tempoh |", "|---|---|---|---|---|---|"]
L += [f"| {r['a']:.1f}–{r['b']:.1f} | {r['scene']} | {r['v']} | {r['eff']} | {fmt(r['o0'])}–{fmt(r['o1'])} | {r['dur']:.2f} s |" for r in PL["rows"]]
L += ["", "Peralihan kelajuan: smoothstep, panjang 0.35–1.2 s master mengikut saiz perubahan, ~70% dalam segmen yang lebih laju.", "",
      "## Label ruang", "", "| Ruang | Dimensi | Output | Tempoh | Efektif semasa label | y |", "|---|---|---|---|---|---|"]
L += [f"| {l['name']} | {p['dims']} | {fmt(l['o0'])}–{fmt(l['o1'])} | {l['dur']:.2f} s | {l['eff_min']}–{l['eff_max']}× | {p['y']} |" for l, p in zip(Q["labels"], PL["labels"])]
L += ["", "## Pembetulan warna (tetingkap master)", "", "| Master (s) | Ruang | Gain R | Gain B | Pendedahan |", "|---|---|---|---|---|"]
L += [f"| {w['a']}–{w['b']} | {w['room']} | {w['gr']} | {w['gb']} | {w['ex']} |" for w in D["wb"]]
L += ["", "## Pantulan jurukamera", "", "Crop dinamik 1.08× (naik ~0.85 s semasa putaran, turun ~0.6 s) diuji: pantulan berada di tengah pintu kaca yang memenuhi bingkai, jadi crop tidak menyembunyikannya. Framing asal dikekalkan dengan speed ramp 4× (had maksimum). " + D["reflNote"], ""]
open(sys.argv[1], "w").write("\n".join(L) + "\n"); print("written", sys.argv[1])
