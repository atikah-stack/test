# Semakan semula footage — Dua Rumah, Satu Pagar

Semua 8 raw footage dalam folder Drive disemak selepas grade (D-Log M → Rec.709, 30 fps): `semakan_8_footage.jpg`.
Perbandingan versi: `perbandingan_A_vs_B.jpg` · storyboard penuh: `storyboard_A_3footage.jpg`, `storyboard_B_4footage.jpg`.

## Versi A — 3 footage (Revisi 3)
| Masa | Footage | Babak |
|---|---|---|
| 0.0–7.3 s | 0162 | Hook + pullback (7.3 s satu shot) |
| 7.0–14.3 s | 0157 | Reveal rumah mak + pin + counter |
| 14.0–18.3 s | 0156 | Wide + closing |
| 18.0–20.0 s | Outro | 2.0 s |

## Versi B — 4 footage (cadangan)
| Masa | Footage | Babak |
|---|---|---|
| 0.0–3.3 s | **0161** (baru) | Hook a — sudut rendah depan-kiri merentasi pagar & laman; rumah mak belum kelihatan |
| 3.0–7.3 s | 0162 | Hook b + pullback — banglo dari depan, palma wipe ke reveal |
| 7.0–14.3 s | 0157 | Reveal rumah mak + pin "Rumah Mak" + counter (tidak berubah) |
| 14.0–18.3 s | 0156 | Wide + closing (tidak berubah) |
| 18.0–20.0 s | Outro | 2.0 s (tidak berubah) |

Aliran sudut: rendah/sisi (0161) → depan, dekat lalu undur (0162) → atas, dari belakang rumah mak (0157) → wide tinggi (0156).
Tiada shot melebihi 7.3 s; hook kini dua sudut (3.3 s + 4.3 s), semua peralihan dissolve 0.3 s — tempo sinematik, bukan fast cut.
Semua teks, grafik, pin, styling dan outro Revisi 3 kekal. 20.0 s, tanpa audio.

## Sebab footage lain tidak dipilih
| Footage | Sebab |
|---|---|
| 0153 | Sudut depan hampir sama dengan 0162 (berulang). Bumbung merah rumah mak kelihatan di tepi kanan sepanjang klip — twist terdedah terlalu awal. |
| 0163 | Sudut sisi/belakang dengan deretan kedai di latar belakang — tidak menunjukkan hubungan dua rumah, lari dari konteks cerita. |
| 0164 | Sudut belakang; rumah jiran berbumbung teal menonjol di sebelah banglo — penonton mungkin sangka itu rumah mak. Rumah mak tidak jelas. |
| 0166 | Duplikasi 0162 (depan + palma wipe) dan bumbung merah rumah mak kelihatan di tepi kanan — tiada nilai tambah, dedah twist awal. |

Versi 5 footage dipertimbangkan (menambah 0163 atau 0166/0153) tetapi tidak dicadangkan: tiada footage kelima yang menambah
cerita tanpa mendedahkan rumah mak terlalu awal atau mengulang sudut sedia ada, dan potongan tambahan akan menjadikan hook terlalu laju.

Bina: `python3 build.py A` (3 footage) atau `python3 build.py B` (4 footage).
