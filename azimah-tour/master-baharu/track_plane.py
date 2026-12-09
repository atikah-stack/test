# Planar (homography) tracking of the imprint-concrete floor on the client's master (proxy = every master frame, 0.5 scale).
import cv2, numpy as np, json
pn=np.loadtxt('../pts.txt'); fi=lambda t:int(round(np.interp(t,pn,np.arange(len(pn)))))
T0,T1,TA=8.80,10.00,9.379; i0,i1,ia=fi(T0),fi(T1),fi(TA)
cap=cv2.VideoCapture('../proxy.mp4'); fr={}; i=0
while i<=i1:
    ok,f=cap.read()
    if not ok: break
    if i>=i0: fr[i]=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    i+=1
S=2.0; H_,W_=fr[ia].shape
def floor_mask(g):  # floor = lower part of frame (imprint pattern); exclude top 62%
    m=np.zeros_like(g); m[int(H_*0.63):,:]=255; return m
def step(a,b):
    p=cv2.goodFeaturesToTrack(fr[a],600,0.01,8,mask=floor_mask(fr[a]))
    q,st,_=cv2.calcOpticalFlowPyrLK(fr[a],fr[b],p,None,winSize=(31,31),maxLevel=4)
    r,st2,_=cv2.calcOpticalFlowPyrLK(fr[b],fr[a],q,None,winSize=(31,31),maxLevel=4)
    fb=np.linalg.norm(p-r,axis=2).ravel(); ok=(st.ravel()==1)&(st2.ravel()==1)&(fb<0.7)
    H,inl=cv2.findHomography(p[ok],q[ok],cv2.RANSAC,1.5)
    e=np.linalg.norm(cv2.perspectiveTransform(p[ok][inl.ravel()==1],H)-q[ok][inl.ravel()==1],axis=2)
    return H,int(ok.sum()),float(inl.mean()),float(np.median(e))
Hs={ia:np.eye(3)}; stats=[]
for a in range(ia,i1):   H,n,r,e=step(a,a+1); Hs[a+1]=H@Hs[a]; stats.append((a+1,n,r,e))
for a in range(ia,i0,-1):H,n,r,e=step(a,a-1); Hs[a-1]=H@Hs[a]; stats.append((a-1,n,r,e))
# drift check: chained H vs direct anchor->frame matching at the window ends (ORB + RANSAC)
orb=cv2.ORB_create(3000); kA,dA=orb.detectAndCompute(fr[ia],floor_mask(fr[ia])); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
cx,cy=520/S,1360/S; rx,ry=78/S,26/S
ang=np.linspace(0,2*np.pi,49)[:-1]; ell=np.stack([cx+rx*np.cos(ang),cy+ry*np.sin(ang)],1).reshape(-1,1,2).astype(np.float32)
drift={}
for j in sorted(Hs):
    if abs(j-ia)<8: continue
    if j not in (min(Hs),max(Hs)) and (j-ia)%10: continue
    kB,dB=orb.detectAndCompute(fr[j],floor_mask(fr[j])); m=bf.match(dA,dB)
    P=np.float32([kA[x.queryIdx].pt for x in m]); Q=np.float32([kB[x.trainIdx].pt for x in m])
    Hd,_=cv2.findHomography(P,Q,cv2.RANSAC,2.0)
    c=np.float32([[[cx,cy]]]); drift[j]=float(np.linalg.norm(cv2.perspectiveTransform(c,Hs[j])-cv2.perspectiveTransform(c,Hd))*S)
out={}
for j in sorted(Hs):
    E=cv2.perspectiveTransform(ell,Hs[j]).reshape(-1,2)*S; C=cv2.perspectiveTransform(np.float32([[[cx,cy]]]),Hs[j]).reshape(2)*S
    out[j]=dict(c=C.round(1).tolist(),ell=E.round(1).tolist())
json.dump(dict(i0=min(Hs),anchor=ia,frames={str(k):v for k,v in out.items()},drift_px=drift),open('plane_imprint.json','w'))
st=np.array([s[1:] for s in stats]); print('frames',len(Hs),'features min',st[:,0].min(),'inlier min %.2f'%st[:,1].min(),'reproj med max %.3f px(proxy)'%st[:,2].max())
print('drift vs direct match (full-res px):',{k:round(v,1) for k,v in drift.items()})
C=np.array([v['c'] for v in out.values()]); E=np.concatenate([v['ell'] for v in out.values()]); print('centre x',C[:,0].min(),C[:,0].max(),'y',C[:,1].min(),C[:,1].max(),'ellipse y max',E[:,1].max())
# visual check strip
ks=sorted(Hs)[::max(1,len(Hs)//6)][:6]; ims=[]
for j in ks:
    im=cv2.cvtColor(fr[j],cv2.COLOR_GRAY2BGR); cv2.polylines(im,[(np.array(out[j]['ell'])/S).astype(np.int32)],True,(0,210,255),2); ims.append(im)
cv2.imwrite('../t2/plane.jpg',np.hstack(ims))
