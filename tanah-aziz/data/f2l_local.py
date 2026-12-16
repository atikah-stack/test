# Unjuran titik landmark (pin imej rujukan 9:16) ke bingkai dron melalui homografi tempatan (padanan berhampiran pin sahaja).
import cv2, numpy as np, json, sys
REF=cv2.imread('assets/src/rujukan-landmark-9x16.png'); RG=cv2.cvtColor(REF,cv2.COLOR_BGR2GRAY)
PINS={'jalan':(77,594),'pantai':(748,517),'lot':(474,1101)}
sift=cv2.SIFT_create(20000); kr,dr=sift.detectAndCompute(RG,None); KR=np.float32([k.pt for k in kr])
fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=96))
clip=sys.argv[1]; step=int(sys.argv[2]) if len(sys.argv)>2 else 10
cap=cv2.VideoCapture('assets/src/'+clip); n=int(cap.get(7)); res={}
for k in range(0,n,step):
    cap.set(1,k); ok,f=cap.read()
    if not ok: break
    s=941/f.shape[1]*1.5; fs=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    kf,df=sift.detectAndCompute(cv2.cvtColor(fs,cv2.COLOR_BGR2GRAY),None)
    m=[a for a,b in fl.knnMatch(df,dr,k=2) if a.distance<0.8*b.distance]
    A=np.float32([kf[a.queryIdx].pt for a in m])/s; B=np.float32([kr[a.trainIdx].pt for a in m]); row={}
    for nm,p in PINS.items():
        sel=np.linalg.norm(B-np.float32(p),axis=1)<230
        if sel.sum()<10: continue
        H,msk=cv2.findHomography(B[sel],A[sel],cv2.RANSAC,4.0/s)
        if H is None or msk.sum()<10: continue
        q=cv2.perspectiveTransform(np.float32([[p]]),H)[0,0]
        # residu median inlier (piksel bingkai)
        pr=cv2.perspectiveTransform(B[sel][msk.ravel()>0][None],H)[0]; e=np.median(np.linalg.norm(pr-A[sel][msk.ravel()>0],axis=1))
        if 0<=q[0]<f.shape[1] and 0<=q[1]<f.shape[0]: row[nm]=dict(x=round(float(q[0]),1),y=round(float(q[1]),1),inl=int(msk.sum()),err=round(float(e),2))
    res[k]=row; print(k,row,flush=True)
json.dump(res,open(f'work/f2l/local_{clip[:12]}.json','w'))
