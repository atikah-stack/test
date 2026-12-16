# Padankan imej rujukan landmark 9:16 (baharu) dengan bingkai setiap klip dron (SIFT + RANSAC homografi).
import cv2, numpy as np, json, glob, sys
REF=cv2.imread('assets/src/rujukan-landmark-9x16.png'); RG=cv2.cvtColor(REF,cv2.COLOR_BGR2GRAY)
sift=cv2.SIFT_create(12000); kr,dr=sift.detectAndCompute(RG,None)
fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=64))
out={}
for p in sorted(glob.glob('assets/src/*.MOV')+glob.glob('assets/src/*.mov')):
    if 'presenter' in p or 'IMG_2825' in p: continue
    cap=cv2.VideoCapture(p); n=int(cap.get(7)); res=[]
    for k in np.linspace(0,n-1,10).astype(int):
        cap.set(1,k); ok,f=cap.read()
        if not ok: continue
        s=941/f.shape[1]*1.3; g=cv2.cvtColor(cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        kf,df=sift.detectAndCompute(g,None)
        m=[a for a,b in fl.knnMatch(df,dr,k=2) if a.distance<0.75*b.distance]
        inl=0
        if len(m)>=8:
            H,msk=cv2.findHomography(np.float32([kf[a.queryIdx].pt for a in m]),np.float32([kr[a.trainIdx].pt for a in m]),cv2.RANSAC,6.0)
            inl=int(msk.sum()) if msk is not None else 0
        res.append((int(k),len(m),inl))
    out[p.split('/')[-1]]=res; print(p.split('/')[-1][:20],res,flush=True)
json.dump(out,open('work/f2l/match.json','w'))
