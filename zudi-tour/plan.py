import json, numpy as np
RAW_END=100.241
# (raw_start, raw_end, speed, label, kind)  kind: hook/walk/reveal/door/end
SEG=[
(0.0,3.0,1.0,"Hook – hadapan rumah","hook"),
(3.0,9.5,2.4,"Berjalan ke rumah","walk"),
(9.5,11.0,2.0,"Naik ke veranda","walk"),
(11.0,14.5,0.85,"Veranda","reveal"),
(14.5,17.0,2.0,"Buka pintu utama","door"),
(17.0,22.5,0.85,"Ruang tamu","reveal"),
(22.5,23.8,2.0,"Pusing ke ruang sebelah","walk"),
(23.8,26.5,0.85,"Ruang makan (perlu sahkan)","reveal"),
(26.5,28.8,2.0,"Lalu pintu gelangsar kaca","door"),
(28.8,31.0,0.75,"Ruang keluarga (perlu sahkan)","reveal"),
(31.0,32.6,2.0,"Pusing ke dapur","walk"),
(32.6,35.6,0.85,"Dapur kering","reveal"),
(35.6,36.4,2.0,"Masuk dapur basah","walk"),
(36.4,39.8,0.85,"Dapur basah","reveal"),
(39.8,40.5,2.0,"Masuk ruang dobi","walk"),
(40.5,43.2,0.85,"Ruang dobi","reveal"),
(43.2,50.8,2.6,"Patah balik: dapur → ruang tamu → koridor","walk"),
(50.8,54.6,0.85,"Bilik tidur A (pintu corak daun)","reveal"),
(54.6,56.4,2.0,"Pintu bilik air","door"),
(56.4,58.8,0.75,"Bilik air A","reveal"),
(58.8,63.6,3.0,"Keluar + koridor","walk"),
(63.6,66.6,0.85,"Bilik tidur B (dinding hijau)","reveal"),
(66.6,68.4,2.0,"Pintu bilik air","door"),
(68.4,70.4,0.75,"Bilik air B (jubin hijau)","reveal"),
(70.4,73.0,2.2,"Keluar + pintu bilik","door"),
(73.0,76.3,0.85,"Bilik tidur C (dinding biru, tiada aircond)","reveal"),
(76.3,78.0,2.0,"Lalu pintu","door"),
(78.0,81.8,0.85,"Bilik tidur D (dinding biru, ada aircond)","reveal"),
(81.8,82.8,2.0,"Pintu bilik air","door"),
(82.8,84.8,0.75,"Bilik air C (jubin gelap)","reveal"),
(84.8,87.0,2.0,"Keluar + pintu bilik","door"),
(87.0,90.8,0.85,"Bilik tidur E (dinding merah jambu)","reveal"),
(90.8,92.6,2.0,"Pintu bilik air","door"),
(92.6,94.9,0.75,"Bilik air D (jubin hijau)","reveal"),
(94.9,98.0,3.0,"Keluar + koridor","walk"),
(98.0,RAW_END,0.7,"Penutup – kembali ke ruang tamu","end"),
]
# graphics in RAW time: (raw_in, raw_out, kind, text1, text2)
GFX=[
(0.05,2.95,"hook","",""),
(3.1,10.7,"info","Kg. Bunut Susu, Pasir Mas","2,320 KPS"),
(11.5,14.3,"room","VERANDA","17’ × 7’"),
(17.6,22.3,"room","RUANG TAMU","22’ × 17’"),
(24.0,26.4,"room","RUANG MAKAN","17’ × 12’"),
(29.0,30.9,"room","RUANG KELUARGA","15’ × 12’"),
(32.8,35.5,"room","DAPUR KERING","12’ × 10’"),
(36.6,39.7,"room","DAPUR BASAH","12’ × 12’"),
(40.7,43.1,"room","RUANG DOBI","5’ × 12’"),
(43.8,50.5,"info2","5 Bilik Tidur","4 Bilik Air"),
(51.2,54.5,"room","BILIK TIDUR UTAMA","17’ × 17’"),
(56.6,58.7,"room","BILIK AIR 1","7’ × 5’"),
(63.8,66.5,"room","BILIK TIDUR 2","12’ × 12’"),
(68.45,70.35,"room","BILIK AIR 2","7’ × 5’"),
(73.2,76.2,"room","BILIK TIDUR 3","12’ × 12’"),
(78.2,81.7,"room","BILIK TIDUR 4","12’ × 12’"),
(82.9,84.75,"room","BILIK AIR 3","7’ × 5’"),
(87.2,90.7,"room","BILIK TIDUR 5","12’ × 12’"),
(92.8,94.8,"room","BILIK AIR 4","7’ × 5’"),
(98.05,100.24,"price","Harga asas bermula","RM383,000"),
]
RAMP=0.9   # width of ease-in/ease-out window (raw seconds)
def step(t):
    for a_,b_,sp,_,_ in SEG:
        if a_<=t<b_: return sp
    return SEG[-1][2]
dt=0.001; ts=np.arange(0,RAW_END+dt,dt)
raw_sp=np.array([step(t) for t in ts])
w=int(RAMP/dt); k=np.hanning(w); k/=k.sum()
# smooth in "time per raw second" space so slow parts are preserved accurately
inv=np.convolve(np.pad(1/raw_sp,w,mode='edge'),k,'same')[w:-w]
sp=1/inv
out=np.concatenate([[0],np.cumsum(dt/sp[:-1])])
def o(t): return float(np.interp(t,ts,out))
def fit(g):
    a,b,k,x,y=g
    if k!="room": return g
    seg=[s_ for s_ in SEG if s_[0]-0.6<=a<s_[1]][0]
    short=(seg[1]-seg[0])<2.6
    return (max(a,seg[0]+(0.28 if short else 0.40)),min(b,seg[1]-(0.18 if short else 0.30)),k,x,y)
GFX=[fit(g) for g in GFX]
plan={"segments":[dict(raw=[a,b],speed=s,label=l,kind=k,out=[round(o(a),2),round(o(b),2)]) for a,b,s,l,k in SEG],
      "graphics":[dict(raw=[a,b],kind=k,t1=x,t2=y,out=[round(o(a),2),round(o(b),2)]) for a,b,k,x,y in GFX],
      "total_out":round(o(RAW_END),2),"min_speed":float(sp.min()),"max_speed":float(sp.max())}
np.save("curve.npy",np.stack([ts,out]))
json.dump(plan,open("plan.json","w"),ensure_ascii=False,indent=1)
print("total",plan["total_out"],"min",plan["min_speed"],"max",plan["max_speed"])
for s in plan["segments"]: print(s["raw"],s["speed"],s["out"],s["label"])
