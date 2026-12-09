# Proposed retiming of the NEW master (Puan Azimah). Every master frame is one 25 fps camera frame, so speeds are
# expressed as "kelajuan sebenar" (1.0x = real time). Master already plays most parts at 1.7x.
import json, numpy as np
pn=np.loadtxt('../pts.txt'); best=np.load('../best.npy'); po=np.loadtxt('../../azimah/drive/pts.txt')
from scipy.ndimage import median_filter
cam=po[median_filter(best,5)]               # camera time of each master frame
cam=np.maximum.accumulate(cam)
def m_of(c): return float(np.interp(c,cam,pn))   # camera time -> master timestamp
# pieces of camera time present in the master (two removals by the client)
PIECES=[(7.48,282.52),(291.36,296.48),(302.73,313.33)]
SEG=[ # camera-time start, end, real speed, label, kind
(7.48,10.48,1.0,"Hook – fasad + landskap","hook"),
(10.48,12.68,1.0,"Landskap halaman","feature"),
(12.68,15.40,1.0,"Struktur split-level","feature"),
(15.40,19.80,1.0,"Porch – muat 4 kereta","reveal"),
(19.80,22.40,1.2,"Imprint concrete (ke tangga)","feature"),
(22.40,30.20,1.7,"Tangga masuk (info rumah)","walk"),
(30.20,33.60,1.0,"Veranda","reveal"),
(33.60,48.80,2.2,"Pintu utama → ruang tamu (info bilik)","walk"),
(48.80,52.20,1.0,"Ruang tamu","reveal"),
(52.20,62.30,2.5,"Laluan gerbang","walk"),
(62.30,65.70,1.0,"Ruang makan","reveal"),
(65.70,73.00,2.2,"Pintu bilik","walk"),
(73.00,76.40,1.0,"Bilik tidur 4","reveal"),
(76.40,87.20,2.5,"Ke bilik air 2","walk"),
(87.20,90.60,1.0,"Bilik air 2","reveal"),
(90.60,113.80,3.0,"Keluar → ruang makan → bilik (laluan berulang)","walk"),
(113.80,117.20,1.0,"Bilik utiliti","reveal"),
(117.20,135.60,3.0,"Keluar → ruang makan → bilik (laluan berulang)","walk"),
(135.60,139.00,1.0,"Bilik tidur 3","reveal"),
(139.00,163.90,3.0,"Ruang makan → dapur (laluan berulang)","walk"),
(163.90,167.30,1.0,"Ruang dapur","reveal"),
(167.30,185.10,3.0,"Patah balik → ruang dobi","walk"),
(185.10,188.50,1.0,"Ruang dobi","reveal"),
(188.50,198.50,2.5,"Pintu bilik air 3","walk"),
(198.50,201.90,1.0,"Bilik air 3","reveal"),
(201.90,213.60,2.5,"Ke kaki tangga","walk"),
(213.60,223.60,1.5,"Naik tangga split-level","stairs"),
(223.60,226.00,1.7,"Sampai atas","walk"),
(226.00,229.40,1.0,"Ruang keluarga","reveal"),
(229.40,238.80,2.2,"Pintu bilik","walk"),
(238.80,242.20,1.0,"Bilik tidur 2","reveal"),
(242.20,256.20,2.5,"Ke bilik tidur utama","walk"),
(256.20,259.60,1.0,"Bilik tidur utama","reveal"),
(259.60,268.50,1.7,"Ke walk-in closet","walk"),
(268.50,271.90,1.0,"Walk-in closet","reveal"),
(271.90,282.52,1.7,"Ke bilik air 1 (sinki + cermin bersih)","walk"),
(291.36,291.60,1.7,"(dissolve klien)","walk"),
(291.60,295.00,1.0,"Bilik air 1","reveal"),
(295.00,296.48,1.7,"Keluar bilik air 1","walk"),
(302.73,307.40,1.7,"Bilik utama → ruang keluarga","walk"),
(307.40,313.33,1.0,"Penutup – dinding TV","end"),
]
GFX=[ # camera time in/out, kind, texts
(7.55,10.40,"hook","BANGLO SPLIT-LEVEL","JOM TOUR!"),
(10.55,12.60,"call","","LANDSKAP HALAMAN"),
(13.35,15.35,"call","STRUKTUR","SPLIT-LEVEL"),
(15.60,19.60,"porch","PORCH 27’ × 26’","702 KPS","MUAT 4 KERETA!"),
(19.95,22.30,"call","","IMPRINT CONCRETE"),
(22.60,29.80,"info","Kemaman, Terengganu","2,662 KPS"),
(30.50,33.30,"room","VERANDA","15’ × 5’"),
(35.00,47.80,"info2","4 Bilik Tidur","3 Bilik Air","1 Bilik Utiliti"),
(49.20,51.90,"room","RUANG TAMU","17’ × 15’"),
(62.70,65.40,"room","RUANG MAKAN","16’ × 8’"),
(73.40,76.10,"room","BILIK TIDUR 4","12’ × 11’"),
(87.60,90.30,"room","BILIK AIR 2","7’ × 5’"),
(114.20,116.90,"room","BILIK UTILITI","11’ × 9’"),
(136.00,138.70,"room","BILIK TIDUR 3","14’ × 11’"),
(164.30,167.00,"room","RUANG DAPUR","10’ × 10’"),
(185.50,188.20,"room","RUANG DOBI","6’ × 4’"),
(198.90,201.60,"room","BILIK AIR 3","6’ × 4’"),
(215.00,222.60,"stairs","SPLIT-LEVEL","BAHAGIAN ATAS"),
(226.40,229.10,"room","RUANG KELUARGA","13’ × 11’"),
(239.20,241.90,"room","BILIK TIDUR 2","13’ × 10’"),
(256.60,259.30,"room","BILIK TIDUR UTAMA","19’ × 13’"),
(268.90,271.60,"room","WALK-IN CLOSET","8’ × 7’"),
(291.90,294.70,"room","BILIK AIR 1","6’ × 5’"),
(309.00,312.00,"feat","Dibina oleh","MAHLIGAI IDAMAN"),
]
# output time: integrate dt/speed over camera time, with 0.9 s eased ramps (Hann in 1/speed), pieces concatenated
dt=0.001; out_t=0.0; curve=[]
seg_by=lambda c: next(s for s in SEG if s[0]<=c<s[1]+1e-9)
for a,b in PIECES:
    ts=np.arange(a,b,dt); sp=np.array([seg_by(c)[2] for c in ts])
    w=900; k=np.hanning(w); k/=k.sum(); inv=np.convolve(np.pad(1/sp,w,mode='edge'),k,'same')[w:-w]
    o=out_t+np.concatenate([[0],np.cumsum(dt*inv[:-1])]); curve.append(np.stack([ts,o])); out_t=o[-1]+dt*inv[-1]
C=np.concatenate(curve,1); np.save('curve_new.npy',C)
o=lambda c: float(np.interp(c,C[0],C[1]))
master_cur=lambda c: m_of(c)
segs=[dict(cam=[a,b],speed=s,label=l,kind=k,master=[round(m_of(a),2),round(m_of(b),2)],
           master_speed=round(s/ (np.diff([m_of(a),m_of(b)])[0] and (b-a)/(m_of(b)-m_of(a))),2) if m_of(b)>m_of(a) else None,
           client_speed=round((b-a)/(m_of(b)-m_of(a)),2) if m_of(b)>m_of(a) else None,
           out=[round(o(a),2),round(o(b),2)]) for a,b,s,l,k in SEG]
gfx=[dict(cam=[g[0],g[1]],kind=g[2],t1=g[3],t2=g[4],t3=(g[5] if len(g)>5 else ''),master=[round(m_of(g[0]),2),round(m_of(g[1]),2)],out=[round(o(g[0]),2),round(o(g[1]),2)]) for g in GFX]
P=dict(segments=segs,graphics=gfx,total_out=round(out_t,2),master_total=round(float(pn[-1]),2))
json.dump(P,open('plan_new.json','w'),ensure_ascii=False,indent=1)
print('TOTAL',P['total_out'],'master',P['master_total'])
for s in segs: print(f"M {s['master'][0]:6.2f}-{s['master'][1]:6.2f}  klien {s['client_speed']}x -> cadang {s['speed']}x  out {s['out'][0]:6.2f}-{s['out'][1]:6.2f}  {s['label']}")
for g in gfx: print('  G',g['kind'],g['t1'],g['t2'],'M',g['master'],'out',g['out'],'dur',round(g['out'][1]-g['out'][0],2))
# callout tracks (positions in output frames, 25 fps). No stabilisation/crop proposed, so raw-frame coords = output coords.
from scipy.ndimage import gaussian_filter1d
TRK=json.load(open('track_new.json')); FPS=25; NAMES={"LANDSKAP HALAMAN":"landskap","SPLIT-LEVEL":"split","IMPRINT CONCRETE":"imprint"}
for g in P['graphics']:
    if g['kind']!='call': continue
    tr=TRK[NAMES[g['t2']]]; xy=np.array(tr['xy']); n0=int(np.ceil(g['out'][0]*FPS)); n1=int(np.floor(g['out'][1]*FPS)); D=[]
    for n in range(n0,n1+1):
        c=float(np.interp(n/FPS,C[1],C[0])); k=float(np.interp(c,po,np.arange(len(po))))-tr['i0']; k=min(max(k,0),len(xy)-1)
        D.append([np.interp(k,np.arange(len(xy)),xy[:,0]),np.interp(k,np.arange(len(xy)),xy[:,1])])
    D=np.array(D); L=np.stack([gaussian_filter1d(D[:,0],10,mode='nearest'),D[:,1]],1)
    g['t3']=NAMES[g['t2']]; g['track']=dict(n0=n0,dot=D.round(1).tolist(),lab=L.round(1).tolist())
    print(g['t2'],'dot x',D[:,0].min().round(),D[:,0].max().round(),'y',D[:,1].min().round(),D[:,1].max().round())
json.dump(P,open('plan_new.json','w'),ensure_ascii=False,indent=1)
