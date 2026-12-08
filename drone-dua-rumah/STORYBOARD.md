# DRONE STORYTELLING — DUA RUMAH, SATU PAGAR
Pakej semakan sebelum final render (BELUM DIRENDER — menunggu kelulusan)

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
`storyboard.jpg` — 19 frame sebenar dari 0.15s hingga 19.6s.

## 3. Timeline (jumlah 20.0 s)
| Masa | Shot | Isi | Peralihan |
|---|---|---|---|
| 0.0 – 7.5 s | S1 (0162) | Hook 0.35–4.9 s, kemudian pullback | — |
| 7.0 – 14.5 s | S2 (0157) | Reveal rumah mak + kaunter 8.1–13.9 s | Dissolve 0.5 s (7.0–7.5) |
| 14.0 – 18.25 s | S3 (0156) | Wide + push-in perlahan 1.00→1.06, penutup 14.7–17.85 s | Dissolve 0.5 s (14.0–14.5) |
| 18.0 – 20.0 s | Outro | Gambar outro 2 s | Dissolve masuk 0.3 s; keluar 0.3 s di hujung |

Durasi akhir: **20.0 s** (tidak melebihi had 20 s, termasuk outro).
Audio: **TIADA** — senyap sepenuhnya (fail akan dieksport tanpa trek audio).

## 4. Teks overlay (Montserrat, tengah X=540, dalam safe zone 90–990 / 288–1536)
| Teks | Gaya | Saiz | Kedudukan | Animasi |
|---|---|---|---|---|
| DAH BESAR PANJANG PUN / NAK BERKEPIT DENGAN MAK! | Huruf besar, Black 900; baris 1 putih, baris 2 kuning #FFD43B | 52 px, 2 baris | Atas (y ≈ 360–470), di langit — tidak tutup rumah | Naik + skala lembut, baris demi baris (0.35 s), fade keluar |
| Sekurang-kurangnya, / tak perlu tunggu raya / untuk jenguk mak. | Sentence case, SemiBold 600; "jenguk mak." kuning | 50 px, 3 baris | Atas (y ≈ 380–560), di atas bumbung | Soft fade-in baris demi baris |
| Dua rumah, satu pagar. ❤️ | Minimal, Medium 500, putih + hati merah | 52 px, 1 baris | Bawah (y ≈ 1360), atas laman — bawah rumah | Fade-in lembut, hati "pop" kecil |

Pratonton: `preview/01_hook`, `02_counter`, `03_closing` (versi `_GUIDE` menunjukkan garis safe zone & X=540).

## 5. Outro
`preview/04_outro.jpg` — gambar outro standard Mahligai Idaman ("NAK BINA BANGLO IDAMAN? HUBUNGI KAMI SEGERA"), saiz/nisbah sama seperti video terdahulu, dalam safe zone.
Animasi: fade masuk + zoom halus 1.12→1.00, kilauan cahaya, glow pada CTA; keluar fade 0.3 s.
**Nota:** gambar outro khas tidak dijumpai dalam folder Drive — sila muat naik jika berbeza.

## 6. Eksport (selepas lulus)
1080×1920, 30 fps, MP4 H.264 kualiti tinggi (~17 Mbps), tanpa audio + salinan telefon (~10 MB).
