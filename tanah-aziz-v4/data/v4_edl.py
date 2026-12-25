# Tanah Aziz V4 — potongan bersih (julat SIMPAN, masa SUMBER raw-presenter-v4.mov).
# Sempadan diletak dalam jeda sebenar (work/db10.npy, 10 ms) atau tutupan konsonan, disemak dengan peta frikatif /s/ (work/fric.npy).
# Nota pendengaran Whisper (dialek Kelantan): "hot jam"=hok jem (yang jem), "patah"=pantai, "1981"=6,081 (V3: tiada /s/ awal),
# "1000 peratus"=1,400 (seribu empat ratus), "900"=600 (tiada /s/ "sembilan"; sama seperti V3), "SS Jalan Star"=jalan tar,
# "besuk"=Besut, "punggu"=tunggu, "pingin abis"=PM Abe, "dikelapi"=dikelilingi.
KEEP = [  # (mula, tamat, teks sari kata)
 (0.15, 4.62, 'Pernah tak tuan puan terfikir nak lari daripada kawasan bandar yang jem?'),
 (6.34, 8.235, 'Memang duduk hadap jem.'),                      # buang "lama dah duduk dekat bandar tuan puan kan" (ulangan)
 (9.20, 10.405, 'Nak cari ketenangan,'),                         # buang "hadap ke apa" + "kalau nak carilah tanah dekat ni, pantai ke apa ke"
 (13.13, 16.68, 'biarlah ada waktu untuk healing, boleh pergi pantai ke apa.'),
 (18.05, 26.88, 'Jom saya realisasikan impian tuan puan tu menjadi realiti tuan puan. '   # buang "tak apa tuan puan"
                'Haa, di mana kat sini saya ada satu lot banglo tuan puan di Semerak, Tok Bali.'),
 (27.14, 32.40, 'Di mana tanah ni tuan puan, dekat sangat je dengan Pantai Bisikan Bayu tuan puan, 600 meter je.'),
 # buang ulangan "daripada Pantai Bisikan Bayu tu kat sini ... 600 meter sahaja dan tak jauh pun daripada jalan besar tuan puan"
 (42.00, 50.505, 'Hanyalah 500 meter sahaja daripada jalan besar tuan puan. Jadi tanah yang saya nak tunjuk ni kat sini tuan puan, '
                 'haa tanah ni berkeluasan 6,081'),
 (51.90, 54.45, 'kaki persegi tuan puan. Haa,'),                # buang sebutan tersalah "kaki persekitaran"
 (55.45, 58.80, 'boleh bina rumah di atas tanah ni dengan keluasan bermula'),  # senyap 1.1 s dibuang
 (59.05, 64.26, '1,400 kaki persegi dan ke atas. Design tuan puan boleh custom tuan puan.'),  # jeda 0.45 s dipendekkan
 (66.50, 71.22, 'Harga pakej bermula RM388,000 dan ke atas tuan puan.'),   # buang permulaan palsu "jangan risau di mana harga bermula"
 (77.40, 87.25, 'Sebelah ni dah ada padang bola tuan puan, dan dah ada jalan tar tuan puan. '   # buang "cantik ... dikelilingi dengan dah ada dah"
                'Haa, keluar je daripada jalan besar, ke kanan ada Masjid Kuala Semerak,'),
 (87.68, 90.40, 'ke kiri ke Besut ni ada pula Petron Semerak.'),           # jeda 0.6 s dipendekkan; buang "tuan puan" akhir
 (92.00, 93.33, 'Haa, so apa lagi tuan puan tunggu?'),
 (94.29, 97.00, 'Dah tu duduk kat bandar, meh kita duduk kat kawasan pantai pula.'),  # buang gagap "dah dah"
 # DIBUANG 97.00-102.78: kenyataan tidak disokong tentang ombak tidak sampai ke kawasan ini
 (102.78, 105.75, 'Haa, so berminat, boleh PM Abe sekarang!')]
def keep(): return [(a, b, x) for a, b, x in KEEP]
if __name__ == '__main__':
    import numpy as np; DB = np.load('work/db10.npy')
    print('Tempoh:', round(sum(b - a for a, b, _ in KEEP), 2), 's,', len(KEEP), 'segmen')
    o = 0
    for a, b, x in KEEP:
        print(f'{o:6.2f} | {a:6.2f}-{b:6.2f} tepi dB {DB[int(a*100)]:4.0f}/{DB[min(len(DB)-1,int(b*100))]:4.0f}  {x[:70]}'); o += b - a
