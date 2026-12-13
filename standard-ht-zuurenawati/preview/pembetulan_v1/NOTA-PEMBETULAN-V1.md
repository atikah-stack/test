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

## 3. Label empat ruang
- Dalam V1 final, **Stor, Pantry dan Mini Office memang sudah tiada label nama dan ukuran**. Ketiga-tiganya bertanda keyakinan rendah dan tidak dipaparkan.
- **Wardrobe tiada dalam senarai 21 ruang V1**, jadi tiada label wardrobe pernah dipaparkan. Laluan wardrobe (antara Bilik Tidur Utama dan Bilik Air 1) juga tiada label.
- Untuk mengunci keputusan ini, keempat-empat nama ditambah dalam senarai "tiada label" dalam enjin.
- Footage keempat-empat ruang kekal. Label 16 ruang lain tidak berubah.

## 4. Tidak diubah
Speed ramp, muzik, SFX, gaya subtitle, colour grade, motion graphics lain, ukuran ruang lain, ending B (bookend luar) dan safe zone. Elemen-elemen ini hanya beranjak +0.26 s bersama dialog.

## Preview
| Fail | Kandungan |
|---|---|
| `PV1_hook_baharu.mp4` | 0:00–0:06, hook baharu + dialog yang dipulihkan (muzik A) |
| `PV1_hook_baharu_zon_selamat.mp4` | Sama, dengan garis safe zone dan cover 3:4 |
| `PV1_cover_9x16_1080x1920.jpg`, `PV1_cover_3x4_1080x1440.jpg` | Cover dengan hook baharu, tanpa subtitle |
| `PV2_dialog_bilik_air_sendiri.mp4` | 0:00–0:08.6, dialog "sendiri" penuh + subtitle disegerakkan |
| `PV2b_banding_sebelum_selepas.mp4` | V1 asal (terpotong), kemudian versi dipulihkan |
| `PV3_empat_ruang_tanpa_label.mp4` | Stor, Pantry, laluan wardrobe dan Mini Office, tanpa label |
