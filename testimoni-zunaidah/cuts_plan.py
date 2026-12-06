# Source = assets/src/new/rawfull.mov (raw bersih tanpa caption, 25 fps). Masa dalam saat sumber.
# Zoom-transition dalam raw: 164.76-165.08 (masuk close) dan 191.32-191.64 (keluar wide).
ZOOMS=[(164.76,165.08),(191.32,191.64)]
SCENES=[
 ("S1","Hook 11/10",[(178.84,182.10)]),
 ("S2","After-sales service",[(159.50,160.16),(160.58,164.76),(165.22,167.00),(167.80,169.30)]),
 ("S3","Lepas serah kunci",[(223.35,225.81),(226.32,230.40)]),
 ("S4","Tindakan pantas",[(190.80,193.56),(196.40,198.18)]),
 ("S5","Defect -> siap",[(261.32,264.38),(264.90,268.60)]),
 ("S6","Something extra",[(270.76,271.10),(272.20,274.38)]),
 ("S7","Puas hati",[(198.46,201.30),(202.44,203.10),(203.50,206.30)]),
]
END_CARD=3.0
for _,_,segs in SCENES:
  for a,b in segs:
    assert b>a
    for z0,z1 in ZOOMS:  # tiada titik potong di dalam animasi zoom
      assert not (z0<a<z1 or z0<b<z1),(a,b)
if __name__=="__main__":
  t=0
  for sid,name,segs in SCENES:
    d=sum(b-a for a,b in segs); print(f"{sid} {t:6.2f}-{t+d:6.2f} ({d:.2f}s) {name}"); t+=d
  print(f"END {t:.2f}-{t+END_CARD:.2f}; total {t+END_CARD:.2f}s")
