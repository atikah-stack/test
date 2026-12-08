# DRONE STORYTELLING — DUA RUMAH, SATU PAGAR
Pakej semakan sebelum final render — **Revisi 2** (BELUM DIRENDER — menunggu kelulusan)

Perubahan revisi 2: pin lokasi 📍 "Rumah Mak" dengan motion tracking ketika reveal; outro diganti dengan gambar outro khas baharu dari Drive.

## 1. Footage dipilih (folder Drive)
| Shot | Fail asal | Kegunaan |
|---|---|---|
| S1 | `dji_fly_20260909_132556_0162_1788967859296_video_d_logm.mov` | Hook + pullback (rumah banglo dekat, drone undur, pokok kelapa lalu di depan) |
| S2 | `dji_fly_20260909_132234_0157_1788967882226_video_d_logm.mov` | Reveal: rumah mak (bumbung merah) di depan, banglo di belakang — kaunter |
| S3 | `dji_fly_20260909_132142_0156_1788967894015_video_d_logm.mov` | Wide: dua rumah dalam satu kawasan + sawah — penutup |

Tidak digunakan (telah disemak): 0153, 0161, 0163, 0164, 0166.

Semua footage asal = DJI D-Log M, 25 fps, tiada audio. Diproses:
- D-Log M → Rec.709, warna natural sinematik (sedikit hangat, tiada over-saturation)
- 25 → 30 fps dengan slow motion 0.83× (setiap frame asal dimainkan sekali — tiada frame berganda, licin)
- Skala 1080×1920 kekal nisbah (crop tengah sahaja, tiada regangan/distortion)

## 2. Storyboard visual
`storyboard.jpg` — 22 frame sebenar dari 0.15 s hingga 19.95 s.

## 3. Timeline (jumlah 20.0 s)
| Masa | Shot | Isi | Peralihan |
|---|---|---|---|
| 0.0 – 7.5 s | S1 (0162) | Hook 0.35–4.9 s, kemudian pullback | — |
| 7.0 – 14.5 s | S2 (0157) | Reveal rumah mak + kaunter 8.1–13.9 s + pin "Rumah Mak" 8.5–14.05 s | Dissolve 0.5 s (7.0–7.5) |
| 14.0 – 18.25 s | S3 (0156) | Wide + push-in perlahan 1.00→1.06, penutup 14.7–17.85 s | Dissolve 0.5 s (14.0–14.5) |
| 18.0 – 20.0 s | Outro | Gambar outro khas, **tepat 2.0 s termasuk animasi keluar** | Dissolve masuk 0.3 s; keluar 0.3 s (19.7–20.0) |

Durasi akhir: **20.0 s** (tidak melebihi had 20 s, termasuk outro).
Audio: **TIADA** — senyap sepenuhnya (fail akan dieksport tanpa trek audio).

## 4. Teks overlay (Montserrat, tengah X=540, dalam safe zone 90–990 / 288–1536)
| Teks | Gaya | Saiz | Kedudukan | Animasi |
|---|---|---|---|---|
| DAH BESAR PANJANG PUN / NAK BERKEPIT DENGAN MAK! | Huruf besar, Black 900; baris 1 putih, baris 2 kuning #FFD43B | 52 px, 2 baris | Atas (y ≈ 360–470), di langit — tidak tutup rumah | Naik + skala lembut, baris demi baris (0.35 s), fade keluar |
| Sekurang-kurangnya, / tak perlu tunggu raya / untuk jenguk mak. | Sentence case, SemiBold 600; "jenguk mak." kuning | 50 px, 3 baris | Atas (y ≈ 380–560), di atas bumbung | Soft fade-in baris demi baris |
| Dua rumah, satu pagar. ❤️ | Minimal, Medium 500, putih + hati merah | 52 px, 1 baris | Bawah (y ≈ 1360), atas laman — bawah rumah | Fade-in lembut, hati "pop" kecil |

| 📍 Rumah Mak | Pin merah + label pil putih, teks gelap Bold 700 | Pin 46×61 px, label 28 px | Hujung pin melekat pada bumbung merah rumah mak (y ≈ 1270–1400), label di kanan pin — tidak menutup banglo | Pop-up (back.out) 8.55 s, label masuk 8.85 s, fade keluar 13.75–14.05 s |

**Motion tracking pin:** `tools/track_pin.py` — optical flow (Lucas-Kanade + RANSAC) pada bumbung merah, setiap frame 30 fps, dilicinkan 5 frame. Pin bergerak bersama rumah (x 555–560, y 1330–1403).

Pratonton: `preview/01_hook`, `02_counter_pin`, `02b_pin_zoom` (zoom pin), `03_closing` (versi `_GUIDE` menunjukkan garis safe zone & X=540).

## 5. Outro
Gambar outro khas baharu dari folder Drive (`outro`, PNG 941×1672) → `assets/outro/outro-khas-1080.jpg` (1080×1920, Lanczos; nisbah asal 0.5628 ≈ 9:16, potong 0.5 px sahaja — tiada kecut/regang).
Animasi (jumlah tepat 2.0 s, 18.0–20.0): fade masuk 0.3 s + zoom halus 1.12→1.00 (0.7 s), kilauan cahaya 18.6 s, glow pada butang "HUBUNGI KAMI SEGERA" 18.85 s, keluar: zoom 1.03 + fade 0.3 s (19.7–20.0).

Pilihan susun atur (perlu keputusan):
- **A — penuh skrin (saiz standard)** `preview/04_outro.jpg`: butang CTA & "BOLEH WALK-IN" (y 1445–1645) melepasi garis safe zone bawah 1536 — mungkin ditutup kapsyen TikTok/Reels.
- **B — 86% di tengah** `preview/04_outro_B_dalam_safezone.jpg`: semua teks & CTA dalam safe zone (CTA bawah y ≈ 1455); tepi diisi versi kabur gambar yang sama. Nisbah kekal.
Perbandingan: `preview/04_outro_A_vs_B.jpg`.

## 6. Eksport (selepas lulus)
1080×1920, 30 fps, MP4 H.264 kualiti tinggi (~17 Mbps), tanpa audio + salinan telefon (~10 MB).
