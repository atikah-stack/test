# Lembaran pengesahan: (1) padanan landmark rujukan 9:16 <-> dron JU, (2) kestabilan sempadan 4B3E dalam segmen yang digunakan.
import cv2, numpy as np, json
O='renders/fasa2/qc'
REF=cv2.imread('assets/src/rujukan-landmark-9x16.png'); T=json.load(open('work/f2l/track_landmark.json'))
cap=cv2.VideoCapture('assets/src/jalan-utama-ke-tanah.mov')
def fr(k): cap.set(1,k); return cap.read()[1]
r=REF.copy()
for nm,(x,y),c in (('JALAN UTAMA (pin rujukan)',(77,594),(0,0,255)),('PANTAI (pin rujukan)',(748,517),(0,0,255))): cv2.circle(r,(x,y),14,c,4)
tiles=[cv2.resize(r,(540,960))]
for nm,k,dy in (('jalan',0,0),('jalan',60,0),('jalan',110,0),('pantai',270,-12),('pantai',330,-12),('pantai',375,-12)):
    f=fr(k); p=T[nm][str(k)]; x,y=int(p['x']),int(p['y']+dy); cv2.circle(f,(x,y),16,(0,0,255),5)
    y0=0; c=f[y0:y0+960,:].copy(); cv2.putText(c,f'{nm} JU bingkai {k}',(20,940),0,1.6,(0,255,255),4); tiles.append(cv2.resize(c,(540,480)))
top=np.hstack([tiles[0],np.vstack([np.hstack(tiles[1:4][:2]),np.hstack([tiles[3],tiles[4]])]),np.vstack([tiles[5],tiles[6]])])
cv2.imwrite(f'{O}/TA-F2-LANDMARK-PENGESAHAN.jpg',top,[cv2.IMWRITE_JPEG_QUALITY,90])
# kestabilan jejak landmark (jitter 2nd-difference, px)
st={}
for nm,(a,b) in (('jalan',(0,125)),('pantai',(250,379))):
    P=np.array([[T[nm][str(k)]['x'],T[nm][str(k)]['y']] for k in range(a,b+1)]); d2=np.linalg.norm(P[2:]-2*P[1:-1]+P[:-2],axis=1)
    st[nm]=dict(bingkai=[a,b],jitter_median_px=round(float(np.median(d2)),2),jitter_p95_px=round(float(np.percentile(d2,95)),2),inlier_min=min(T[nm][str(k)]['inl'] for k in range(a,b+1) if T[nm][str(k)]['inl']))
VF=np.load('work/f1a/VF_copy_4B3E.npy')
for nm,(a,b,s) in (('panel_14.04-18.92',(0,244,1)),('penuh_24.48-28.64',(180,388,1))):
    P=VF[a:b+1]; d2=np.linalg.norm(P[2:]-2*P[1:-1]+P[:-2],axis=2)
    st['sempadan_'+nm]=dict(bingkai=[a,b],jitter_median_px=round(float(np.median(d2)),2),jitter_p95_px=round(float(np.percentile(d2,95)),2),jitter_maks_px=round(float(d2.max()),2))
json.dump(st,open(f'{O}/jejak_kestabilan.json','w'),indent=1); print(json.dumps(st,indent=1))
