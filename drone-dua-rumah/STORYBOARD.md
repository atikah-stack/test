# DRONE STORYTELLING — DUA RUMAH, SATU PAGAR
Pakej semakan sebelum final render — **Revisi 3** (versi B 4 footage: lihat FOOTAGE-REVIEW.md) (BELUM DIRENDER — menunggu kelulusan)

Perubahan revisi 2: pin lokasi 📍 "Rumah Mak" dengan motion tracking ketika reveal; outro diganti dengan gambar outro khas baharu dari Drive.

Perubahan revisi 3: teks counter dibesarkan (50 → 56 px); pin & label "Rumah Mak" dibesarkan (pin 58×77 px, label 34 px, tracking sama); dissolve 0.5 → 0.3 s; text shadow lembut pada closing; outro kekal penuh skrin (pilihan A) dengan blok tajuk + CTA dinaikkan 120 px ke dalam safe zone.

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
`storyboard_A_3footage.jpg` — 22 frame sebenar dari 0.15 s hingga 19.95 s.

## 3. Timeline (jumlah 20.0 s)
| Masa | Shot | Isi | Peralihan |
|---|---|---|---|
| 0.0 – 7.3 s | S1 (0162) | Hook 0.35–4.9 s, kemudian pullback | — |
| 7.0 – 14.3 s | S2 (0157) | Reveal rumah mak + kaunter 8.1–13.9 s + pin "Rumah Mak" 8.5–14.05 s | Dissolve 0.3 s (7.0–7.3) |
| 14.0 – 18.3 s | S3 (0156) | Wide + push-in perlahan 1.00→1.06, penutup 14.7–17.85 s | Dissolve 0.3 s (14.0–14.3) |
| 18.0 – 20.0 s | Outro | Gambar outro khas, **tepat 2.0 s termasuk animasi keluar** | Dissolve masuk 0.3 s; keluar 0.3 s (19.7–20.0) |

Durasi akhir: **20.0 s** (tidak melebihi had 20 s, termasuk outro).
Audio: **TIADA** — senyap sepenuhnya (fail akan dieksport tanpa trek audio).

## 4. Teks overlay (Montserrat, tengah X=540, dalam safe zone 90–990 / 288–1536)
| Teks | Gaya | Saiz | Kedudukan | Animasi |
|---|---|---|---|---|
| DAH BESAR PANJANG PUN / NAK BERKEPIT DENGAN MAK! | Huruf besar, Black 900; baris 1 putih, baris 2 kuning #FFD43B | 52 px, 2 baris | Atas (y ≈ 360–470), di langit — tidak tutup rumah | Naik + skala lembut, baris demi baris (0.35 s), fade keluar |
| Sekurang-kurangnya, / tak perlu tunggu raya / untuk jenguk mak. | Sentence case, SemiBold 600; "jenguk mak." kuning | 56 px, 3 baris | Atas (y ≈ 380–590), di atas bumbung | Soft fade-in baris demi baris |
| Dua rumah, satu pagar. ❤️ | Minimal, Medium 500, putih + hati merah, text shadow lembut | 52 px, 1 baris | Bawah (y ≈ 1360), atas laman — bawah rumah | Fade-in lembut, hati "pop" kecil |
| 📍 Rumah Mak | Pin merah + label pil putih, teks gelap Bold 700 | Pin 58×77 px, label 34 px | Hujung pin melekat pada bumbung merah rumah mak (pin + label y ≈ 1250–1400), label di kanan pin — tidak menutup banglo | Pop-up (back.out) 8.55 s, label masuk 8.85 s, fade keluar 13.75–14.05 s |

**Motion tracking pin:** `tools/track_pin.py` — optical flow (Lucas-Kanade + RANSAC) pada bumbung merah, setiap frame 30 fps, dilicinkan 5 frame. Pin bergerak bersama rumah (x 555–560, y 1330–1403).

Pratonton: `preview/01_hook`, `02_counter_pin`, `02b_pin_zoom` (zoom pin), `03_closing`, `03b_closing_zoom` (versi `_GUIDE` menunjukkan garis safe zone & X=540).

## 5. Outro
Gambar outro khas baharu dari folder Drive (`outro`, PNG 941×1672) → `assets/outro/outro-khas-1080.jpg` (1080×1920, Lanczos; nisbah asal 0.5628 ≈ 9:16, potong 0.5 px sahaja — tiada kecut/regang).

**Penuh skrin (pilihan A), CTA dalam safe zone:** `tools/outro_safe.py` → `outro-khas-1080-safe.jpg`. Jalur peta kosong antara pin Gong Badak dan tajuk (120 px) dirapatkan, jadi blok "NAK BINA BANGLO IDAMAN?" + butang "HUBUNGI KAMI SEGERA" + "BOLEH WALK-IN" naik 120 px (CTA kini y 1325–1525, dalam garis 1536). Tiada elemen dikecilkan/diregangkan; sambungan dilembutkan; 120 px bawah diisi pantulan tekstur laut yang sama. Tiada blur background.
Animasi (jumlah tepat 2.0 s, 18.0–20.0): fade masuk 0.3 s + zoom halus 1.12→1.00 (0.7 s), kilauan cahaya 18.6 s, glow pada butang "HUBUNGI KAMI SEGERA" (y 1325) 18.85 s, keluar: zoom 1.03 + fade 0.3 s (19.7–20.0).

Pratonton: `preview/04_outro.jpg`, `04_outro_GUIDE.jpg`.

## 6. Eksport (selepas lulus)
1080×1920, 30 fps, MP4 H.264 kualiti tinggi (~17 Mbps), tanpa audio + salinan telefon (~10 MB).
