# Track callout anchor points (1080x1920 raw-frame coords) with local median LK flow on the 540x960 proxy.
import cv2, numpy as np, json
pts=np.loadtxt('../../azimah/drive/pts.txt')
CALL=[  # name, raw t0, raw t1, raw t_anchor, (x,y) at 1080 scale
 ("imprint",19.8,22.5,21.0,(520,1560)),
 ("landskap",8.4,13.0,11.0,(345,1010)),
 ("split",12.8,15.6,14.0,(700,830)),
]
cap=cv2.VideoCapture('../../azimah/proxy.mp4')
def gray(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); return cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
def step(g0,g1,p,R=70):
    m=np.zeros_like(g0); cv2.circle(m,(int(p[0]),int(p[1])),R,255,-1)
    f=cv2.goodFeaturesToTrack(g0,120,0.005,4,mask=m)
    if f is None or len(f)<6: return p
    f1,st,_=cv2.calcOpticalFlowPyrLK(g0,g1,f,None,winSize=(21,21),maxLevel=3)
    d=(f1-f)[st[:,0]==1].reshape(-1,2)
    return p+np.median(d,0) if len(d)>=4 else p
out={}
for name,t0,t1,ta,(x,y) in CALL:
    i0,i1,ia=[int(np.argmin(abs(pts-t))) for t in (t0,t1,ta)]
    P={ia:np.array([x/2,y/2],float)}
    for rng in (range(ia,i1),range(ia,i0,-1)):
        p=P[ia].copy(); g=gray(rng[0])
        for i in rng:
            j=i+1 if rng.step==1 else i-1; gj=gray(j); p=step(g,gj,p); P[j]=p.copy(); g=gj
    ks=sorted(P); out[name]=dict(i0=ks[0],xy=[(P[k]*2).round(1).tolist() for k in ks])
    print(name,ks[0],ks[-1],out[name]['xy'][0],out[name]['xy'][-1])
json.dump(out,open('track_new.json','w'))
