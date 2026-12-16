# Fasa 2: clean cut diperhalusi pada bentuk gelombang (lembah tenaga + semakan whisper). Masa asal (s), dibundar ke bingkai 25 fps.
# Dibuang berbanding v1: "sejauh 900 meter sahaja" (54.30-56.55) - TERTAKLUK pengesahan 600 m; jeda >=0.5 s di 23.72-24.24, 65.10-65.45, 77.18-77.62.
KEEP_RAW = [
 (0.00, 6.60, 'Ramai orang tanya Abe. | Abe, Mahligai ni tak ada kot | tanah nak bina rumah | kat area Semerak ko, Tok Bali ko?'),
 (6.70, 11.61,'Ni banyak orang tunjuk, | alah kot KB, alah kot bandar. | Ada tuan puan, ada ni.'),   # V4: 'ada ni' lengkap (asal 11.17 memotong 'ada')
 (11.80,13.92,'Sekarang ni Abe berada | di Semerak,'),   # V4.1: jeda 0.51 s (13.71-14.22) dipendekkan -> ~0.31 s
 (14.12,14.78,'Tok Bali.'),
 (14.96,19.83,'Daripada sini, kita ada | satu lot banglo untuk dijual | berserta dengan pakej bina rumah.'),
 (20.00,23.72,'Bukan jual tanah sahaja. | Sekaligus pakej bina rumah tuan puan,'),
 (24.24,26.10,'yang bermula RM388,000.'),
 (29.75,33.90,'Di mana tanah ni berkeluasan | 6,081 kaki persegi.'),
 (34.05,36.86,'Di mana tuan puan boleh | bina rumah dengan kami, bermula'),
 (37.10,41.92,'keluasan 1,400 kaki persegi dan ke atas. | Design boleh custom, | jangan risau tuan puan.'),
 (42.44,43.36,'Di mana kat sini'),   # V4.1: filler 'Aa' (42.20-42.42) dibuang
 (43.72,49.00,'memang | banyak kemudahan tuan puan. | Kalau tuan puan minat area pantai, | tuan puan boleh ambil kawasan tanah ni.'),   # V4.1: jeda 0.63 s (43.17-43.80) -> ~0.25 s
 (51.39,53.33,'Pantai Bisikan Bayu tuan puan.'),
 (57.30,65.10,'Dan ke jalan besar hanyalah | dalam 500 meter sahaja tuan puan. | Bila tuan puan ke sebelah kanan, akan jumpa'),
 (65.88,69.47,'Masjid Kuala Semerak. | Dan kalau ke kanan, | akan jumpa Petron Semerak tuan puan.'),   # V4.1: filler 'err' (65.56-65.86) dibuang
 (70.28,72.22,'Memang sangat comel | tuan puan tanah sini.'),   # V4.1: filler 'Aa' (69.80-70.26) dibuang
 (73.57,75.22,'Rugi kat tuan puan tak grab sekarang.'),
 (76.05,77.18,'Kalau berminat,'),
 (77.62,79.05,'PM Abe sekarang.'),
]
fr=lambda t: round(t*25)
KEEP=[(fr(a),fr(b),s) for a,b,s in KEEP_RAW]          # bingkai sumber [a,b)
def timeline():
    o=0; out=[]
    for a,b,s in KEEP: out.append(dict(src=(a,b),out=(o,o+b-a),txt=s.replace(' | ',' '),cues=s.split(' | '))); o+=b-a
    return out,o
def src2out(t):
    """masa asal (s) -> masa output (s), None jika dibuang"""
    f=t*25
    for d in timeline()[0]:
        a,b=d['src']
        if a<=f<b: return (d['out'][0]+f-a)/25
    return None
if __name__=='__main__':
    tl,n=timeline()
    for d in tl: print(f"{d['src'][0]/25:6.2f}-{d['src'][1]/25:6.2f} -> {d['out'][0]/25:6.2f}-{d['out'][1]/25:6.2f}  {d['txt']}")
    print('JUMLAH',n,'bingkai =',n/25,'s')
