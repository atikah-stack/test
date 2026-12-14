# AISYAH – ALUMINIUM BUBBLE FOIL · Laporan QC Final (Arah A2)

Status: **FINAL**, dirender selepas kelulusan "APPROVED — DIRECTION A2".
Asas render: pratonton Fasa 2B, A2 (`renders/fasa2b/A2-PENUH-master-pratonton.mp4`).

## 1. Fail serahan (`renders/final/`)

| # | Fail | Keterangan |
|---|------|-----------|
| 1 | `aisyah-bubble-foil-FINAL-1080x1920-25fps.mp4` | Video final (177.9 MB) |
| 2 | `cover-9x16-1080x1920.png/.jpg` | Cover 9:16 |
| 2 | `cover-4x5-1080x1350.png/.jpg` | Cover 4:5 (crop y = 285) |
| 2 | `cover-1x1-1080x1080.png/.jpg` | Cover 1:1 (crop y = 420) |
| 3 | `aisyah-bubble-foil-final.srt` | Sari kata, 22 cue, UTF-8 |
| 4 | `LAPORAN-FINAL.md` | Laporan ini |

Cover diambil pada 1.6 s tanpa sari kata: hook dua baris di atas kepala, Aisyah di tengah, dan rangka bumbung kelihatan. Hook kekal dalam zon selamat untuk ketiga-tiga nisbah.

## 2. Spesifikasi teknikal: diminta vs diukur (ffprobe/ffmpeg)

| Perkara | Diminta | Diukur | Status |
|---|---|---|---|
| Resolusi | 1080×1920 (9:16) | 1080×1920 | ✅ |
| Kadar bingkai | 25 fps | 25/1, 1436 bingkai | ✅ |
| Durasi | 57.44 s | 57.440 s (video dan audio) | ✅ |
| Codec video | H.264 High Profile | h264 High, Level 4.0, yuv420p, BT.709 | ✅ |
| Kualiti | CRF 14 | CRF 14, purata ≈ 24.5 Mbps | ✅ |
| Audio | AAC 256 kbps 48 kHz | AAC-LC, 48 kHz stereo, aliran master 256k (purata diukur ≈ 240 kbps) | ✅ * |
| Kenyaringan | – | −14.0 LUFS, LRA 4.0 LU, puncak −1.9 dBFS | ✅ |
| Nyahkod penuh | – | Tiada ralat | ✅ |
| Bingkai hitam | – | 0 | ✅ |
| faststart | – | Ya (moov di hadapan) | ✅ |

\* Aliran audio ialah aliran AAC asal master yang disalin bit demi bit (stream copy). Ia dienkod pada 256 kbps semasa Fasa 1. Pengekod AAC menggunakan kadar bit berubah, jadi purata yang dilaporkan ≈ 240 kbps. Kami tidak mengenkodnya semula ke 256k kerana itu akan menambah satu generasi pemampatan tanpa sebarang faedah. MD5 aliran audio final adalah **sama** dengan master.

## 3. Kreatif: tiada perubahan berbanding A2 yang diluluskan

- Hook "NAK RUMAH SEJUK? / JANGAN SKIP BENDA NI!" di atas kepala, di tengah, dalam zon selamat, dengan animasi slide-up berperingkat dan push-in ringan.
- Product reveal IMG_6991 dengan tipografi metalik dan sweep halus.
- Semua B-roll (6991–6994) dan masa pertukaran tidak berubah.
- AR tracking setempat: genting, kekuda dan foil pada 20–25 s; foil dan genting pada 52–56 s.
- Hero 2.5D: animasi pantulan haba, label "ILUSTRASI TEKNIKAL · TIDAK MENGIKUT SKALA", dan tiada dakwaan "100%" atau "dijamin".
- Kad peringatan dan kad senarai semak dikekalkan.
- Audio asal Aisyah sahaja, tanpa BGM dan tanpa SFX.

Satu-satunya perubahan visual ialah **teks sari kata** (seksyen 4). Untuk itu, perkataan "tuan-puan" dikunci supaya tidak terpecah ke dua baris (sebelum ini 39.09 s terpapar "tuan- / puan").

## 4. Sari kata: Bahasa Melayu standard, maksud dikekalkan

Masa setiap cue tidak berubah: ia mengikut cap masa perkataan whisper large-v3.

| # | Masa | Ucapan asal (dialek) | Sari kata final |
|---|---|---|---|
| 1 | 0.07–2.39 | Haa, dinding kita boleh pasang bata merah, | Dinding rumah kita boleh pasang bata merah, |
| 2 | 2.39–5.24 | tapi ramai orang tak tahu, adalah melalui atap. | tapi ramai tak tahu, panas juga masuk melalui **atap**. ¹ |
| 3 | 5.60–7.55 | Haa ni, tengok ni, gapo dio ni? | Haa, tengok ni. Apa benda ni? |
| 4 | 7.55–10.50 | Aluminium Bubble Foil, tuan-puan. | **Aluminium Bubble Foil**, tuan-puan. |
| 5 | 11.32–13.34 | Hok mano-mano nak bina rumah, | Sesiapa yang nak bina rumah, |
| 6 | 14.00–17.20 | takde siap lagi tu, belum terlambat eh. | dan rumah belum siap lagi, belum terlambat. |
| 7 | 17.40–19.80 | Tips bina rumah hok tok sir rasa panas. | Tips bina rumah supaya tak rasa **panas**. |
| 8 | 20.04–22.93 | Atap ni pun, dio membuatkan macam panas jugak rumah. | Atap ini pun membuatkan rumah rasa **panas**. |
| 9 | 22.93–25.52 | Boleh letak hok ni, aa kalau ada bajet, | Boleh pasang yang ini, kalau ada bajet, |
| 10 | 25.52–27.45 | boleh pasang lah ke seluruh area, | boleh pasang di seluruh kawasan. |
| 11 | 27.45–29.40 | tengok ni, alik ni penuh doh. | Tengok ni, sebelah sini dah penuh. |
| 12 | 29.83–32.61 | Haa ni jadinya, panas daripada luar tu, | Jadinya, **panas** dari luar itu |
| 13 | 32.61–34.50 | dio boleh pantul ke balik. | boleh **dipantulkan semula**. |
| 14 | 34.74–37.63 | Sedikit sebanyak boleh kurangkan panas | Sedikit sebanyak boleh **kurangkan panas** |
| 15 | 37.63–40.55 | dale rumah tuan-puan, melalui bumbung. | dalam rumah tuan-puan melalui bumbung. |
| 16 | 40.64–42.59 | Pasang sekali dah, time buat rumah, | **Pasang** sekali semasa bina rumah, |
| 17 | 42.59–45.75 | insyaAllah boleh kurangkan panas, rumah tuan-puan. | insyaAllah boleh kurangkan panas rumah tuan-puan. |
| 18 | 45.80–46.60 | Ni tips deh. | Ini tips ya. |
| 19 | 46.70–49.70 | Sapo nak buat rumah, jangan tinggal pasal benda ni. | Sesiapa yang nak bina rumah, jangan lupa benda ini. |
| 20 | 49.98–50.60 | Tunjuk sikit. | Tunjuk sikit. |
| 21 | 51.26–53.94 | Haa ni, comel, komplit. | Haa, ini dia. Kemas dan lengkap. ² |
| 22 | 53.94–57.40 | Kita pasang sebelum pasang atap dah. | Kita pasang **sebelum atap dipasang**. |

Nota penjelasan:
- ¹ Cue 2: dalam ucapan asal, subjek "panas" tersirat ("…adalah melalui atap"). Perkataan "panas juga masuk" ditambah untuk menjelaskan subjek itu. Maksudnya sama.
- ² Cue 21: "comel, komplit" dalam konteks ini bermaksud pemasangan yang kemas dan lengkap.
- Cue 7: "tok sir" (Kelantan) = "tak rasa". Ayat ini disahkan dengan tiga larian whisper semasa Fasa 2B.
- Kata kunci emas (**tebal** dalam jadual di atas) dikekalkan pada perkataan yang sama seperti dalam A2. Fail SRT tidak mengandungi tag gaya.

Semakan susun atur (contact sheet): semua 22 cue paling banyak dua baris. Tiada cue bertindih dengan label AR, kad atau hook. Nama produk sentiasa dalam satu baris.

## 5. Pemeliharaan fail

- Master `assets/video/master.mp4` = `renders/aisyah-clean-cut-preview.mp4`, SHA-256 `816dcd59acd13728…`, tidak berubah.
- `renders/fasa2/` dan `renders/fasa2b/` (22 fail) dikekalkan tanpa perubahan.
- Semua output final ditulis ke folder baharu `renders/final/`. Tiada fail lama ditulis ganti.

## 6. Arahan render

```
python3 build.py                                   # jana index.html (A2 + sari kata BM standard)
npx -y hyperframes@0.9.6 check                     # lulus, kontras 16/16
npx -y hyperframes@0.9.6 render --sdr -f 25 --crf 14 --no-best-effort -o renders/final/hf-video-crf14.mp4
ffmpeg -i renders/final/hf-video-crf14.mp4 -i assets/video/master.mp4 \
       -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart \
       renders/final/aisyah-bubble-foil-FINAL-1080x1920-25fps.mp4
# Cover: NOSUB=1 python3 build.py → snapshot --at 1.6 → crop 4:5 (y285) / 1:1 (y420)
```
