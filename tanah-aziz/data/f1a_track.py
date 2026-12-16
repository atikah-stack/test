# Penjejakan satah tanah: KLT bingkai-ke-bingkai dalam kawasan sekitar lot, homografi RANSAC dirantai dari sauh.
# Semakan hanyut: padanan SIFT terus bingkai-sauh -> bingkai k (kawasan sama) setiap N bingkai.
import cv2, numpy as np, json, sys
P=np.float32(json.load(open('data/pt9324_ref.json'))['bucu_px'])
def frames(fn):
    cap=cv2.VideoCapture('assets/src/'+fn); out=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        out.append(f)
    return out
def region(poly,shape,k=1.9):
    c=poly.mean(0); q=(c+(poly-c)*k).astype(np.int32)
    m=np.zeros(shape[:2],np.uint8); cv2.fillPoly(m,[q],255); return m
def f2f(a,b,mask):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    p=cv2.goodFeaturesToTrack(ga,1500,0.01,8,mask=mask)
    if p is None or len(p)<30: return None,0
    q,st,_=cv2.calcOpticalFlowPyrLK(ga,gb,p,None,winSize=(31,31),maxLevel=4)
    r,st2,_=cv2.calcOpticalFlowPyrLK(gb,ga,q,None,winSize=(31,31),maxLevel=4)
    ok=(st.ravel()==1)&(st2.ravel()==1)&(np.linalg.norm(r-p,axis=2).ravel()<1.0)
    if ok.sum()<20: return None,0
    H,inl=cv2.findHomography(p[ok],q[ok],cv2.RANSAC,2.0)
    return H,int(inl.sum())
def direct(a,b,mask,s=0.5):
    det=cv2.SIFT_create(6000)
    A=cv2.resize(a,None,fx=s,fy=s); B=cv2.resize(b,None,fx=s,fy=s); m=cv2.resize(mask,None,fx=s,fy=s)
    k1,d1=det.detectAndCompute(cv2.cvtColor(A,cv2.COLOR_BGR2GRAY),m); k2,d2=det.detectAndCompute(cv2.cvtColor(B,cv2.COLOR_BGR2GRAY),None)
    if d1 is None or d2 is None: return None,0
    gd=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,k=2) if x.distance<0.75*y.distance]
    if len(gd)<12: return None,0
    src=np.float32([k1[x.queryIdx].pt for x in gd])/s; dst=np.float32([k2[x.trainIdx].pt for x in gd])/s
    H,inl=cv2.findHomography(src,dst,cv2.RANSAC,3.0); return H,int(inl.sum())
def track(fn,a_idx,Ha,i0,i1,chk=25):
    F=frames(fn); res={a_idx:dict(H=Ha.tolist(),inl=-1)}
    for direction in (1,-1):
        H=Ha.copy(); i=a_idx
        rng=range(a_idx+1,i1+1) if direction==1 else range(a_idx-1,i0-1,-1)
        for j in rng:
            poly=cv2.perspectiveTransform(P[None],H)[0]
            Hf,n=f2f(F[i],F[j],region(poly,F[i].shape))
            if Hf is None: print('gagal',j); break
            H=Hf@H; i=j; res[j]=dict(H=H.tolist(),inl=n)
    # semakan hanyut
    drift={}
    for j in sorted(res):
        if j==a_idx or (j-a_idx)%chk: continue
        poly=cv2.perspectiveTransform(P[None],Ha)[0]
        Hd,n=direct(F[a_idx],F[j],region(poly,F[a_idx].shape))
        if Hd is None: drift[j]=None; continue
        pc=cv2.perspectiveTransform(P[None],np.array(res[j]['H']))[0]; pd=cv2.perspectiveTransform(P[None],Hd@Ha)[0]
        drift[j]=dict(inl=n,max_px=float(np.linalg.norm(pc-pd,axis=1).max()),mean_px=float(np.linalg.norm(pc-pd,axis=1).mean()))
    return F,res,drift
if __name__=='__main__':
    fn=sys.argv[1]; A=json.load(open(sys.argv[2])); i0,i1=int(sys.argv[3]),int(sys.argv[4])
    F,res,drift=track(fn,A['idx'],np.array(A['H']),i0,i1)
    for j,d in drift.items(): print('hanyut',j,d)
    json.dump(dict(fn=fn,anchor=A['idx'],track={str(k):v for k,v in res.items()},drift={str(k):v for k,v in drift.items()}),open(f'work/f1a/track_{fn[:9]}.json','w'))
