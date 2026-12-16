# Sauh tidak langsung kedua: rujukan -> DJI(k) [via 4B3E, inlier tinggi] -> klip serong. SIFT+CLAHE.
import cv2, numpy as np, json, sys
sys.path.insert(0,'data'); from f1a_track import P
from f1a_via4b import grab, prep
DJ='dji_fly_20261210_124150_0335_1796890071545_video_d_logm.mov'; J=json.load(open('work/f1a/via4b.json'))[DJ]
fn=sys.argv[1]; idxs=[int(x) for x in sys.argv[2].split(',')]
det=cv2.SIFT_create(10000); bm=cv2.BFMatcher()
for i in idxs:
    f=grab(fn,i); best=None
    for k in ('0','60','120','180','233'):
        b=grab(DJ,int(k)); kb,db=det.detectAndCompute(prep(b,0.35),None)
        for s in (0.35,0.5,0.7):
            kt,dt=det.detectAndCompute(prep(f,s),None)
            gd=[x for x,y in bm.knnMatch(db,dt,k=2) if x.distance<0.75*y.distance]
            if len(gd)<10: continue
            src=np.float32([kb[x.queryIdx].pt for x in gd])/0.35; dst=np.float32([kt[x.trainIdx].pt for x in gd])/s
            H,inl=cv2.findHomography(src,dst,cv2.RANSAC,6.0)
            if H is None: continue
            n=int(inl.sum())
            if best is None or n>best['inl']:
                Hr=H@np.array(J[k]['H']); best=dict(k=k,s=s,inl=n,tot=len(gd),H=Hr.tolist(),poly=cv2.perspectiveTransform(P[None],Hr)[0].tolist())
    print(i,best and (best['k'],best['s'],best['inl'],best['tot'],np.round(best['poly']).astype(int).tolist()))
    if best: json.dump(best,open(f'work/f1a/viadji_{fn[:9]}_{i}.json','w'))
