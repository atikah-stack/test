# Tanah Aziz V4.1 — penghalusan audio presenter (julat SIMPAN, masa SUMBER). V4 (v4_edl.py) dikekalkan tanpa perubahan.
# Semua titik baharu disemak pada 10 ms (db10) + analisis jalur 5 ms (rendah/tengah/tinggi): potongan hanya dalam senyap,
# atau dalam tutupan hentian bersuara (/d/ "di mana", /j/ "jalan") di mana jalur tengah & tinggi jatuh >15 dB.
KEEP = [  # (mula, tamat, teks)
 (0.15, 4.62, 'Pernah tak tuan puan terfikir nak lari daripada kawasan bandar yang jem?'),
 # DIBUANG 4.62-9.20: "lama dah duduk dekat bandar tuan puan kan, memang duduk hadap jem, hadap ke apa" (tersekat) -> terus ke "Nak cari ketenangan"
 (9.20, 10.405, 'Nak cari ketenangan,'),
 # DIBUANG 13.17-13.37 sisa "ke" (ekor ayat yang dibuang) — masuk dalam tutupan bersuara /b/ "biarlah" (13.38)
 (13.385, 16.68, 'biarlah ada waktu untuk healing, boleh pergi pantai ke apa.'),
 (18.05, 22.80, 'Jom saya realisasikan impian tuan puan tu menjadi realiti tuan puan.'),
 # DIBUANG 22.86-23.24 "Haa" (vokal 0.38 s) — masuk dalam tutupan /d/ "di" (23.245-23.295)
 (23.265, 26.88, 'Di mana kat sini saya ada satu lot banglo tuan puan di Semerak, Tok Bali.'),
 # DIBUANG 27.24-27.55 "Haa" — masuk dalam tutupan /t/ "Tok" (27.56-27.65)
 (27.60, 32.40, 'Tok Bali, di mana tanah ni tuan puan, dekat sangat je dengan Pantai Bisikan Bayu tuan puan, 600 meter je.'),
 (42.00, 47.80, 'Hanyalah 500 meter sahaja daripada jalan besar tuan puan. Jadi tanah yang saya nak tunjuk ni kat sini tuan puan,'),
 # DIBUANG 47.98-48.78 "Haaa" (jeda berisi 0.8 s, diapit senyap)
 # DIPULIHKAN 50.505-51.90 "enam ribu lapan puluh satu" — V4 tersilap membuangnya (Whisper meletakkan "kaki persekitaran" di situ)
 (49.10, 53.035, 'Tanah ni berkeluasan 6,081 kaki persegi.'),
 # DIBUANG 53.04-54.36 "tuan puan, haa" — potongan dalam tutupan /t/ selepas "persegi"
 (55.45, 58.80, 'Tuan puan boleh bina rumah di atas tanah ni dengan keluasan bermula'),
 # DIBUANG 59.16-59.31 vokal teragak-agak "aa" sebelum /s/ "seribu"
 (59.33, 64.26, '1,400 kaki persegi dan ke atas. Design tuan puan boleh custom tuan puan.'),
 # DIBUANG 66.56-66.895 sisa permulaan palsu "bermula" (suara /b/ jelas) — masuk pada /h/ "harga" (66.90)
 (66.905, 71.22, 'Harga pakej bermula RM388,000 dan ke atas tuan puan.'),
 (77.40, 82.38, 'Sebelah ni dah ada padang bola tuan puan, dan dah ada akses jalan tar tuan puan.'),
 # DIBUANG 82.39-82.76 "Haa" (diapit senyap; /k/ "keluar" bermula 82.87)
 (82.80, 87.25, 'Keluar je daripada jalan besar, ke kanan ada Masjid Kuala Semerak,'),
 (87.68, 90.40, 'ke kiri ke Besut ni ada pula Petron'),
 # DIPULIHKAN 90.93-91.28 "Semerak" — V4 tersilap membuangnya (disebut selepas jeda 0.7 s); jeda dipendekkan, tamat dalam tutupan /t/ "tuan"
 (90.88, 91.31, 'Semerak.'),
 # DIBUANG 92.06-92.57 "Haa" — masuk tepat sebelum /s/ "so" (92.605)
 # DIPULIHKAN 93.33-93.92 "tuan puan tunggu" — V4 tersilap membuangnya sebagai "dah dah"
 (92.60, 94.20, 'So apa lagi tuan puan tunggu?'),
 # DIBUANG 94.31-94.44 "dah" (gagap "dah dah") — masuk dalam tutupan /d/ "dah" kedua (94.44-94.505)
 # DIPULIHKAN 97.00-97.35 "(p)ula" — V4 memotong dalam tutupan /p/ sehingga "pula" terpotong
 (94.47, 97.375, 'Dah tu duduk kat bandar, meh kita duduk kat kawasan pantai pula.'),
 # DIBUANG 97.41-102.78 "tuan puan" + kenyataan ombak + 102.83-103.33 "Haa, so" (diapit senyap)
 (103.655, 105.75, 'Berminat boleh PM Abe sekarang!')]
def keep(): return [(a, b, x) for a, b, x in KEEP]
if __name__ == '__main__':
    import numpy as np; DB = np.load('work/db10.npy')
    print('Tempoh:', round(sum(b - a for a, b, _ in KEEP), 3), 's,', len(KEEP), 'segmen'); o = 0
    for a, b, x in KEEP:
        print(f'{o:6.2f} | {a:7.3f}-{b:7.3f} tepi dB {DB[int(a*100)]:4.0f}/{DB[min(len(DB)-1,int(b*100))]:4.0f}  {x[:60]}'); o += b - a
