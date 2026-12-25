# Fasa 2B — Ujian Pembuangan Objek (3 ruang) · Pn Yati

> **DIBATALKAN oleh pelanggan (25 Dis 2026).** Fasa 2B tidak digunakan. Preview semasa: `silent-ht-pn-yati/v2/` — tanpa sebarang pembuangan objek.

Status: **UJIAN UNTUK KELULUSAN** — bukan render akhir. Tiada muzik, tiada SFX. Master asal tidak diubah.

Kaedah: pembaikan setempat sahaja (bukan AI, bukan penjanaan semula bingkai penuh).
- Topeng objek dikesan semula pada setiap bingkai asal.
- Garisan skirting dan lantai dikesan semula pada setiap bingkai daripada bahagian yang kelihatan di kedua-dua sisi objek.
- Setiap satah (dinding / skirting / lantai) diisi hanya daripada pikselnya sendiri dalam bingkai yang sama, kemudian tekstur marmar dipindahkan dari sebelah.
- Tampalan dikenakan sebelum gred, jadi speed ramp, gred warna dan label Fasa 2 kekal sama.

## Video perbandingan

Setiap video dimainkan dua kali: kelajuan sebenar, kemudian ½ kelajuan (bingkai diulang, tiada interpolasi).

| Fail | Ruang | Kiri | Kanan |
|---|---|---|---|
| `BA_2B_RUANG_KELUARGA.mp4` | Ruang Keluarga | Sebelum | **Selepas (dibuang)** |
| `BA_2B_PORCH.mp4` | Porch | Asal (dikekalkan) | Percubaan — ditolak |
| `BA_2B_RUANG_MAKAN.mp4` | Ruang Makan | Asal (dikekalkan) | Percubaan — ditolak |

Semua video 1080×1260, H.264, tanpa audio.

## DIBUANG

| # | Item | Masa master | Catatan |
|---|---|---|---|
| R1 | Tangga lipat hitam | 22.62–24.00 s | Bersandar pada dinding kosong; skirting kelihatan di kedua-dua sisi |
| R2 | Panel hiasan bercorak (belum dipasang) | sama | Sama |
| R3 | Baldi/beg merah + barang kecil merah jambu di lantai | sama | Sama |

QC Ruang Keluarga:
- Skirting bersambung lurus.
- Tiada kelipan antara bingkai (semakan bingkai demi bingkai).
- Meja sisi kayu, sofa berbalut dan langsir tidak disentuh (meja sisi dalam zon kunci).
- Transisi masuk/keluar dan speed ramp telah disemak.

## DIKEKALKAN & DILAPORKAN UNTUK SEMAKAN

Rujuk `media/DIKEKALKAN_BUKTI.jpg`.

| # | Ruang | Item | Sebab dikekalkan |
|---|---|---|---|
| P1 | Porch | Gulungan tikar/paip di tepi porch | Menutup pasu pokok, bebendul tepi dan batu kerikil yang tidak pernah kelihatan. Percubaan menghasilkan tompok kabur (`media/porch_percubaan_ditolak.jpg`). |
| P2 | Porch | Penyembur oren, penyapu, payung biru bersandar | Bertindih bingkai tingkap dan cermin bersama pantulan. Kabinet bersebelahan (perabot) terkunci. |
| P3 | Porch | Botol di atas kabinet | Latar belakang ialah cermin tingkap dengan pantulan kereta. Botol duduk di atas perabot yang dikunci. |
| P4 | Porch | Kabinet kelabu | Perabot — kunci. |
| — | Porch | Kerusi/meja plastik, orang duduk, pemotong rumput | Latar kompleks (rumput, pagar, orang). |
| — | Porch | Kesan habuk/simen pada jubin | Kemasan lantai; membuangnya bermaksud menjana semula lantai. |
| K1 | Keluarga | Kotak kadbod + barang berbalut plastik | Bersentuhan dengan sofa berbalut (kunci). |
| K2 | Keluarga | Menara pembesar suara + objek biru | Ada pantulan pada lantai berkilat; bersebelahan bingkai pintu bilik. |
| K3 | Keluarga | Kerusi plastik putih, mainan/barang merah | Bertindih langsir (kunci). |
| — | Keluarga | Kotak plastik merah jambu di atas meja sisi | Di atas perabot; latarnya sofa (kunci). |
| — | Keluarga/Tamu | Kipas berdiri, pembalut plastik sofa | Kipas ialah perabot. Pembalut sebahagian daripada sofa (kunci). |
| M1 | Makan | Kelompok sudut: bakul merah, tangga hitam, tangga aluminium merah, papan kekisi, kotak berwarna, beg kelabu | Tapak tiang, skirting tiang dan pertemuan tiang–lantai tidak pernah kelihatan dalam footage, jadi perlu direka. Percubaan menghasilkan tiang/lantai kabur dan sisa pantulan merah (`media/makan_percubaan_ditolak.jpg`). |
| M2 | Makan/Tamu | Kotak di sebelah sofa berbalut | Bersentuhan dengan sofa (kunci). |
| M3 | Makan (dapur di hujung) | Mesin merah (generator) + tikar | Kelihatan melalui laluan sempit; sudut/skirting di belakangnya tidak cukup kelihatan dan ia dilindungi tepi dinding yang bergerak. Akan dinilai semula semasa Dapur. |

## Fail

- `media/keluarga_sebelum_selepas_a.jpg`, `media/keluarga_sebelum_selepas_b.jpg` — Ruang Keluarga, bingkai penuh resolusi (atas: asal, bawah: selepas).
- `code/` — skrip pembaikan:
  - `v3.py` — pengesanan garisan dan isian satah setiap bingkai;
  - `track.py`, `plate.py` — plat dan aliran;
  - `render2b.py` — enjin Fasa 2 + tampalan;
  - `compare2b.py`.
