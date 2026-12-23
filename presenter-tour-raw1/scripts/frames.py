# per-frame metrics from the proxy: cut score, luma, sharpness, global flow (pan dx, tilt dy, zoom/forward divergence)
import cv2,numpy as np,sys
cap=cv2.VideoCapture(sys.argv[1]); out=[]; prev=None; ph=None
H,W=240,135; yy,xx=np.mgrid[0:H,0:W]; cx,cy=(W-1)/2,(H-1)/2; rx,ry=xx-cx,yy-cy; rr=rx**2+ry**2+1e-6
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); s=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
    luma=float(g.mean()); sharp=float(cv2.Laplacian(cv2.resize(g,(270,480)),cv2.CV_64F).var())
    hist=cv2.calcHist([s],[0],None,[32],[0,256]).ravel(); hist/=hist.sum()
    if prev is None: dx=dy=dv=cut=0.0
    else:
        fl=cv2.calcOpticalFlowFarneback(prev,s,None,0.5,3,15,3,5,1.2,0)
        dx=float(np.median(fl[...,0])); dy=float(np.median(fl[...,1]))
        dv=float(np.median((fl[...,0]*rx+fl[...,1]*ry)/rr))     # >0 = expanding = moving forward
        cut=float(0.5*np.abs(hist-ph).sum())
    out.append((luma,sharp,dx,dy,dv,cut)); prev=s; ph=hist
np.save(sys.argv[2],np.array(out)); print(len(out))
