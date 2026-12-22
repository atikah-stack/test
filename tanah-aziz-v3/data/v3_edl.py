# Tanah Aziz V3.1 — potongan bersih AKHIR (julat SIMPAN, masa sumber).
# Setiap sempadan diletak di dalam jeda senyap sebenar (<-45 dB, 10 ms, work/db10.npy) dengan pemegang audio,
# disahkan dengan peta frikatif /s/ (tiada snap automatik; V3 asal memotong hujung "pula tuan puan", "ber-", "atas", "bola").
# "Haa" yang bercantum tanpa jeda dengan perkataan seterusnya DIKEKALKAN (membuangnya akan memotong suku kata).
KEEP = [  # (mula, tamat, teks)
 (0.30, 8.18, 'Kalau takut dilambung ombak, jangan berumah di pantai, tapi kalau takut hadap jem, baiklah bina rumah di pantai pula tuan puan.'),
 (8.32, 22.36, 'Haa, hari ni Abe ada di tanah dekat dengan Pantai Bisikan Bayu tuan puan, di mana kita ada di Semerak, Tok Bali sekarang ni, '
               'di mana Abe ada satu lot banglo untuk dibina rumah bersama pakej bina rumah bersama Mahligai Idaman.'),
 (22.62, 23.81, 'Tanahnya kat sini,'),                                   # buang "tuan puan" (23.83-24.50)
 (24.76, 33.68, 'berkeluasan 6,081 kaki persegi tuan puan, di mana tuan puan boleh bina rumah berkeluasan bermula 1,400 kaki persegi dan ke atas.'),
 (33.82, 34.90, 'Design boleh custom.'),                                 # jeda 0.37 s dipendekkan
 (35.05, 39.42, 'Yang best ni tuan puan, tanah ni bersebelahan dengan padang bola.'),
 (39.84, 42.62, 'Haa, ni anak-anak boleh main bola tuan puan lepas ni.'),  # buang "hot base ni juga dah ada" (42.95-44.38)
 (44.95, 46.33, 'Dah akses jalan tar,'),                                 # buang "tuan puan" berganda (46.39-46.75)
 (46.77, 47.93, 'tuan puan boleh tengok.'),
 (48.33, 54.14, 'Haa, dan kalau tuan puan nak pergi ke Pantai Bisikan Bayu tu, dekat sangat tuan puan. 600 meter je tuan puan.'),
 (59.95, 61.22, 'Nanti kita tunjuk kat drone nanti.'),                   # buang ulangan "Sini tuan puan. Haa, tu. Pantai ... kat sini"
 (61.45, 65.38, 'Dan kalau ke jalan besar tuan puan, hanya 500 meter sahaja tuan puan.'),  # buang "Haa, kat sini tu"
 (66.59, 70.92, 'Dan kalau tuan puan ke kanan, akan jumpa Masjid Kuala Semerak tuan puan.'),
 (71.36, 75.84, 'Kalau ke kiri pulak, menghala ke Besut tu, akan jumpalah PETRON Semerak tuan puan.'),
 (76.20, 78.55, 'Tanah ni memang comel tuan puan.'),
 (78.74, 79.972, 'Dah dikelilingi kejiranan.'),                          # buang ulangan kejiranan (79.49-85.56)
 (85.65, 87.40, 'Depan ni pun dah ada rumah-rumah.'),
 (88.06, 90.60, 'Banyak kemudahan yang ada kat sini tuan puan. So, tuan puan'),
 (90.98, 91.98, 'tunggu apa lagi?'),                                     # jeda 0.49 s dipendekkan
 (92.70, 94.75, 'Cepat-cepat PM Abe sekarang!')]                         # jeda 0.81 s dipendekkan
def keep(opt=True): return [(a, b, x) for a, b, x in KEEP]
if __name__ == '__main__':
    import numpy as np; DB = np.load('work/db10.npy')
    print('Tempoh:', round(sum(b - a for a, b, _ in KEEP), 2), 's,', len(KEEP), 'segmen')
    for a, b, x in KEEP: print(f'{a:6.2f}-{b:6.2f} tepi dB {DB[int(a*100)]:4.0f}/{DB[min(len(DB)-1,int(b*100))]:4.0f}  {x[:60]}')
