# global inter-frame motion on the 540x960 proxy: dx, dy (px @540), rotation (rad), scale
import cv2, numpy as np, json
cap=cv2.VideoCapture('../proxy.mp4'); prev=None; M=[]
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(270,480)),cv2.COLOR_BGR2GRAY)
    if prev is None: M.append([0,0,0,1,0]); prev=g; continue
    p0=cv2.goodFeaturesToTrack(prev,300,0.01,8)
    if p0 is None or len(p0)<20: M.append([0,0,0,1,0]); prev=g; continue
    p1,st,_=cv2.calcOpticalFlowPyrLK(prev,g,p0,None)
    a,inl=cv2.estimateAffinePartial2D(p0[st==1],p1[st==1],method=cv2.RANSAC,ransacReprojThreshold=2)
    if a is None: M.append([0,0,0,1,0])
    else:
        s=float(np.hypot(a[0,0],a[1,0])); r=float(np.arctan2(a[1,0],a[0,0]))
        M.append([float(a[0,2])*2,float(a[1,2])*2,r,s,int(inl.sum())])
    prev=g
np.save('motion.npy',np.array(M)); print(len(M))
