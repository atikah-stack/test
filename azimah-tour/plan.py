import json, numpy as np
RAW_END=313.8   # footage ends before the camera pushes into the TV glass (cameraman reflection from raw 314.9)
# (raw_start, raw_end, speed, label, kind)  kind: hook/walk/reveal/door/feature/stairs/end
SEG=[
(0.0,3.0,1.0,"Hook – fasad dari jalan","hook"),
(3.0,6.0,1.0,"Menghampiri rumah (info lokasi)","walk"),
(6.0,9.4,1.0,"Imprint concrete (callout)","feature"),
(9.4,12.8,1.0,"Landskap halaman (callout)","feature"),
(12.8,15.4,1.0,"Struktur split-level (callout)","feature"),
(15.4,20.4,0.7,"Porch 4 kereta – slow 0.7x (optical-flow)","porch"),
(20.4,23.4,1.6,"Ke veranda","walk"),
(23.4,29.4,2.0,"Ke tangga pintu masuk (info bilik)","walk"),
(29.4,34.4,1.0,"Veranda","reveal"),
(34.4,41.6,2.5,"Pintu utama dibuka","door"),
(41.6,48.0,2.5,"Masuk ruang tamu","walk"),
(48.0,53.0,1.0,"Ruang tamu","reveal"),
(53.0,61.6,2.8,"Ruang tamu → laluan gerbang","walk"),
(61.6,66.4,1.0,"Ruang makan","reveal"),
(66.4,72.2,2.5,"Pintu bilik","door"),
(72.2,77.2,1.0,"Bilik tidur 4","reveal"),
(77.2,86.4,2.8,"Ke bilik air","walk"),
(86.4,91.4,1.0,"Bilik air 2","reveal"),
(91.4,113.0,3.0,"Keluar → ruang makan → pintu bilik","walk"),
(113.0,118.0,1.0,"Ruang A (perlu sahkan)","reveal"),
(118.0,134.6,3.0,"Keluar → ruang makan → pintu bilik","walk"),
(134.6,140.0,1.0,"Ruang B (perlu sahkan)","reveal"),
(140.0,162.6,3.0,"Keluar → ruang makan → dapur kering","walk"),
(162.6,168.6,1.0,"Ruang dapur","reveal"),
(168.6,184.0,3.0,"Patah balik → ke ruang dobi","walk"),
(184.0,189.6,1.0,"Ruang dobi","reveal"),
(189.6,197.4,2.5,"Pintu bilik air","door"),
(197.4,203.0,1.0,"Bilik air 3","reveal"),
(203.0,213.6,2.8,"Keluar → ruang makan → kaki tangga","walk"),
(213.6,223.6,1.5,"Naik tangga (split-level)","stairs"),
(223.6,231.8,1.0,"Sampai atas → ruang keluarga","reveal"),
(231.8,237.6,2.5,"Pintu bilik","door"),
(237.6,243.4,1.0,"Bilik tidur 2","reveal"),
(243.4,253.8,3.0,"Keluar → ruang keluarga → bilik utama","walk"),
(253.8,262.0,1.0,"Bilik tidur utama","reveal"),
(262.0,266.8,2.0,"Ke walk-in closet","walk"),
(266.8,273.6,1.0,"Walk-in closet","reveal"),
(273.6,289.4,2.8,"Ke bilik air (cermin)","walk"),
(289.4,295.4,1.0,"Bilik air 1","reveal"),
(295.4,307.4,3.0,"Keluar → ruang keluarga","walk"),
(307.4,RAW_END,1.0,"Penutup – ruang keluarga (dinding TV)","end"),
]

# tighten long reveals to a ~3.4 s window at 1.0x centred in the clear view; the rest joins the neighbouring 3x walk
def tighten(seg,L=3.4):
    out=[]
    for a,b,sp,l,k in seg:
        if k in("reveal","end") and a>=29 and k!="end" and b-a>L+0.4:
            c=(a+b)/2; a2,b2=round(c-L/2,2),round(c+L/2,2)
            out+= [(a,a2,None,"Masuk ruang","walk"),(a2,b2,sp,l,k),(b2,b,None,"Bergerak","walk")]
        else: out.append((a,b,sp,l,k))
    # merge consecutive walks/doors into one at their max speed
    m=[]
    for x in out:
        if m and m[-1][4] in("walk","door") and x[4] in("walk","door") :
            p=m.pop(); sps=[v for v in (p[2],x[2]) if v]; m.append((p[0],x[1],max(sps) if sps else 3.0,p[3] if p[2] else x[3],"walk"))
        else: m.append(x)
    return [(a,b,(sp or 3.0),l,k) for a,b,sp,l,k in m]
SEG=tighten(SEG)
# graphics in RAW time: (raw_in, raw_out, kind, text1, text2[, text3])
GFX=[
(0.05,2.95,"hook","",""),
(3.1,5.95,"info","Kemaman, Terengganu","2,662 KPS"),
(6.2,8.9,"call","","IMPRINT CONCRETE","imprint"),
(9.8,12.3,"call","","LANDSKAP HALAMAN","landskap"),
(13.4,15.6,"call","STRUKTUR","SPLIT-LEVEL","split"),
(15.95,20.2,"porch","PORCH 27’ × 26’","702 KPS","MUAT 4 KERETA!"),
(23.9,29.2,"info2","4 Bilik Tidur","3 Bilik Air","1 Bilik Utiliti"),
(29.8,34.1,"room","VERANDA","15’ × 5’"),
(48.0,53.0,"room","RUANG TAMU","17’ × 15’"),
(61.6,66.4,"room","RUANG MAKAN","16’ × 8’"),
(72.2,77.2,"room","BILIK TIDUR 4","12’ × 11’"),
(86.4,91.4,"room","BILIK AIR 2","7’ × 5’"),
(113.0,118.0,"room","BILIK UTILITI","11’ × 9’"),
(134.6,140.0,"room","BILIK TIDUR 3","14’ × 11’"),
(162.6,168.6,"room","RUANG DAPUR","10’ × 10’"),
(184.0,189.6,"room","RUANG DOBI","6’ × 4’"),
(197.4,203.0,"room","BILIK AIR 3","6’ × 4’"),
(215.0,222.6,"stairs","SPLIT-LEVEL","BAHAGIAN ATAS"),
(225.4,231.8,"room","RUANG KELUARGA","13’ × 11’"),
(237.6,243.4,"room","BILIK TIDUR 2","13’ × 10’"),
(253.8,262.0,"room","BILIK TIDUR UTAMA","19’ × 13’"),
(266.8,273.6,"room","WALK-IN CLOSET","8’ × 7’"),
(289.4,295.4,"room","BILIK AIR 1","6’ × 5’"),
# price graphic removed – harga asas belum disahkan (do not display)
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
    a,b,k,x,y=g[:5]
    if k!="room": return g
    cand=[s_ for s_ in SEG if s_[4] in("reveal","end")]
    seg=max(cand,key=lambda s_: min(b,s_[1])-max(a,s_[0]))
    short=(seg[1]-seg[0])<2.6
    return (round(seg[0]+(0.28 if short else 0.40),2),round(seg[1]-(0.18 if short else 0.30),2),k,x,y)+tuple(g[5:])
GFX=[fit(g) for g in GFX]
plan={"segments":[dict(raw=[a,b],speed=s,label=l,kind=k,out=[round(o(a),2),round(o(b),2)]) for a,b,s,l,k in SEG],
      "graphics":[dict(raw=[g[0],g[1]],kind=g[2],t1=g[3],t2=g[4],t3=(g[5] if len(g)>5 else ''),out=[round(o(g[0]),2),round(o(g[1]),2)]) for g in GFX],
      "total_out":round(o(RAW_END),2),"min_speed":float(sp.min()),"max_speed":float(sp.max())}
import geom
pts=np.loadtxt('../drive/pts.txt'); TRK=json.load(open('track.json')); FPS=25
def raw_at(t_out): return float(np.interp(t_out,out,ts))
def idx_at(r): return float(np.interp(r,pts,np.arange(len(pts))))
from scipy.ndimage import gaussian_filter1d
for g in plan["graphics"]:
    if g["kind"]!="call": continue
    tr=TRK[g["t3"]]; xy=np.array(tr["xy"]); n0=int(np.ceil(g["out"][0]*FPS)); n1=int(np.floor(g["out"][1]*FPS))
    P=[]
    for n in range(n0,n1+1):
        ix=idx_at(raw_at(n/FPS)); k=ix-tr["i0"]; k=min(max(k,0),len(xy)-1)
        p=np.array([np.interp(k,np.arange(len(xy)),xy[:,0]),np.interp(k,np.arange(len(xy)),xy[:,1])])
        P.append(geom.apply_pt(geom.matrix(ix,n/FPS),p))
    P=np.array(P); L=np.stack([gaussian_filter1d(P[:,0],10,mode='nearest'),gaussian_filter1d(P[:,1],10,mode='nearest')],1)
    g["track"]=dict(n0=n0,dot=P.round(1).tolist(),lab=L.round(1).tolist())
    print(g["t2"],"dot x",P[:,0].min().round(),P[:,0].max().round(),"y",P[:,1].min().round(),P[:,1].max().round())
np.save("curve.npy",np.stack([ts,out]))
json.dump(plan,open("plan.json","w"),ensure_ascii=False,indent=1)
print("total",plan["total_out"],"min",plan["min_speed"],"max",plan["max_speed"])
for s in plan["segments"]: print(s["raw"],s["speed"],s["out"],s["label"])
