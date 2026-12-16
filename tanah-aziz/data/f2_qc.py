# Fasa 2 QC: lembaran semakan daripada render pratonton penuh. Guna: python3 f2_qc.py <video.mp4>
import cv2, numpy as np, json, subprocess, sys, os
sys.path.insert(0,'data'); from f2_render import SHOTS, CL, VF, R, overlay_map
OVM,_=overlay_map(0,int(sys.argv[2]) if len(sys.argv)>2 else 1602)
V=sys.argv[1]; O=sys.argv[3] if len(sys.argv)>3 else 'renders/fasa2/qc'; os.makedirs(O,exist_ok=True)
cap=cv2.VideoCapture(V)
_MP=os.environ.get('PETA')   # V4.1: titik sampel QC (masa V4) dipetakan ke garis masa baharu
_P=np.array(json.load(open(_MP))['pts']) if _MP else None
def fr(t,mp=True):
    if mp and _P is not None: t=float(np.interp(t,_P[:,0],_P[:,1]))
    cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(t*25))); ok,f=cap.read(); return f
def lab(img,txt):
    img=img.copy(); cv2.rectangle(img,(0,0),(img.shape[1],34),(0,0,0),-1)
    cv2.putText(img,txt,(8,24),cv2.FONT_HERSHEY_SIMPLEX,0.62,(255,255,255),1,cv2.LINE_AA); return img
def sheet(ts,name,w=360,cols=6,cap_fn=lambda t:f'{t:.2f}s',mp=True):
    tiles=[lab(cv2.resize(fr(t,mp),(w,int(w*16/9)),interpolation=cv2.INTER_AREA),cap_fn(t)) for t in ts]
    while len(tiles)%cols: tiles.append(np.zeros_like(tiles[0]))
    rows=[np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]; cv2.imwrite(f'{O}/{name}',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,90])
# 1 papan cerita dikemas kini: satu jubin setiap syot (titik tengah)
nm={'p':'Presenter','d':'Dron'}
sheet([ (s[1]+s[2])/2 for s in SHOTS],'TA-F2-PAPAN-CERITA.jpg',cap_fn=lambda t:next(f"{i+1}. {s[1]:.2f}-{s[2]:.2f} {s[3].get('c','P')}" for i,s in enumerate(SHOTS) if s[1]<=t<s[2]),mp=False)
# 2 hook + zon selamat thumbnail
def guides(f):
    g=f.copy(); cv2.rectangle(g,(96,260),(984,1500),(0,255,0),3); cv2.rectangle(g,(0,240),(1080,1680),(255,0,255),3)
    cv2.rectangle(g,(0,1540),(1080,1920),(0,0,255),3)
    for y,t,c in ((292,'zon teks selamat',(0,255,0)),(232,'potongan thumbnail 3:4',(255,0,255)),(1580,'UI bawah platform',(0,0,255))): cv2.putText(g,t,(110,y),cv2.FONT_HERSHEY_SIMPLEX,1.1,c,2,cv2.LINE_AA)
    return g
hk=[fr(t) for t in (0.3,1.0,2.0,2.7,3.5,3.95)]
cv2.imwrite(f'{O}/TA-F2-HOOK-SKRIN.jpg',np.hstack([lab(cv2.resize(h,(360,640)),f'{t}s') for h,t in zip(hk,(0.3,1.0,2.0,2.7,3.5,3.95))]))
cov=fr(3.0); cv2.imwrite(f'{O}/TA-F2-COVER-THUMBNAIL.jpg',cov,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite(f'{O}/TA-F2-COVER-ZON-SELAMAT.jpg',np.hstack([cv2.resize(guides(cov),(540,960)),cv2.resize(guides(fr(1.5)),(540,960)),
            cv2.resize(cv2.copyMakeBorder(cov[240:1680],0,0,0,0,cv2.BORDER_CONSTANT),(540,720)).__array__() if False else np.vstack([cv2.resize(cov[240:1680],(540,720)),np.zeros((240,540,3),np.uint8)])]))
# 3 topeng (masking): presenter di hadapan kad/panel
sheet([15.04,16.04,17.44,18.74,21.44,24.04,35.24,36.34,37.44,38.94,62.04,63.34],'TA-F2-MASKING.jpg')
crops=[cv2.resize(fr(t)[150:1000,60:1020],(480,425)) for t in (16.04,24.04,36.34,63.34)]
cv2.imwrite(f'{O}/TA-F2-MASKING-ZOOM.jpg',np.hstack(crops))
# 5 grafik harga/hartanah, 6 kemudahan
sheet([21.64,24.34,26.74,28.04,32.04,33.44,35.44,36.34],'TA-F2-GRAFIK-HARGA-HARTANAH.jpg',cols=4)
sheet([43.84,46.64,47.84,50.44,53.84,56.44],'TA-F2-GRAFIK-KEMUDAHAN.jpg',cols=6)
sheet([61.74,62.24,62.94,63.84],'TA-F2-CTA.jpg',cols=4)
sheet([4.9,5.4,5.95,6.5,6.9,7.25],'TA-F2-KINETIK.jpg',cols=6)
# 7 subtitle: setiap cue, ukur kotak teks putih/kuning
cues=json.load(open('work/f2/cues.json')); rows=[]; tl=[]
for c in cues:
    t=(c['s']+c['e'])/2; f=fr(t,False); k=int(round(t*25))
    al=cv2.imread(OVM[('f',k)],cv2.IMREAD_UNCHANGED)[:,:,3]; m=al[1000:1700]>128   # lapisan hadapan = subtitle sahaja di zon ini
    rs=np.where(m.sum(1)>0)[0]; xs=np.where(m.sum(0)>0)[0]; lines=0
    if len(rs): lines=1+int((np.diff(rs)>8).sum())
    rows.append(dict(t=c['t'],mula=c['s'],tamat=c['e'],tengah=round(t,2),baris=lines,x0=int(xs.min()),x1=int(xs.max()),y0=int(1000+rs.min()),y1=int(1000+rs.max())))
    tl.append(lab(cv2.resize(f[1100:1600],(540,250)),f"{c['s']:.2f} {c['t'][:40]}"))
json.dump(rows,open(f'{O}/subtitle_semakan.json','w'),indent=1,ensure_ascii=False)
while len(tl)%4: tl.append(np.zeros_like(tl[0]))
cv2.imwrite(f'{O}/TA-F2-SUBTITLE-SEMUA.jpg',np.vstack([np.hstack(tl[i:i+4]) for i in range(0,len(tl),4)]),[cv2.IMWRITE_JPEG_QUALITY,88])
print('subtitle',max(r['baris'] for r in rows),min(r['x0'] or 999 for r in rows),max(r['x1'] or 0 for r in rows),min(r['y0'] or 9999 for r in rows),max(r['y1'] or 0 for r in rows))
