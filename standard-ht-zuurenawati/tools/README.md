# Toolchain Phase 2 (rujukan)

Pipeline tersuai untuk retime + overlay + audio. Tiada interpolasi frame.

| Fail | Fungsi |
|---|---|
| `src.py` | Nyahkod frame asal ikut indeks (VFR → indeks frame, seek tepat frame) |
| `plan.py` | **Timeline induk** (dialog, B-roll, laluan beramp, reveal, penutup) |
| `build.py` | Lengkung kelajuan (smoothstep), blend frame asal, gred warna, punch-in |
| `events.py` | Overlay: hook, subtitle, kad spek, label ruang, harga |
| `ov.html`, `render.js` | Overlay HTML/CSS dirender setiap frame oleh Chromium (Playwright), fon dari `../assets/fonts` |
| `audio.py` | Dialog + crossfade, EQ/NR ringan, muzik + ducking, SFX dijana, loudnorm −14 LUFS |
| `preview.py`, `batch.py` | Render petikan timeline sebagai preview |
| `edl.py`, `fill.py` | Jana jadual EDL & dokumen Phase 2 daripada timeline |

Laluan dalam skrip menunjuk ke direktori kerja sesi. Fail sumber (`assets/raw/`) dan muzik tidak disimpan dalam repo.
