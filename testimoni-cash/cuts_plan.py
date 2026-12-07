# Angle 03 — Bina Rumah Bayar Cash. Sumber: ../testimoni-zunaidah/assets/src/new/rawfull.mov (raw bersih, 25 fps)
# Masa dalam saat sumber. Raw 07:40–09:30 adalah satu shot wide tanpa perubahan framing.
SCENES = [
 ("S1", "Hook: berhati-hati", [(531.06, 533.48)]),
 ("S2", "Guna wang sendiri", [(480.30, 483.90)]),
 ("S3", "Kurang kepakaran", [(502.66, 504.10), (505.06, 505.70), (506.76, 510.56)]),
 ("S4", "Kerisauan claim", [(551.10, 552.00), (552.34, 557.26), (558.02, 560.12)]),
 ("S5", "Trust", [(534.60, 535.04), (535.60, 538.20), (538.74, 540.44), (541.15, 542.24)]),
 ("S5b", "Tenang", [(544.86, 546.48), (546.98, 547.70), (548.32, 549.34), (549.66, 551.10)]),
 ("S6", "Puas hati", [(560.08, 561.22), (562.22, 563.00), (563.44, 563.72), (564.24, 565.76)]),
]
END_CARD = 4.0
ZOOMS = []
if __name__ == "__main__":
  t = 0
  for sid, name, segs in SCENES:
    d = sum(b - a for a, b in segs); print(f"{sid} {t:6.2f}-{t+d:6.2f} ({d:.2f}s) {name}"); t += d
  print(f"END {t:.2f}-{t+END_CARD:.2f}; total {t+END_CARD:.2f}s")
