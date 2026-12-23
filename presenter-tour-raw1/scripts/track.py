# Track the house (similarity transform per frame vs frame 0) for parallax/anchoring the floating plan.
import cv2,numpy as np,json,sys
cap=cv2.VideoCapture(sys.argv[1]); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY))
mask=np.zeros_like(fr[0]); mask[680:1400,60:1040]=255           # house + fence region
p0=cv2.goodFeaturesToTrack(fr[0],600,0.01,8,mask=mask); res=[[1,0,0,0]]; pts=p0; prev=fr[0]; M=np.eye(3)
for k in range(1,len(fr)):
    p1,st,_=cv2.calcOpticalFlowPyrLK(prev,fr[k],pts,None,winSize=(31,31),maxLevel=4)
    good=st.ravel()==1; A,inl=cv2.estimateAffinePartial2D(pts[good],p1[good],method=cv2.RANSAC,ransacReprojThreshold=2)
    M=np.vstack([A,[0,0,1]])@M; s=float(np.hypot(M[0,0],M[1,0])); res.append([s,float(np.degrees(np.arctan2(M[1,0],M[0,0]))),float(M[0,2]),float(M[1,2])])
    pts=p1[good].reshape(-1,1,2); prev=fr[k]
    if len(pts)<250:
        n=cv2.goodFeaturesToTrack(fr[k],600,0.01,8,mask=mask); pts=np.vstack([pts,n])
r=np.array(res); json.dump(dict(M=[[float(v) for v in row] for row in r]),open(sys.argv[2],'w'))
# house centre motion: map point (540,1000)
c=[(row[0]*(np.cos(np.radians(row[1]))*540-np.sin(np.radians(row[1]))*1000)+row[2], row[0]*(np.sin(np.radians(row[1]))*540+np.cos(np.radians(row[1]))*1000)+row[3]) for row in r]
c=np.array(c); print('frames',len(r),'scale %.3f->%.3f rot %.2f deg  centre dx %.0f dy %.0f'%(r[0,0],r[-1,0],r[-1,1],c[-1,0]-c[0,0],c[-1,1]-c[0,1]))
