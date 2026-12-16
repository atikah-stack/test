# Jejak titik landmark dalam jalan-utama-ke-tanah.mov: KLT tempatan (tetingkap r=320) + afin separa RANSAC, ke depan dan ke belakang dari bingkai sauh.
import cv2, numpy as np, json
cap=cv2.VideoCapture('assets/src/jalan-utama-ke-tanah.mov'); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY))
N=len(F); print('bingkai',N)
def step(a,b,p,r=320):
    m=np.zeros_like(F[a]); cv2.circle(m,(int(p[0]),int(max(p[1],0))),r,255,-1)
    pts=cv2.goodFeaturesToTrack(F[a],400,0.01,8,mask=m)
    if pts is None or len(pts)<8: return None,0
    nx,st,_=cv2.calcOpticalFlowPyrLK(F[a],F[b],pts,None,winSize=(31,31),maxLevel=4)
    bk,st2,_=cv2.calcOpticalFlowPyrLK(F[b],F[a],nx,None,winSize=(31,31),maxLevel=4)
    good=(st.ravel()==1)&(st2.ravel()==1)&(np.linalg.norm((bk-pts).reshape(-1,2),axis=1)<1.0)
    if good.sum()<8: return None,int(good.sum())
    M,inl=cv2.estimateAffinePartial2D(pts[good],nx[good],method=cv2.RANSAC,ransacReprojThreshold=1.5)
    return (M@np.array([p[0],p[1],1.0])),int(inl.sum())
def track(anchor,p0,lo,hi):
    P={anchor:list(map(float,p0))}; Q={anchor:0}
    for rng in (range(anchor,hi),range(anchor,lo,-1)):
        for a in rng:
            b=a+1 if rng.step==1 else a-1
            q,n=step(a,b,P[a])
            if q is None: break
            P[b]=[float(q[0]),float(q[1])]; Q[b]=n
    return {k:dict(x=round(P[k][0],2),y=round(P[k][1],2),inl=Q[k]) for k in sorted(P)}
out={'jalan':track(48,(746,125),0,170),'pantai':track(340,(560,120),240,N-1)}
for k,v in out.items(): ks=sorted(v); print(k,ks[0],ks[-1],min(x['inl'] for x in v.values() if x['inl']), v[ks[0]], v[ks[-1]])
json.dump(out,open('work/f2l/track_landmark.json','w'))
