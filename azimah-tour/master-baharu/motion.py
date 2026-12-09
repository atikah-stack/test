# camera motion seen by the viewer per OUTPUT frame (median LK flow, full-res px/frame), computed on the proxy
import cv2,numpy as np,json
sel=np.load('sel_m.npy'); cap=cv2.VideoCapture('../proxy.mp4'); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(270,480)))
yy,xx=np.mgrid[20:460:20,15:260:20]; P0=np.stack([xx.ravel(),yy.ravel()],1).astype(np.float32).reshape(-1,1,2)
def mv(a,b):
    if a==b: return 0.0
    q,st,_=cv2.calcOpticalFlowPyrLK(fr[a],fr[b],P0,None,winSize=(21,21),maxLevel=3); d=np.linalg.norm((q-P0).reshape(-1,2)[st.ravel()==1],axis=1)
    return float(np.median(d))*4
M=[0.0]+[mv(int(sel[n-1]),int(sel[n])) for n in range(1,len(sel))]
np.save('motion_out.npy',np.array(M)); print('frames',len(M),'median',np.median(M),'p90',np.percentile(M,90))
