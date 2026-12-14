# Aisyah – Aluminium Bubble Foil · Laporan Fasa 1 (Analisis, Cleanup & Clean Cut Preview)

Status: **MENUNGGU KELULUSAN.** Tiada creative editing atau final render dibuat.
Fail asal tidak diubah (salinan baca sahaja, SHA-256 `aa236b13…a0c4`).

---

## A. Analisis Video Original

| Perkara | Nilai |
|---|---|
| Fail | `copy_9CBC5785-B76E-4EAE-B380-FD14A4EB8227.mov` (114.3 MB) |
| Resolusi / nisbah | 1080 × 1920, 9:16 (potret, tiada tag putaran) |
| Frame rate | 25 fps (1940 bingkai). Masa bingkai sedikit tidak sekata, purata 24.99 fps; bingkai akhir pada 77.592 s |
| Codec video | HEVC (H.265) Main, 8-bit yuv420p, BT.709, ~11.7 Mbps |
| Codec audio | AAC-LC 44.1 kHz, stereo (sebenarnya dwi-mono: L = R), ~104 kbps |
| Durasi sebenar | 77.63 s (01:17.6) |
| Sumber eksport | Telah di-encode semula oleh aplikasi (tag CapCut/Dreamina), bukan fail kamera asli |
| Keadaan audio | Bersih tetapi perlahan: −27.3 LUFS, puncak −11.4 dBFS. Hingar latar −62 dBFS (dengung frekuensi rendah ringan), SNR ~36 dB. Tiada klip/herot. Sedikit gema ruang bumbung |
| Keadaan visual | Satu take handheld di ruang bumbung (rangka keluli, tangki air). 0–8 s: close-up foil dan kamera swing ke Aisyah (goyang). 8–67 s: Aisyah bercakap ke kamera, stabil. 69–72 s: pan pantas ke atas ke foil (demo). 72–77 s: close-up foil siap dipasang. Tiada freeze, tiada skrin hitam. Pencahayaan malap tetapi konsisten |

---

## B. Penyelarasan Transkrip (CapCut vs Audio Sebenar)

Kaedah semakan:
- Whisper large-v3 dijalankan beberapa kali dengan tetapan berbeza (bahasa ms/id, prompt dialek Kelantan).
- Setiap "pulau" percakapan antara jeda ditranskrip secara berasingan.
- Masa IN/OUT diambil daripada envelope tenaga audio (resolusi 10 ms), bukan daripada cap masa CapCut.
- Tanda **[ ]** bermaksud perkataan masih tidak pasti. Semua sumber tidak sepakat, jadi sila sahkan dengan pendengaran anda.

| # | CapCut | Raw IN–OUT (s) | Transkrip CapCut | Transkrip disahkan (audio) | Filler / jeda dikesan | Cadangan | Sebab |
|---|---|---|---|---|---|---|---|
| – | – | 0.00–0.65 | – | (senyap) | dead air 0.65 s | **REMOVE** 0.00–0.48 | Kosong sebelum Aisyah bercakap |
| 1 | 00:01 | 0.65–2.75 | Aa ni tengok ni, apa dia ni? Aluminium... | Haa ni, tengok ni, gapo dio ni? | "Haa" pembuka | KEEP | "Haa" membantu nada semula jadi. CapCut menukar "gapo dio" kepada BM baku |
| 2 | 00:05 | 3.06–5.65 | Bubble foil tuan puan. | Aluminium Bubble Foil, tuan-puan. | – | KEEP | CapCut memecah nama produk kepada dua baris |
| – | | 5.65–6.61 | | | jeda 0.96 s | KEEP | Kamera sedang swing; memotong jeda ini menyebabkan swing kamera melompat |
| 3 | 00:07 | 6.61–8.65 | Hok mana-mana nak bina rumah. | Hok mano-mano nak bina rumah, | – | KEEP | |
| 4 | 00:10 | 9.24–10.87 | Takde siap lagi tu. | takde siap lagi tu, | jeda 0.59 s sebelum | KEEP | Satu larian Whisper mendengar "tak dah siap"; maksud sama |
| 5 | 00:12 | 11.46–12.31 | Belum terlambat eh. | belum terlambat eh. | jeda 0.59 s sebelum | KEEP | |
| – | | 12.31–13.14 | | | jeda 0.83 s | **TRIM** → 0.39 s | Dead air |
| 6 | 00:13 | 13.14–15.36 | Tips bina rumah hok taknak rasa panas. | Tips bina rumah hok tak [nak / sir] rasa panas. | – | KEEP | Whisper mendengar "tak seru-seru panah", iaitu "tok sir" (Kelantan: tak mahu). Maksud sama dengan CapCut |
| 7 | 00:17–00:20 | 15.87–22.17 | Kalau kita ikat bata pakai dinding. Aa pakai bata merah tu satu dah aa untuk dinding. | Kalau kita ikat bata pakai dinding, aa pakai bata merah tu, [sodoh] aa untuk dinding. | "aa" ×2, ayat diulang ("pakai dinding" → "pakai bata merah") | **REMOVE** | Ayat tersangkut. Isi bata merah diulang dengan lebih jelas pada #16, yang kini menjadi hook. "[sodoh]" tidak dapat disahkan (CapCut: "satu dah") |
| 8 | 00:23 | 22.66–25.48 | Atap ni pun aa dia membuatkan macam panas juga rumah. | Atap ni pun, dio membuatkan macam panas jugak rumah. | "aa" sangat pendek | KEEP | "aa" terlalu rapat dengan perkataan lain; memotongnya akan memotong suku kata |
| 9 | 00:26 | 25.95–28.19 | Boleh letak hak ni aa kalau ada bajet. | Boleh letak [hok ni], aa kalau ada bajet, | "aa" | KEEP | Jeda semula jadi. Whisper: "gun ni / goni"; CapCut: "hak ni" (= benda ni) |
| 10 | 00:29–00:31 | 28.77–31.76 | Boleh pasanglah ke seluruh ruang. Tengok ni, alik ni penuh ada. | boleh pasang lah ke seluruh [area / ruang], tengok ni, alik ni penuh doh. | jeda 0.58 s sebelum | KEEP | "Alik ni" = sebelah ni (Kelantan). Whisper konsisten mendengar perkataan 2 suku kata bermula vokal ("airway", "hairwear"), jadi kemungkinan "area" |
| 11 | 00:33 | 32.39–33.24 | Ha ni jadinya. | Haa ni jadinya, | "Haa" | KEEP | Penyambung semula jadi |
| 12 | 00:34 | 33.77–36.99 | Panas daripada luar tu dia boleh pantulkan balik. | panas daripada luar tu, dio boleh pantul ke balik. | – | KEEP | Isi utama: fungsi foil |
| 13 | 00:38 | 37.34–39.60 | Ha sedikit sebanyak boleh kurangkan panas. | Sedikit sebanyak boleh kurangkan panas | – | KEEP | |
| 14 | 00:41 | 40.15–42.36 | Dalam rumah tuan puan melalui... | dale rumah tuan-puan, melalui... | – | KEEP | |
| – | | 42.36–43.47 | | | jeda tersangkut 1.11 s | **TRIM** → 0.35 s | Dead air di tengah ayat |
| 15 | 00:44 | 43.47–43.95 | Bumbung. | bumbung. | – | KEEP | |
| 16 | 00:44–00:47 | 44.02–49.08 | Ha dinding kita boleh pasal bata merah. Tapi ramai hok tak tahu adalah melalui atap. | Ha, dinding kita boleh pasang bata merah, tapi ramai orang tak tahu, adalah melalui atap. | "Ha" | **KEEP – dipindah ke depan (HOOK)** | Ayat paling kuat untuk hook (lihat bahagian E). Whisper mendengar "ramai orang" dalam semua larian; CapCut: "ramai hok" |
| 17 | 00:50 | 49.74–51.81 | Ha iaitu dengan pasangnya benda ni. | Ha, iaitu dengan pasangnya [hok ni / benda ni]. | "Ha" | **REMOVE** | Pengulangan. Tiada konteks selepas #16 dipindah |
| 18 | 00:53–00:56 | 52.37–57.85 | Jadi berapa ringgit? Cermuk mana untuk rumah keluarga. Cermuk mana ha tu kena kira-kira dulu. | Jadi berapa [ringgit], [cemuk] mano untuk rumah, [keluasa] [cemuk] mano, ha tu kena kira-kira dulu. | "ha" | **REMOVE** (pilihan: boleh dikembalikan) | Kos tiada dalam senarai isi utama. Beberapa perkataan tidak dapat disahkan; saya tidak mahu meneka |
| 19 | 00:59 | 57.95–58.52 | Tapi | tapi | – | REMOVE | Kata hubung kepada #18 yang dibuang |
| 20 | 00:59 | 58.95–61.83 | Tapi pasal sekali dah time aa time buat rumah. | Pasang sekali dah, ~~time aa~~ time buat rumah, | **pengulangan "time aa time"** | **TRIM** 60.03–60.99 | Pengulangan tersangkut dibuang. Hasilnya "pasang sekali dah, time buat rumah" |
| 21 | 01:03 | 62.47–65.20 | Insya-Allah boleh kurangkan panas rumah tu. | insyaAllah boleh kurangkan panas, rumah tuan-puan. | jeda 0.64 s sebelum | KEEP | |
| 22 | 01:05 | 65.30–67.12 | Hangpa ni tips deh, ha siapa nak buat rumah. | Ni tips deh. Sapo nak buat rumah, | – | KEEP | "Hangpa" dalam CapCut ialah hujung "tuan-puan". "Sapo" (Kelantan) = siapa |
| 23 | 01:08 | 67.63–68.82 | Jangan tinggal pasal benda ni, | jangan tinggal pasal benda ni. | – | KEEP | Nasihat utama |
| 24 | 01:08 | 69.29–69.69 | tunjuk sikit. | Tunjuk sikit. | – | KEEP | Kamera mula pan ke foil |
| – | | 69.69–70.57, 71.30–72.03 | | | jeda 0.88 s dan 0.73 s | KEEP | Kamera sedang pan; visual demo tidak dikorbankan |
| 25 | 01:11 | 70.57–76.50 | Ha ni comel complete kita pasal sebelum pasal atap deh. | Haa ni, comel, komplit. Kita pasang sebelum pasang atap deh. | "Haa" | KEEP | Demonstrasi pemasangan sebenar |
| 26 | 01:17 | 76.92–77.60 | Okey beres. | Okey, beres. | – | **REMOVE** | Sisa akhir take (outtake) |

**Perkataan yang masih perlu anda sahkan:** [sir] (#6, kekal), [sodoh] (#7, dibuang), [hok ni] (#9), [area / ruang] (#10), [cemuk / keluasa / ringgit] (#18, dibuang).

---

## C. Senarai Bahagian Dibuang

| Source mula–tamat (s) | Bahagian dibuang | Sebab | Dijimatkan | Risiko jump cut |
|---|---|---|---|---|
| 0.000–0.480 | Dead air awal | Kosong | 0.48 s | Tiada |
| 12.525–12.965 | Sebahagian jeda 0.83 s | Dead air | 0.44 s | Rendah (beza bingkai kecil) |
| 15.565–22.490 | "Kalau kita ikat bata pakai dinding, aa pakai bata merah tu, [sodoh] aa untuk dinding." | Ayat tersangkut, 2× "aa", isi diulang dalam hook | 6.93 s | **Sederhana**: posisi tangan berubah (output 00:19.88) |
| 42.570–43.338 | Jeda tersangkut sebelum "bumbung" | Dead air 1.11 s | 0.77 s | **Sederhana**: kepala berpaling (output 00:39.96) |
| 49.218–58.905 | "Ha, iaitu dengan pasangnya benda ni. Jadi berapa ringgit… kena kira-kira dulu. Tapi" | Pengulangan, isi kos tidak jelas | 9.69 s | **Ketara**: tangan dari atas ke tengah (output 00:40.60) |
| 60.025–60.985 | "time aa" | Pengulangan tersangkut | 0.96 s | **Sederhana**: tangan berubah (output 00:41.72) |
| 76.705–77.632 | "Okey, beres." dan ekor | Outtake | 0.93 s | Tiada (penghujung) |
| 43.978–49.218 | (bukan dibuang) | Dipindah ke depan sebagai hook | – | Tukar syot ke close-up foil (disengajakan) |

**Durasi:** 77.63 s → **57.44 s** (jimat 20.2 s, −26%).

---

## D. Transkrip Selepas Cleanup (susunan dicadangkan)

> **[HOOK]** Ha, dinding kita boleh pasang bata merah, tapi ramai orang tak tahu, adalah melalui atap.
>
> **[INTRO]** Haa ni, tengok ni, gapo dio ni? Aluminium Bubble Foil, tuan-puan. Hok mano-mano nak bina rumah, takde siap lagi tu, belum terlambat eh.
>
> **[MASALAH]** Tips bina rumah hok tak [nak] rasa panas. Atap ni pun, dio membuatkan macam panas jugak rumah.
>
> **[PENYELESAIAN]** Boleh letak [hok ni], aa kalau ada bajet, boleh pasang lah ke seluruh [area], tengok ni, alik ni penuh doh.
>
> **[FUNGSI]** Haa ni jadinya, panas daripada luar tu, dio boleh pantul ke balik. Sedikit sebanyak boleh kurangkan panas dale rumah tuan-puan, melalui… bumbung.
>
> **[NASIHAT]** Pasang sekali dah, time buat rumah, insyaAllah boleh kurangkan panas, rumah tuan-puan. Ni tips deh. Sapo nak buat rumah, jangan tinggal pasal benda ni.
>
> **[DEMO]** Tunjuk sikit. Haa ni, comel, komplit. Kita pasang sebelum pasang atap deh.

Semua isi utama dalam brief kekal: pengenalan foil, masalah haba, bata merah, haba melalui bumbung, fungsi pantulan, demonstrasi pemasangan dan nasihat kepada yang bakal membina rumah.

| | Original | Selepas cleanup |
|---|---|---|
| Durasi | 77.63 s | 57.44 s |

---

## E. Cadangan Opening Hook

| Pilihan | Source | Dialog | Penilaian |
|---|---|---|---|
| **1 (DIPILIH dalam preview)** | 43.98–49.22 | "Ha, dinding kita boleh pasang bata merah, tapi ramai orang tak tahu, adalah melalui atap." | **Paling kuat untuk retention.** Ia membuka dengan fakta yang ramai tidak tahu, jadi penonton terus tertanya "melalui atap macam mana?". Jawapannya muncul serta-merta apabila video bertukar ke close-up foil ("gapo dio ni?"). Wajah Aisyah dalam syot stabil pada saat pertama |
| 2 | 0.48–5.84 | "Haa ni, tengok ni, gapo dio ni? Aluminium Bubble Foil, tuan-puan." | Susunan asal. Produk kelihatan dari bingkai pertama, tetapi nama produk kurang bermakna kepada penonton umum, dan saat pertama ialah swing kamera yang goyang |
| 3 | 65.30–68.82 | "Ni tips deh. Sapo nak buat rumah, jangan tinggal pasal benda ni." | Menyasarkan audiens tepat (yang bakal membina rumah) dan nadanya mendesak, tetapi "benda ni" belum dijelaskan pada saat pertama |

---

## F. Editing Decision List (EDL)

25 fps. Masa sumber ialah PTS bingkai sebenar. Masa output ialah jumlah bingkai × 0.04 s.

| # | Source IN | Source OUT | Output | Dialog | Catatan |
|---|---|---|---|---|---|
| 1 HOOK | 00:43.978 | 00:49.218 | 00:00.00–00:05.24 | Ha, dinding kita boleh pasang bata merah, tapi ramai orang tak tahu, adalah melalui atap. | Dipindah dari 00:44. Masuk pada dip −61 dB selepas "bumbung" |
| 2 INTRO | 00:00.480 | 00:12.520 | 00:05.24–00:17.28 | Haa ni, tengok ni, gapo dio ni? Aluminium Bubble Foil, tuan-puan. Hok mano-mano nak bina rumah, takde siap lagi tu, belum terlambat eh. | Tukar syot ke close-up foil. Jeda semasa swing kamera dikekalkan |
| 3 TIPS | 00:12.965 | 00:15.565 | 00:17.28–00:19.88 | Tips bina rumah hok tak [nak] rasa panas. | Jeda 0.83 s → 0.39 s |
| 4 ATAP+FOIL | 00:22.490 | 00:42.570 | 00:19.88–00:39.96 | Atap ni pun … melalui… | Ayat bata merah pertama dibuang. **Cadang B-roll/punch-in pada 00:19.88** |
| 5 BUMBUNG | 00:43.338 | 00:43.978 | 00:39.96–00:40.60 | …bumbung. | Jeda 1.11 s → 0.35 s. **Cadang B-roll foil pada 00:39.96** |
| 6 NASIHAT-1 | 00:58.905 | 01:00.025 | 00:40.60–00:41.72 | Pasang sekali dah, | Bahagian kos dibuang. **Lompatan paling ketara; cadang B-roll pada 00:40.60** |
| 7 NASIHAT-2 + DEMO | 01:00.985 | 01:16.705 | 00:41.72–00:57.44 | time buat rumah … Kita pasang sebelum pasang atap deh. | "time aa" dibuang. **Cadang B-roll/punch-in pada 00:41.72.** Demo pan ke foil dikekalkan penuh |

---

## G. Clean Cut Preview

**Fail:** `aisyah-clean-cut-preview.mp4`

**Spesifikasi**

| Perkara | Nilai |
|---|---|
| Resolusi / nisbah | 1080 × 1920, 9:16, sama seperti asal |
| Kadar bingkai | 25 fps, sama seperti asal |
| Video | H.264 High, CRF 14 (~20 Mbps) |
| Audio | AAC 256 kbps, 48 kHz |
| Tempoh | 57.44 s |

Tiada teks, subtitle, muzik, SFX, grafik, grading, intro/outro atau logo.

**Pembersihan audio**

Suara asal Aisyah dikekalkan sepenuhnya. Tiada AI voice, dan tiada perubahan kelajuan selain pelarasan 0.04% untuk sync. Rantaian yang digunakan:

1. High-pass 80 Hz untuk membuang dengung rendah.
2. Pengurangan hingar FFT ringan (8 dB sahaja, supaya suara tidak jadi robotik).
3. −2 dB pada 220 Hz untuk mengurangkan bunyi "kotak" ruang bumbung.
4. +2 dB pada 3.2 kHz untuk kejelasan.
5. Kompresor lembut 2.2:1.
6. "Bumbung" dan "pasang sekali" diturunkan 2.5–3 dB. Kedua-duanya 6–7 dB lebih kuat dalam rakaman asal.
7. Gain tetap ke −14 LUFS, dengan limiter puncak.
8. Fade 12–15 ms pada setiap potongan supaya tiada bunyi klik.

**QC (semua lulus)**
- Tiada ralat semasa video dibuka. Tiada bingkai berkelip, freeze atau skrin hitam.
- **Lip-sync:** 63 ukuran, maksimum ±9.5 ms, purata −1.8 ms. Ini kurang daripada ¼ bingkai.
  - Pengurang hingar asalnya menambah 25 ms latensi; ia dikesan dan dikompensasi.
  - Drift masa bingkai sumber (24.99 fps) juga dikesan dan dibetulkan.
- **Kenyaringan:** −14.0 LUFS, puncak −1.9 dBFS, LRA 4.0.
- **Aras suara:** setiap bahagian berada dalam julat −11.3 hingga −13.3 dBFS.
- **Hingar:** SNR naik daripada 35.6 dB kepada 37.5 dB. Peningkatan ini sengaja kecil kerana rakaman asal memang bersih.
- **Tiada perkataan terpotong:** preview ditranskrip semula dan setiap ayat utuh di semua titik potongan.
- **Imej semakan potongan:** `semakan-potongan.jpg`.

**Untuk fasa seterusnya (selepas kelulusan)**

Empat potongan dalam take tunggal ini menunjukkan perubahan posisi tangan atau kepala: 00:19.88, 00:39.96, 00:40.60 dan 00:41.72. Cadangan saya ialah menutupnya dengan B-roll foil daripada take ini sendiri (00:00–00:03 atau 01:12–01:16), atau footage pemasangan lain yang anda ada. Pilihan lain ialah punch-in ringan.
