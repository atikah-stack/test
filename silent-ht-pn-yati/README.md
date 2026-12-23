# Silent House Tour — Pn. Yati (Pasir Puteh, Kelantan)

Fasa 1 — Analisis footage & perancangan speed ramp. **Menunggu kelulusan sebelum Fasa 2.**

- `fasa1/index.html` — laporan HTML (buka dalam pelayar; bingkai sebenar dalam `fasa1/img/`)
- `fasa1/plan.json` — pelan segmen kelajuan (masa master, kelajuan, masa output, label ruang)
- `tools/` — skrip analisis (motion.py: optical flow per bingkai; sheet.py: contact sheet; plan.py: pelan speed ramp)

Master asal (`raw silent ht.mov`, HEVC 1080×1920 120 fps, 87.9 s) tidak disimpan dalam repo dan tidak diubah.
Plat nombor rumah dalam bingkai 0.8 s telah dikaburkan.

## Fasa 2 — Preview suntingan & gerakan (menunggu kelulusan)

Folder `fasa2/` (video dalam Git LFS):

- `PREVIEW_FASA2_PN_YATI.mp4` — preview penuh 1080×1920, 30 fps, 1:44, tanpa muzik/SFX
- `P1_hook*.mp4`, `P2_info_hartanah*.mp4`, `P3_label_ruang*.mp4` — preview overlay (versi `b` dengan panduan zon selamat)
- `P4_banding_speed_ramp.mp4`, `P5_banding_pantulan.mp4` — perbandingan sebelum/selepas
- `QC_FASA2.md`, `qc_fasa2.json`, `plan_fasa2.json` — laporan QC dan garis masa speed ramp
- `report/index.html` — laporan visual dengan bingkai sebenar
- `tools/` — skrip retime, overlay, gred dan QC

Bukan render akhir. Muzik, SFX dan pengemasan akhir menunggu kelulusan.
