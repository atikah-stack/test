# Abe MI | En. Hanif – proposed edit (phase 1, for approval). Source: Drive raw (CapCut export, 59.94 fps, 174.75 s).
# Clip A = src 0.32–3.64 (drops "Bawah"; ends on "...sebuah banglo"), Clip B = src 7.971–end (one continuous take).
# Removed: 0.00–0.32 ("Bawah") and 3.64–7.971 ("berkonsepkan moden tradisional yang macam ni" + 1.8 s silence).
import json, sys, os, numpy as np
VAR=sys.argv[1] if len(sys.argv)>1 else 'A'; TAG=os.environ.get('TAG','')
A0,A1=(0.03,6.55) if VAR=='A' else (None,None)
B0=7.965; TALK_END=20.60
pts=np.loadtxt('../pts.txt'); FPS=30
SEG=([(A0,A1,1.0,'Presenter ayat 1 penuh: "Bawah RM280,000 ... yang macam ni."','talk')] if VAR=='A' else [])+[
(B0,TALK_END,1.0,'Presenter: lokasi, konsep, Mahligai Idaman, "Jom!"','talk'),
(TALK_END,28.0,2.65,'Berjalan ke rumah (fasad depan)','walk'),
(28.0,30.0,2.0,'Menghampiri porch','walk'),
(30.0,34.2,1.2,'Entrance','room'),
(34.2,37.2,1.8,'Buka pintu → masuk ke Ruang Tamu','walk'),
(37.2,43.0,1.2,'Ruang Tamu','room'),
(43.0,46.5,2.15,'Pusingan siling → ruang keluarga','walk'),
(46.5,52.0,1.2,'Ruang Keluarga','room'),
(52.0,58.0,2.6,'Ke bilik tidur utama','walk'),
(58.0,64.0,1.2,'Bilik Tidur Utama','room'),
(64.0,70.5,2.7,'Pusingan → pintu bilik air 1','walk'),
(70.5,75.5,1.2,'Bilik Air 1','room'),
(75.5,88.0,3.0,'Laluan ke bilik tidur 2','walk'),
(88.0,94.5,1.2,'Bilik Tidur 2','room'),
(94.5,100.5,2.6,'Keluar → pintu bilik air 2','walk'),
(100.5,107.0,1.2,'Bilik Air 2','room'),
(107.0,112.0,2.6,'Ke bilik tidur 3','walk'),
(112.0,117.0,1.2,'Bilik Tidur 3','room'),
(117.0,123.0,2.6,'Ke bilik tidur 4','walk'),
(123.0,128.0,1.2,'Bilik Tidur 4','room'),
(128.0,136.0,3.0,'Pusingan dinding → laluan ke dapur','walk'),
(136.0,139.0,2.0,'Reveal ruang dapur','walk'),
(139.0,145.0,1.2,'Ruang Dapur','room'),
(145.0,149.0,2.6,'Presenter dekat kamera → kawasan basuh','walk'),
(149.0,153.5,1.2,'Wash Tiles','room'),
(153.5,154.8,2.0,'Pintu bilik air 3','walk'),
(154.8,159.3,1.2,'Bilik Air 3','room'),
(159.3,167.0,3.0,'Laluan kembali ke ruang depan','walk'),
(167.0,174.75,1.0,'Penutup: ruang depan + thumbs up (outro kekal 1.0x)','outro')]
# Clip A: constant 1x. Clip B: speed per source frame; slow sections are "dilated" by T/2 before Hann smoothing so every
# ease (0.8 s of source time) happens inside the faster section and talk/room sections keep their exact speed.
fA=np.where((pts>=(A0 or 0))&(pts<(A1 or 0)))[0]
fB=np.where(pts>=B0)[0]; tB=pts[fB]
sp=np.array([next(s[2] for s in SEG if s[0] is not None and s[0]>=B0-1e-6 and s[0]<=t<s[1]+1e-6) for t in tB])
# Easing in OUTPUT time (what the viewer sees). Each speed change is a raised-cosine ease-in-out lasting R s of output,
# placed entirely inside the FASTER of the two neighbouring sections, so talk + every room run at exactly 1.0x.
# A fast section too short for full ramps + plateau gets a lower peak (never a jump). Built analytically, no iteration.
R=0.9; DT=1/600
SB=[s for s in SEG if s[0] is not None and s[0]>=B0-1e-6]; SB=[(a,min(b,tB[-1]),v) for a,b,v,_,_ in SB]
taus=[];srcs=[];T0=0.0
for k,(a,b,V) in enumerate(SB):
    L=b-a; pa=SB[k-1][2] if k>0 else V; pb=SB[k+1][2] if k+1<len(SB) else V
    rin=R if pa<V else 0.0; rout=R if pb<V else 0.0
    def need(V_,ri,ro): return ri*(pa+V_)/2+ro*(V_+pb)/2
    if need(V,rin,rout)>L:                      # not enough room for a plateau at V: lower the peak
        V=(L-rin*pa/2-rout*pb/2)/((rin+rout)/2)
        if V<max(pa if rin else 0,pb if rout else 0,1.0):   # still too short: shorten ramps instead
            V=max(pa if rin else 1.0,pb if rout else 1.0, SB[k][2]); f=L/need(V,rin,rout); rin*=f; rout*=f
    plat=(L-need(V,rin,rout))/V
    n=lambda d:max(1,int(round(d/DT)))
    seg_t=[];seg_v=[]
    if rin>0: u=(np.arange(n(rin))+0.5)/n(rin); seg_v+=list(pa+(V-pa)*(1-np.cos(np.pi*u))/2); seg_t+=[rin/n(rin)]*n(rin)
    if plat>1e-9: seg_v+=[V]*n(plat); seg_t+=[plat/n(plat)]*n(plat)
    if rout>0: u=(np.arange(n(rout))+0.5)/n(rout); seg_v+=list(V+(pb-V)*(1-np.cos(np.pi*u))/2); seg_t+=[rout/n(rout)]*n(rout)
    seg_v=np.array(seg_v); seg_t=np.array(seg_t); dx=seg_v*seg_t; dx*=L/dx.sum()       # exact source length
    taus.append(T0+np.concatenate([[0],np.cumsum(seg_t)])[:-1]); srcs.append(a+np.concatenate([[0],np.cumsum(dx)])[:-1]); T0+=seg_t.sum()
tau=np.concatenate(taus+[[T0]]); src=np.concatenate(srcs+[[SB[-1][1]]])
v=np.gradient(src,tau)
outB=np.interp(tB,src,tau)                                                              # output seconds per source frame
durA=(A1-A0) if VAR=='A' else 0.0
# output frame -> source frame index
nA=int(round(durA*FPS)); selA=[int(fA[np.argmin(abs(pts[fA]-(A0+n/FPS)))]) for n in range(nA)]
nB=int(np.floor(outB[-1]*FPS))+1; tsel=np.interp(np.arange(nB)/FPS,outB,tB)
selB=[int(fB[np.argmin(abs(tB-t))]) for t in tsel]
sel=np.array(selA+selB); np.save(f'sel_h{VAR}{TAG}.npy',sel)
def o(t):  # source time -> output time
    if VAR=='A' and t<A1: return t-A0
    return durA+float(np.interp(t,tB,outB))
P=dict(fps=FPS,frames=len(sel),total_out=round(len(sel)/FPS,2),src_total=174.75,
  segments=[dict(src=[a,b],speed=s,label=l,kind=k,out=[round(o(a),2),round(o(min(b,174.72)),2)]) for a,b,s,l,k in SEG],
  variant=VAR, audio=dict(A=[A0,A1],B=[B0,20.75],talk_end=TALK_END))
d=np.diff(sel); assert sp.max()<=3.0
P['check']=dict(frames=len(sel),monotonic=bool((d>0).all()),repeats=int((d==0).sum()),max_speed=float(sp.max()),eased_s=R)
# graphics (source times -> output)
WORDS=([('Bawah RM280,000,',0.03,1.30,['RM280,000,']),('anda boleh bina sebuah banglo',1.30,3.66,[]),('berkonsepkan moden tradisional',3.66,4.98,[]),('yang macam ni.',4.98,6.45,[])] if VAR=='A' else [])+[
 ('Dari Kampung Cherang Lali,',B0,9.12,[]),('Tanah Merah.',9.12,9.64,[]),('Abang MI nak persembahkan',9.64,10.58,[]),
 ('sebuah banglo berkonsepkan',10.58,12.80,[]),('moden klasik untuk anda semua.',12.80,14.72,['moden','klasik']),
 ('Tengok hasil binaan Mahligai Idaman.',14.72,17.40,['Mahligai','Idaman.']),('Jom kita masuk tour',17.56,18.72,[]),
 ('dalam rumah banglo ni.',18.72,19.80,[]),('Jom!',19.80,20.45,['Jom!'])]
G=[dict(kind='hook',t1='BANGLO MODEN KLASIK',t2='BERMULA',t3='RM280,000!',src=[0.03,3.80] if VAR=='A' else [B0,B0+4.0])]
G+=[dict(kind='sub',t1=w,hl=hl,src=[a,b]) for w,a,b,hl in WORDS]
# Opening B order (no overlap): hook 0-4 s -> 3D perspective ~4 s -> En. Hanif / location -> specs (after talk)
G+=([dict(kind='img3d',t1='Perspektif 3D',src=[B0+4.0,B0+7.7])] if VAR=='B' else [])
G+=[dict(kind='info',t1='En. Hanif',t2='Tanah Merah, Kelantan',src=[8.05,12.6] if VAR=='A' else [B0+8.25,TALK_END-0.15]),
    dict(kind='spec',t1='1,520 KPS',t2='4 Bilik Tidur',t3='3 Bilik Air',src=[20.9,29.7])]
ROOMS=[('Entrance',"15’ × 6’",30.45,34.65),('Ruang Tamu',"15’ × 16’",37.55,42.75),('Ruang Keluarga',"12’ × 19’",47.4,51.6),
 ('Bilik Tidur Utama',"15’ × 18’",59.0,63.6),('Bilik Air 1',"5’ × 7’",70.95,75.35),('Bilik Tidur 2',"11’ × 12’",89.2,94.0),
 ('Bilik Air 2',"5’ × 7’",101.3,106.4),('Bilik Tidur 3',"11’ × 11’",112.45,116.85),('Bilik Tidur 4',"12’ × 11’",123.45,127.85),
 ('Ruang Dapur',"13’ × 11’",139.6,144.6),('Wash Tiles',"6’ × 5’",149.3,153.4),('Bilik Air 3',"7’ × 5’",155.05,159.2)]
G+=[dict(kind='room',t1=n,t2=d_,src=[a,b]) for n,d_,a,b in ROOMS]
G+=[dict(kind='feat',t1='Dibina oleh',t2='MAHLIGAI IDAMAN',src=[168.2,174.4])]
for g in G: g['out']=[round(o(g['src'][0]),3),round(o(g['src'][1]),3)]
P['graphics']=G
json.dump(P,open(f'plan_h{VAR}{TAG}.json','w'),ensure_ascii=False,indent=1)
print('TOTAL',P['total_out'],P['check'])
for s in P['segments']: print(f"{s['src'][0]:7.2f}-{s['src'][1]:7.2f} {s['speed']:.1f}x -> {s['out'][0]:6.2f}-{s['out'][1]:6.2f}  {s['label']}")
for g in G: print(g['kind'],g.get('t1'),g['out'])
if len(sys.argv)>2:   # diagnostics: continuous speed curve in output time
    vv=np.interp(np.arange(0,tau[-1],1/30),tau,v[:len(tau)]); np.save(f'../speed_curve{TAG}.npy',vv)
    print('max dv/frame',np.abs(np.diff(vv)).max().round(4),'max',vv.max().round(3))
