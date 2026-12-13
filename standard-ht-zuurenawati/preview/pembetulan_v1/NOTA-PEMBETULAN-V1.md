# V1 — Recovery & Minor Correction (preview sahaja, belum final render)

Projek yang dipulihkan: **Standard House Tour with Presenter V1**, iaitu Pn. Zureenawati, presenter bertudung hitam, final asal 2:22.4. Enjin, timeline, footage sumber (`assets/raw/source_house_tour.mov`), muzik dan SFX V1 digunakan semula. Projek V2 tidak disentuh.

## 1. Hook baharu
| | Lama | Baharu |
|---|---|---|
| Baris 1 (putih) | 4 BILIK TIDUR, TAPI SATU (52 px) | **SETIAP BILIK TIDUR ADA** (52 px) |
| Baris 2 (kuning #FFD54A) | KHAS UNTUK KUCING! (70 px) | **BILIK AIR?? MEWAHHH!!** (62 px) |

- Font Montserrat ExtraBold, center. Animasi asal dikekalkan: baris naik daripada mask dengan blur-in, baris 2 berdenyut sekali, keluar dengan fade.
- Kedudukan sama (y 350–470, dalam kawasan langit, jauh di atas bumbung).
- Baris 2 diukur pada frame: **x 142–939 (lebar 797 px)**, termasuk semasa berdenyut. Berada dalam safe zone x 90–990 dan dalam cover 9:16 serta 3:4. Saiz baris 2 diturunkan daripada 70 kepada 62 px kerana teksnya lebih panjang; pada 70 px lebarnya akan melebihi 900 px.

## 2. Dialog "bilik air sendiri"
- **Punca:** cut asal V1 pada 3.54 s jatuh tepat sebelum suku kata terakhir "-ri". Ini disahkan melalui pitch dan formant: vokal /i/ pada 3.55–3.78 s dengan intonasi menurun. Bahagian 3.54–3.80 s yang dibuang sebelum ini sebenarnya ialah "-ri", bukan filler.
- **Pembetulan:** cut kini pada 3.785 s, iaitu titik senyap selepas "-ri". Tiada audio dibuang di situ. Presenter terus menyambung "aa, layout dia tu…" tanpa jeda, jadi sambungannya natural. Cut ini hanya menukar framing punch-in, sama seperti sebelum ini.
- **Kesan:** semua yang selepas ayat pertama bergerak **+0.26 s** secara serentak, termasuk subtitle, kad, kaunter, B-roll, label, muzik, SFX dan ending. Durasi berubah daripada 2:22.39 kepada 2:22.65.
- **Subtitle:** ayat 1 kini kekal hingga hujung "sendiri" (0:03.76); ayat 2 masuk pada 0:03.86.
- Audio asal presenter sahaja; tiada AI voice cloning.

## 3. Label empat ruang — DITAMBAH (pembetulan 2)
Salah faham sebelum ini telah dibetulkan: keempat-empat label kini **ditambah**. Senarai pengecualian dalam enjin telah dikosongkan, jadi kini ada **20 label** (16 sedia ada + 4).

| Ruang | Ukuran | Label (output) | Visual ruang dalam footage |
|---|---|---|---|
| STOR | 6’ × 5’ | 0:40.73–0:42.53 | Presenter membuka pintu bilik kecil, dan ruang stor kelihatan di balik pintu (reveal 1.2×) |
| PANTRY | 7’ × 7’ | 1:48.68–1:50.31 | Bilik kecil kosong berpintu coklat selepas Ruang Dobi (reveal 1.2×) |
| WARDROBE | 12’ × 8’ | 1:56.03–1:57.14 | Alkov wardrobe selepas Bilik Tidur Utama (sumber R 271.2–277.9). Kamera melaluinya pada 6×, jadi label dipaparkan selama ruang itu kelihatan, kira-kira 1.1 s |
| MINI OFFICE | 10’ × 10’ | 2:13.83–2:16.63 | Bilik bertingkap besar dengan kipas siling (reveal 1.2×) |

- Gaya sama dengan 16 label lain: Plus Jakarta Sans, nama putih / ukuran kuning, mask reveal, soft shadow, y 600, SFX pop yang sama. Tiada KPS.
- Wardrobe dan Walk-in Closet ialah ruang yang sama; nama WARDROBE digunakan.
- **Bilik Air 1** kekal bermula 1:59.25, iaitu selepas kamera berada di dalam bilik air (disemak frame demi frame). Label Wardrobe hilang pada 1:57.14, sebelum kamera keluar dari alkov.
- Speed ramp tidak diubah.

## 1B. Hook — pelarasan typography (pembetulan 2)
| | Sebelum | Selepas |
|---|---|---|
| Baris 1 (putih) | 52 px, lebar 100 % | **56 px (+7.7 %), lebar 106 %** |
| Baris 2 (kuning #FFD54A) | 62 px | **66 px (+6.5 %)**, tracking −0.03 em |
| Lebar keseluruhan termasuk shadow dan animasi (diukur setiap frame) | 823 px (x 129–951) | **835 px (x 124–958)** |
| Ketinggian blok termasuk shadow | 145 px (y 351–496) | **155 px (y 350–505), +7 %** |

- Baris 2 ialah baris terpanjang dan sudah berada pada had lebar. Ia diberi ketinggian tambahan (+6.5 %) tetapi tidak diregang secara horizontal. Jika diregang 103 %, lebarnya akan menjadi kira-kira 860 px, melebihi sasaran 840 px dan margin 120 px. Tracking dirapatkan sedikit supaya lebarnya kekal.
- Margin kiri/kanan termasuk shadow: 124 px / 122 px (minimum 120 px).
- Cover 9:16, 3:4 dan 4:5: hook berada sepenuhnya dalam ketiga-tiga crop (lihat `PV4_cover_*`).
- Garis panduan hanya ada dalam fail preview `PV4b` dan `PV4c`, bukan dalam video sebenar.

## 4. Tidak diubah
Speed ramp, muzik, SFX, gaya subtitle, colour grade, motion graphics lain, ukuran ruang lain, ending B (bookend luar) dan safe zone. Elemen-elemen ini hanya beranjak +0.26 s bersama dialog.

## Preview
| Fail | Kandungan |
|---|---|
| `PV1_hook_baharu.mp4` | 0:00–0:06, hook versi pertama (52 / 62 px) + dialog yang dipulihkan (rujukan) |
| `PV1_hook_baharu_zon_selamat.mp4` | Sama, dengan garis safe zone dan cover 3:4 |
| `PV2_dialog_bilik_air_sendiri.mp4` | 0:00–0:08.6, dialog "sendiri" penuh + subtitle disegerakkan |
| `PV2b_banding_sebelum_selepas.mp4` | V1 asal (terpotong), kemudian versi dipulihkan |
| `PV4_hook_typography_baharu.mp4` | Hook selepas pelarasan typography (tanpa garis) |
| `PV4b_hook_sebelum_selepas_zon_selamat.mp4` | Sebelah-menyebelah: sebelum dan selepas, dengan garis x 120 / 960, cover 3:4 (merah jambu) dan 4:5 (hijau) |
| `PV4c_hook_baharu_garis_panduan.mp4` | Hook baharu saiz penuh dengan garis panduan |
| `PV4_cover_9x16 / 3x4 / 4x5` | Cover dengan hook baharu, tanpa subtitle |
| `PV5_empat_label_tambahan.mp4` | Label STOR, PANTRY, WARDROBE (diikuti Bilik Air 1) dan MINI OFFICE |
