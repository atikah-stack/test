# EDL V2 (Pilihan A). Julat sumber = [6.68, 72.16] tolak potongan; semua sempadan dibundarkan ke bingkai 25 fps.
# Titik potong dipadankan pada tenaga audio 10 ms (work/db10.npy), bukan cap masa Whisper.
SPAN=(6.68,72.16)
CUTS=[(13.30,13.45,'jeda'),(32.10,32.76,'Haa'),(34.75,35.05,'jeda'),(42.70,43.00,'Haa'),(45.40,45.62,'jeda'),
      (47.60,50.74,'jarak pantai salah sebut (termasuk suku kata "da") + haa tu'),(53.32,53.69,'jeda'),(56.42,57.29,'haa'),(57.95,58.10,'jeda'),
      (60.88,61.08,'jeda'),(65.70,65.85,'jeda'),(67.80,68.38,'haa'),(68.75,68.98,'jeda'),(69.90,70.05,'jeda')]
def keep():
    f=lambda t:int(round(t*25)); out=[]; a=f(SPAN[0])
    for c0,c1,_ in CUTS: out.append((a,f(c0))); a=f(c1)
    out.append((a,f(SPAN[1]))); return out          # [(src_f0,src_f1)] bingkai
def timeline():
    T=[];o=0
    for a,b in keep(): T.append(dict(src=(a,b),out=(o,o+b-a))); o+=b-a
    return T,o
def s2o(ts):   # saat sumber -> saat output (None jika dipotong)
    k=int(round(ts*25))
    for d in timeline()[0]:
        if d['src'][0]<=k<d['src'][1]: return (d['out'][0]+k-d['src'][0])/25
def o2s(k):    # bingkai output -> bingkai sumber
    for d in timeline()[0]:
        if d['out'][0]<=k<d['out'][1]: return d['src'][0]+k-d['out'][0]
    return timeline()[0][-1]['src'][1]-1
if __name__=='__main__':
    T,N=timeline()
    for d in T: print(f"src {d['src'][0]/25:6.2f}-{d['src'][1]/25:6.2f}  out {d['out'][0]/25:6.2f}-{d['out'][1]/25:6.2f}")
    print('jumlah',N,'bingkai',N/25,'s')
