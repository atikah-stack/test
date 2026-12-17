# Subtitle V2: teks daripada transkrip tunggal (dibetulkan ejaan; bacaan tidak pasti ditanda dalam laporan).
# Masa mula = onset tenaga terdekat (work/db10.npy) kepada cap masa Whisper; masa output melalui v2_edl.s2o.
import numpy as np, sys, json; sys.path.insert(0,'data'); from v2_edl import s2o, keep
C=[(6.68,'Hari ni Abe nak tunjuk tanah kat tuan puan,',[]),(8.38,'tanah di Semerak, Tok Bali tuan puan,',['Semerak,','Tok','Bali']),
 (10.56,'lot banglo tuan puan,',['lot','banglo']),(12.10,'untuk dibina rumah,',[]),(13.44,'pakej tanah dan bina rumah',['pakej']),
 (14.34,'bersama Mahligai Idaman,',['Mahligai','Idaman,']),(15.58,'di mana tanah ni pun tuan puan,',[]),
 (17.40,'berkeluasan 6,081 kaki persegi,',['6,081']),(20.14,'di mana tuan puan boleh bina rumah',[]),
 (21.87,'bermula 1,400 kaki persegi ke atas',['1,400']),(24.24,'dengan Mahligai Idaman.',['Mahligai','Idaman.']),
 (25.62,'Design boleh custom,',['custom,']),(26.85,'di mana harga pakej bermula',[]),(28.46,'RM388,000 sahaja',['RM388,000']),
 (30.41,'dan ke atas tuan puan.',[]),(32.76,'Kawasan ni comel tuan puan,',['comel']),(33.74,'tuan puan boleh tengok,',[]),
 (35.04,'tanah ni bersebelahan',[]),(36.62,'dengan padang bola tuan puan,',['padang','bola']),(38.40,'anak-anak boleh main bola,',['main','bola,']),
 (40.40,'dan dah ada akses jalan tar tuan puan.',['jalan','tar']),(43.00,'Dan satu lagi paling best ialah,',['paling','best']),
 (45.60,'tanah ni berdekatan dengan',[]),(46.63,'Pantai Bisikan Bayu',['Pantai','Bisikan','Bayu']),(47.86,'dalam 600 meter je.',['600','meter']),
 (50.74,'',[]),(53.68,'dan dalam 500 meter sahaja.',['500','meter']),(55.62,'Besar tuan puan,',[]),(57.28,'kalau tuan puan sebelah kanan,',['kanan,']),
 (59.21,'akan jumpa Masjid Kuala Semerak,',['Masjid','Kuala','Semerak,']),(61.38,'di mana kalau ke kiri,',['kiri,']),
 (62.83,'akan jumpa PETRON Semerak tuan puan.',['PETRON','Semerak']),(65.84,'Haa, memang tanah ni comel tuan puan,',['comel']),
 (68.40,'so, apa tunggu lagi?',[]),(70.04,'Cepat sebelum habis, sekarang tuan puan,',[]),(71.60,'jom!',['jom!'])]
db=np.load('work/db10.npy'); sp=db>-40
def onset(t):
    i0=int((t-0.35)*100); best=None
    for i in range(max(1,i0),int((t+0.2)*100)):
        if sp[i] and not sp[i-1]: best=i if best is None or abs(i/100-t)<abs(best/100-t) else best
    return best/100 if best else t
def html(txt,kw): return ' '.join(f'<span class="y">{w}</span>' if w in kw else w for w in txt.split())
def cues():
    K=keep(); ends=[b/25 for a,b in K]; out=[]
    for i,(t,txt,kw) in enumerate(C):
        ts=max(onset(t),C[i][0]-0.35); o=s2o(ts)
        if o is None:  # jatuh dalam potongan -> mula keep seterusnya
            o=min(a/25 for a,b in K if a/25>ts); o=s2o(o)
        out.append(dict(t0=round(o,2),html=html(txt,kw),txt=txt))
    for a,b in zip(out,out[1:]): a['t1']=b['t0']
    from v2_edl import timeline; out[-1]['t1']=timeline()[1]/25
    out=[c for c in out if c['txt']]
    return out
if __name__=='__main__':
    for c in cues(): print(f"{c['t0']:6.2f}-{c['t1']:6.2f} {c['txt']}")
