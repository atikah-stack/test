import cv2, numpy as np, sys
REF=cv2.imread('assets/src/rujukan-landmark-9x16.png'); RG=cv2.cvtColor(REF,cv2.COLOR_BGR2GRAY)
sift=cv2.SIFT_create(15000); kr,dr=sift.detectAndCompute(RG,None); fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=96))
cap=cv2.VideoCapture('assets/src/jalan-utama-ke-tanah.mov'); vis=REF.copy(); tiles=[]
for k in [0,42,84,126,168,210]:
    cap.set(1,k); ok,f=cap.read(); s=941/f.shape[1]*1.3; fs=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    kf,df=sift.detectAndCompute(cv2.cvtColor(fs,cv2.COLOR_BGR2GRAY),None)
    m=[a for a,b in fl.knnMatch(df,dr,k=2) if a.distance<0.75*b.distance]
    A=np.float32([kf[a.queryIdx].pt for a in m]); B=np.float32([kr[a.trainIdx].pt for a in m])
    H,msk=cv2.findHomography(A,B,cv2.RANSAC,6.0); msk=msk.ravel()>0
    h,w=fs.shape[:2]; c=cv2.perspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]])[None],H)[0]
    col=tuple(int(x) for x in np.random.RandomState(k).randint(60,255,3))
    cv2.polylines(vis,[c.astype(np.int32)],True,col,3)
    for p in B[msk]: cv2.circle(vis,tuple(int(v) for v in p),4,col,-1)
    cv2.putText(vis,str(k),tuple(int(v) for v in c[0]),0,1,col,2)
    t=cv2.resize(fs,(270,480)); cv2.putText(t,f'{k} inl {msk.sum()}',(8,30),0,0.8,(0,255,255),2); tiles.append(t)
cv2.imwrite('work/f2l/ju_on_ref.jpg',np.hstack([cv2.resize(vis,(540,960)),np.vstack([np.hstack(tiles[:3]),np.hstack(tiles[3:])])]))
