# VIDEO TANAH AZIZ V2 — PENILAIAN TEKNIKAL & CADANGAN KREATIF

**Status:** Penilaian sahaja. Belum ada transkripsi, suntingan atau render. **Menunggu kelulusan.**
Projek baharu: `tanah-aziz-v2/`. Projek V1 (`tanah-aziz/`) tidak diubah.

## 1. Footage presenter V2 (disahkan)
| Perkara | Nilai |
|---|---|
| Fail | `assets/src/raw-presenter-v2.mov` (196.5 MB, dimuat turun daripada Drive) |
| Kamera | iPhone 16 Pro Max, 10 Dis 2026 13:07 |
| Video | HEVC 10-bit, **3840×2160 diputar → 2160×3840 potret (4K)**, 25 fps, **HDR HLG** |
| Audio | AAC 48 kHz stereo. Lantai bunyi −60 dB, ucapan median −17 dB (bersih; ada mikrofon klip) |
| Tempoh | 73.66 s. Ucapan 0.25–72.0 s. 18 jeda > 0.6 s (terpanjang 2.1 s pada 67.3 s) |
| Ekor | 72.2 s ke hujung: kamera jatuh ke langit/pokok, **tidak boleh guna** |

Perbezaan utama berbanding V1: sumber V1 ialah 1080×1920 SDR. V2 ialah **4K HDR**. Jadi:
- **Ruang zum 2×** tanpa kehilangan ketajaman pada output 1080×1920.
- Perlu **tone-mapping HLG → SDR BT.709** sekali sahaja supaya warna sepadan dengan drone. Ujian: hable + zscale memberi rupa yang sepadan dengan V1.

### Peta visual (tanpa transkripsi; daripada analisis gerakan dan lembaran kontak)
| Masa sumber | Pembingkaian | Gerakan kamera | Potensi |
|---|---|---|---|
| 0–15 s | Separuh badan, rumah di belakang, langit ±35 % atas | Pegang tangan, pan 20–40 px/s | Kinetik, teks di belakang presenter (langit) |
| 15–20 s | Presenter berpusing, menunjuk | **Pan laju 126 px/s** | Peralihan lancar (whip-pan) |
| 20–36 s | Separuh/¾ badan di tepi jalan, padang dan rumah | Stabil 30 px/s | Skrin pisah, grafik harga/lot |
| 36–50 s | Presenter bergerak dan menunjuk arah | **Pan 93–268 px/s, condong 48–52 s** | Peralihan, padanan arah tunjuk → drone |
| 50–72 s | **Badan penuh di jalan lurus panjang**, padang terbuka, langit ±45 % | Paling stabil (17–20 px/s) | **Tipografi ruang 3D atas jalan**, teks di belakang presenter, CTA |

Lokasi GPS rakaman sama dengan kawasan lot V1 (Semerak, Tok Bali).

## 2. Kebolehlaksanaan teknik
| Teknik | Status | Cara / sumber |
|---|---|---|
| Aliran & rentak dinamik | ✅ Boleh | EDL bingkai; potongan pada jeda; rentak lebih laju daripada V1 |
| Pembingkaian & zum keyframe | ✅ Boleh (lebih baik dari V1) | Sumber 4K: punch-in sehingga 2× tanpa upscale; zum lengkung smoothstep |
| Tipografi kinetik | ✅ Boleh | Enjin overlay HTML/Playwright V1 |
| Teks di belakang presenter | ✅ Boleh | Matte RVM baharu untuk V2 (hanya segmen terpilih) |
| Tipografi ruang 3D | 🟡 Boleh sebagai **2.5D** | Teks dilekat pada satah tanah (jalan) melalui homografi KLT + perspektif; dihalang oleh matte presenter. Pada drone 4B3E: "PT 9324" terbaring atas tanah guna homografi V1 sedia ada |
| Skrin pisah dinamik | ✅ Boleh | Presenter 4K (potongan ketat) + drone, pembahagi beranimasi |
| Komposit latar | 🟡 Separa | Presenter (matte) atas panel drone/foto udara secara **gaya grafik**, bukan ganti latar realistik |
| Grafik gerakan imersif | ✅ Boleh | Komponen V1 + reka letak baharu |
| Pendedahan drone sinematik | ✅ Boleh | Speed-ramp, push-in, julat klip yang belum diguna V1 |
| Sempadan lot dijejak tanah | ✅ Boleh, **tanpa jejak semula** | Data bucu 4B3E V1 (`VF_copy_4B3E.npy`, 0–7.78 s) diguna semula |
| B-roll kontekstual | 🟡 Terhad | Hanya drone sedia ada + syot jalan dalam footage V2. Tiada stok/AI |
| Peralihan visual lancar | ✅ Boleh | Whip-pan semula jadi (15–20, 44–48 s), padanan arah gerakan, peralihan topeng presenter, zum-tembus |

## 3. Alat tambahan
Tiada alat wajib. Semua di atas boleh dibuat dengan alat sedia ada: ffmpeg (zscale/tonemap), OpenCV, onnxruntime + RVM, Playwright dan whisper.cpp.

Pilihan sahaja (tidak disyorkan kecuali diminta):
- **Model kedalaman (Depth Anything ONNX)**: parallax 2.5D atau kabur kedalaman pada foto udara.
- **COLMAP/Blender**: penyelesaian kamera 3D sebenar. Tidak dipasang, berat di CPU, dan tidak perlu untuk teks atas satah jalan.

## 4. Had teknikal & alternatif
| Had | Kesan | Alternatif |
|---|---|---|
| Tiada penyelesaian kamera 3D penuh | Teks 3D tidak boleh "berdiri" dengan parallax sebenar | 2.5D atas satah tanah (homografi); ekstrusi/bayang CSS 3D |
| Kamera pegang tangan dan pan laju | Teks yang dijejak boleh goyang semasa pan | Guna teks dijejak hanya pada 50–72 s dan 20–36 s; pan laju dijadikan peralihan |
| Komposit latar | Cahaya/perspektif tidak sepadan jika cuba realistik | Gaya panel/kad grafik yang jelas sebagai grafik; tidak memalsukan lokasi |
| Kumpulan drone kecil (8 klip) dan banyak sudah diguna V1 | Risiko nampak berulang | Julat belum diguna, gred berbeza, speed-ramp, skrin pisah, pembalikan masa (drone sahaja) |
| HDR HLG | Perlu tone-map | Satu mezzanine SDR 4K, sekali sahaja |
| Kandungan ucapan belum diketahui | Storyboard masih sementara | Dimuktamadkan selepas satu transkripsi |
| `IMG_2825` senget 37° | Hampir tidak boleh guna | Mungkin 1–1.5 s di hujung (hampir rata) selepas putar + potong; jika tidak, tidak diguna |

## 5. Cadangan konsep: "DARI JALAN KE TANAH" — Immersive Hybrid
Identiti berbeza daripada V1 tetapi kekal jenama Mahligai Idaman:
- **Warna:** merah jenama (logo pada baju) + putih + panel kaca gelap. Kuning V1 dikhaskan untuk garis sempadan sahaja.
- **Tipografi:** Montserrat dikekalkan (jenama), tetapi reka letak editorial: tajuk besar rata kiri, perkataan gergasi di belakang presenter, teks 3D atas jalan. Tiada kad tengah seperti V1.
- **Gred:** SDR sinematik lebih kontras dan sejuk sedikit pada langit. Kulit kekal semula jadi.
- **Rentak:** pembukaan laju (potongan 1–2 s), bahagian tengah bernafas pada syot drone, penutup tenang di jalan panjang.

### Storyboard sementara (ikut susunan ucapan asal; masa dimuktamadkan selepas transkripsi)
| Babak | Sumber V2 | Visual | Teknik |
|---|---|---|---|
| 1. Hook | 0–6 s | Cold open drone **1A84 0–3.5 s** (belum diguna V1) speed-ramp, kemudian potong ke presenter punch-in 1.3×. Teks hook gergasi di langit **di belakang** presenter | Kinetik, teks belakang presenter, zum keyframe |
| 2. Lokasi | 6–15 s | Skrin pisah menegak: presenter (atas) dan **144 2.6–6.1 s** laut di ufuk (bawah); label lokasi | Skrin pisah dinamik |
| 3. Peralihan | 15–20 s | Whip-pan presenter dipadankan ke pan drone **1836 1.7–4.3 s** | Peralihan lancar |
| 4. Lot | 20–36 s | **4B3E 0–3.6 s** (julat belum diguna V1): sempadan kuning dijejak tanah dengan "dinding cahaya" naik dari bucu; **"PT 9324" terbaring atas tanah** (2.5D). Kemudian presenter + kad harga/keluasan rata kiri | Sempadan dijejak, tipografi ruang, grafik |
| 5. Kemudahan | 36–50 s | Arah tunjuk presenter dipadankan ke drone JU/4E71 (julat atau gred berbeza) dengan label landmark V1 yang telah dijejak; pan laju 44–48 s sebagai peralihan | Padanan gerakan, B-roll kontekstual |
| 6. Jalan panjang | 50–66 s | Badan penuh di jalan: jarak kemudahan (600 m / 500 m / 1 km / 1.5 km) **terbaring atas jalan** menjauh ke titik lenyap; presenter berdiri di hadapannya | Tipografi ruang 3D, teks belakang presenter |
| 7. CTA | 66–72 s | Presenter matte atas panel latar drone DJI (gred, kabur) + CTA merah jenama | Komposit latar (gaya grafik) |

Semua maklumat hartanah diambil daripada data V1 yang disahkan (PT 9324, 6,081 KPS / 565 m², RM388,000, 1,400 KPS, 600 m / 500 m / 1 km / 1.5 km). Grafik hanya dipaparkan jika presenter V2 menyebutnya atau ia sepadan dengan ucapan. Tiada teks pemegang tempat.

## 6. Pilihan drone (julat sumber)
| Klip | Julat V2 | Status V1 | Kegunaan V2 |
|---|---|---|---|
| **1A84** | 0–3.5 s | Tidak diguna V1 | Cold open / hampiran lot (elak asap 3.5 s+) |
| **144FC** | 2.6–6.1 s | V1 guna 0–2.6 sahaja | Laut di ufuk, skrin pisah lokasi |
| **1836** | 1.7–4.3 s | V1 guna 0–1.7 sahaja | Padanan whip-pan, panorama bukit |
| **4B3E** | 0–3.6 s | V1 guna 3.6–7.8 | Sempadan + teks 2.5D (data jejak V1 diguna semula) |
| **DJI D-Log** | 7.6–9.4 s (+ julat lain dengan gred berbeza) | V1 guna 0–7.6 | Latar CTA (kabur) / tekstur tanah |
| JU / 4E71 | Hampir semua diguna V1 | — | Dalam panel skrin pisah atau dengan gred/kelajuan berbeza; label landmark dijejak V1 diguna semula |
| IMG_2825 | ±5–6.3 s jika boleh dirata | Tidak diguna | Sisipan aras tanah (pilihan) |

## 7. Anggaran masa pemprosesan (CPU 4 teras)
| Langkah | Anggaran |
|---|---|
| Mezzanine SDR (4K + proksi 1080) sekali | 8–12 min |
| Satu transkripsi Whisper large-v3 (73 s) + snap onset | 6–10 min |
| Matte RVM, segmen terpilih sahaja (±30–35 s) | 4–8 min |
| Jejak satah jalan (50–72 s) + pengesahan | 3–5 min |
| Overlay HTML (cache) | 8–12 min |
| Pratonton 720×1280 setiap segmen | 1–2 min setiap satu |
| Render akhir 1080×1920 + QC | 30–40 min |
| **Jumlah pengiraan** | **±1.5–2 jam**, tidak termasuk masa menunggu kelulusan |

## 8. Aliran kerja dioptimumkan
1. **Satu mezzanine SDR**: nyahkod HEVC HDR sekali sahaja; semua langkah lain baca mezzanine.
2. **Satu transkripsi** Whisper large-v3 untuk seluruh audio V2. Tiada larian semula per calon; pengesahan, jika perlu, dibuat dalam satu kelompok dengan model lebih laju. Audio/transkrip V1 tidak diguna.
3. **Matte hanya untuk julat EDL yang memerlukannya**, dicache dalam FFV1.
4. **Guna semula data V1**: homografi 4B3E, jejak landmark JU, enjin overlay, rantaian audio (−14 LUFS), skrip QC. Pengecaman tanah dan penjejakan tidak diulang.
5. **Pratonton 720×1280 25 fps** untuk segmen yang diubah sahaja; render penuh 1080×1920 hanya selepas kelulusan.
6. Semakan status render setiap 30 s; tiada `sleep` panjang.
7. Tiada muzik latar atau kesan bunyi.

## 9. Kelulusan diperlukan
1. Konsep "Dari Jalan ke Tanah" dan identiti warna (merah jenama + putih; kuning untuk sempadan sahaja)?
2. Teknik yang hendak dimasukkan (semua 12, atau senarai pendek)?
3. Pilihan drone dalam Seksyen 6, termasuk menggunakan semula JU/4E71 dalam gaya berbeza?
4. Komposit latar dalam gaya grafik (bukan ganti latar realistik)?
5. Boleh mula transkripsi tunggal dan mezzanine selepas kelulusan?
6. (Pilihan) Ada rakaman aras tanah tambahan (lot dari dekat, pantai, masjid, PETRON) untuk B-roll?
