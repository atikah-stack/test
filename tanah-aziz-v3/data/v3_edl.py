# Tanah Aziz V3 — CADANGAN potongan bersih (julat SIMPAN dalam masa sumber). Belum disunting; untuk kelulusan papan cerita.
# Sempadan disnap ke titik tenaga terendah (10 ms, work/db10.npy) dalam ±0.15 s.
import numpy as np
KEEP = [  # (mula, tamat, teks, pilihan?)
 (0.30, 7.72, 'Kalau takut dilambung ombak, jangan berumah di tepi pantai, tapi kalau [tak] takut ..., baiklah bina rumah di pantai pula tuan puan.', 0),
 (8.70, 13.62, 'Hari ni Abe ada di tanah dekat dengan Pantai Bisikan Bayu tuan puan,', 0),
 (14.25, 15.98, 'di mana kita ada di Semerak, Tok Bali sekarang ni,', 0),
 (16.62, 22.25, 'Abe ada satu lot banglo untuk dibina rumah bersama pakej bina rumah bersama Mahligai Idaman.', 0),
 (22.65, 23.62, 'Tanahnya kat sini,', 0),
 (24.38, 26.85, 'berkeluasan 6,081 kaki persegi,', 0),
 (27.58, 33.30, 'di mana tuan puan boleh bina rumah berkeluasan bermula 1,400 kaki persegi dan ke atas.', 0),
 (33.85, 34.62, 'Design boleh custom.', 0),
 (35.02, 39.12, 'Yang best ni tuan puan, tanah ni bersebelahan dengan padang bola.', 0),
 (39.50, 42.45, 'Ni anak-anak boleh main bola tuan puan lepas ni.', 0),
 (44.62, 45.92, 'Dah akses jalan tar,', 0),
 (46.60, 47.75, 'tuan puan boleh tengok.', 0),
 (48.62, 52.20, 'Dan kalau tuan puan nak pergi ke Pantai Bisikan Bayu tu, dekat sangat tuan puan.', 0),
 (52.62, 53.80, '600 meter je tuan puan.', 0),   # akustik: tiada /s/ awal ('enam', bukan 'sembilan') -> dikekalkan
 (59.80, 60.95, 'Nanti kita tunjuk kat drone.', 0),   # klien: kekal sebagai peralihan ke dron
 (61.50, 65.10, 'Dan kalau ke jalan besar tuan puan, hanya 500 meter sahaja tuan puan.', 0),
 (66.62, 70.45, 'Dan kalau tuan puan ke kanan, akan jumpa Masjid Kuala Semerak tuan puan.', 0),
 (71.38, 75.45, 'Kalau ke kiri pulak, [arah ke Besut] tu, akan jumpalah PETRON Semerak tuan puan.', 0),
 (76.12, 78.00, 'Tanah ni memang comel tuan puan.', 0),
 (78.40, 79.30, 'Dah dikelilingi kejiranan.', 0),
 (85.50, 87.30, 'Depan ni pun dah ada rumah-rumah.', 0),   # rakaman menunjukkan rumah di seberang padang -> kekal
 (88.10, 89.55, 'Banyak kemudahan yang ada kat sini tuan puan.', 0),
 (89.75, 94.30, 'So, tuan puan tunggu apa lagi? Cepat-cepat PM Abe sekarang!', 0)]
DB = np.load('work/db10.npy')
def snap(t, r=0.15):
    i0, i1 = int((t - r) * 100), int((t + r) * 100); return (i0 + int(np.argmin(DB[i0:i1]))) / 100
def keep(opt=True):
    return [(snap(a), snap(b), x) for a, b, x, o in KEEP if opt or not o]
if __name__ == '__main__':
    for o in (True, False):
        K = keep(o); print(('Dengan' if o else 'Tanpa') + ' baris pilihan:', round(sum(b - a for a, b, _ in K), 2), 's,', len(K), 'segmen')
    for a, b, x in keep(): print(f'{a:6.2f}-{b:6.2f} ({b - a:4.2f}) dB tepi {DB[int(a*100)]:.0f}/{DB[int(b*100)]:.0f}  {x}')
