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

## Phase 3 (tambahan)

| Fail | Fungsi |
|---|---|
| `ov.html` | Sistem tipografi baharu (Montserrat + Plus Jakarta Sans; Manrope/DM Sans untuk variasi subtitle), mask reveal, kad klien, ikon sejadah custom, `lint()` QA |
| `events.py` | `subtitles(font)` A/B/C, transkrip "pon", kad klien, label ruang (15), penutup 13B |
| `plan.py`, `build.py`, `preview.py` | Penutup 13B dengan crossfade 0.7 s (`xfade`), `ev_filter`, `out_dir` |
| `rooms.py` | Keyakinan selepas semakan semula Phase 3 |
| `batch_p3.py` | Render semua preview Phase 3 (P0–P7) |
| `versheet.py`, `mapsheet3.py` | Helaian semakan pemetaan ruang |
| `iconsheet.html` | Helaian set ikon |
