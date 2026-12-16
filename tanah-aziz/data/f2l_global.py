# Unjuran pin landmark ke bingkai jalan-utama melalui homografi global (rujukan->bingkai), dengan visual semakan.
import cv2, numpy as np, json
REF=cv2.imread('assets/src/rujukan-landmark-9x16.png'); RG=cv2.cvtColor(REF,cv2.COLOR_BGR2GRAY)
PINS={'jalan':(77,594),'pantai':(748,517),'lot':(474,1101)}
sift=cv2.SIFT_create(20000); kr,dr=sift.detectAndCompute(RG,None); fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=96))
cap=cv2.VideoCapture('assets/src/jalan-utama-ke-tanah.mov'); tiles=[]; res={}
for k in range(0,380,24):
    cap.set(1,k); ok,f=cap.read(); s=941/1080*1.5; fs=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    kf,df=sift.detectAndCompute(cv2.cvtColor(fs,cv2.COLOR_BGR2GRAY),None)
    m=[a for a,b in fl.knnMatch(df,dr,k=2) if a.distance<0.75*b.distance]
    A=np.float32([kf[a.queryIdx].pt for a in m])/s; B=np.float32([kr[a.trainIdx].pt for a in m])
    H,msk=cv2.findHomography(B,A,cv2.RANSAC,8.0); ni=int(msk.sum()); v=f.copy(); row={'inl':ni}
    for a,b in zip(A[msk.ravel()>0],B[msk.ravel()>0]): cv2.circle(v,tuple(int(x) for x in a),6,(0,255,0),-1)
    for nm,p in PINS.items():
        q=cv2.perspectiveTransform(np.float32([[p]]),H)[0,0]; row[nm]=[float(q[0]),float(q[1])]
        if -200<q[0]<1280 and -200<q[1]<2120: cv2.circle(v,(int(q[0]),int(q[1])),18,(0,0,255),5); cv2.putText(v,nm,(int(q[0])+20,int(q[1])),0,2,(0,0,255),4)
    cv2.putText(v,f'{k} inl {ni}',(20,80),0,2.5,(0,255,255),5); tiles.append(cv2.resize(v,(270,480))); res[k]=row; print(k,row)
while len(tiles)%8: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('work/f2l/ju_pins.jpg',np.vstack([np.hstack(tiles[i:i+8]) for i in range(0,len(tiles),8)]))
