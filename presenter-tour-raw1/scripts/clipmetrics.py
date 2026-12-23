import cv2,numpy as np,sys
cap=cv2.VideoCapture(sys.argv[1]); prev=None; rows=[]; i=0
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); s=cv2.resize(g,(270,480))
    sh=cv2.Laplacian(cv2.resize(g,(540,960)),cv2.CV_64F).var(); lum=g.mean(); clip=(g>250).mean()*100
    if prev is not None:
        fl=cv2.calcOpticalFlowFarneback(prev,s,None,0.5,3,15,3,5,1.2,0); dx=np.median(fl[...,0])*4; dy=np.median(fl[...,1])*4
    else: dx=dy=0
    rows.append((i/60,dx,dy,sh,lum,clip)); prev=s; i+=1
r=np.array(rows)
# jitter = residual of dx/dy after 15-frame smoothing
k=np.ones(15)/15; jx=r[:,1]-np.convolve(r[:,1],k,'same'); jy=r[:,2]-np.convolve(r[:,2],k,'same')
print(f"{sys.argv[1].split('/')[-1]}: frames {len(r)}  jitter rms {np.sqrt((jx[8:-8]**2+jy[8:-8]**2).mean()):.2f}px/f")
for t0 in np.arange(0,r[-1,0],0.5):
    m=(r[:,0]>=t0)&(r[:,0]<t0+0.5)
    print(f"  {t0:4.1f}s dx {r[m,1].mean():6.2f} dy {r[m,2].mean():6.2f} sharp {r[m,3].mean():6.0f} luma {r[m,4].mean():5.1f} clip% {r[m,5].mean():4.1f}")
