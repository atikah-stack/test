# Cadangan clean cut Fasa 1 (masa asal, s). Titik potong muktamad akan diperhalusi pada bentuk gelombang dalam Fasa 2.
KEEP = [
 (0.00, 6.30,  "Ramai orang tanya Abe. Abe, Mahligai ni tak ada kot tanah nak bina rumah kat area Semerak kot, Tok Bali kot?"),
 (6.72, 11.10, "Ni banyak orang tunjuk, jauh/alah kot KB, alah kot bandar. Ada tuan puan, ada."),
 (11.55,14.42, "Sekarang ni Abe berada di Semerak, Tok Bali."),
 (15.00,19.50, "Daripada sini, kita ada satu lot banglo untuk dijual berserta dengan pakej bina rumah."),
 (19.98,26.10, "Bukan jual tanah sahaja. Sekaligus pakej bina rumah tuan puan, yang bermula RM388,000."),
 (29.35,33.45, "Di mana tanah ni berkeluasan 6,081 kaki persegi."),
 (34.05,36.45, "Di mana tuan puan boleh bina rumah dengan kami, bermula"),
 (37.15,39.50, "keluasan 1,400 kaki persegi dan ke atas."),
 (40.05,41.65, "Desain boleh custom, jangan risau tuan puan."),
 (42.20,44.70, "Di mana kat sini memang banyak kemudahan tuan puan."),
 (45.20,48.95, "Kalau tuan puan minat area pata' (pantai), tuan puan boleh ambil kawasan tanah ni."),
 (51.40,53.02, "Pata' Bisikan Bayu tuan puan,"),
 (54.30,56.55, "sejauh 900 meter sahaja."),
 (57.35,60.80, "Dan ke jalan besar hanyalah dalam 500 meter sahaja tuan puan."),
 (61.15,66.28, "Bila tuan puan ke sebelah kanan, akan jumpa Masjid Kuala Semerak."),
 (66.70,69.25, "Dan kalau ke kanan, akan jumpa Petron Semerak tuan puan."),
 (69.78,71.95, "Memang sangat comel tuan puan tanah sini."),
 (73.58,75.05, "Rugi kat tuan puan tak grab sekarang."),
 (75.70,78.75, "Kalau berminat, PM Abe sekarang."),
]
if __name__ == '__main__':
    t=0
    for a,b,s in KEEP:
        print(f"| {a:5.2f}–{b:5.2f} | {t:5.2f}–{t+b-a:5.2f} | {s} |"); t+=b-a
    print('JUMLAH', round(t,2))
