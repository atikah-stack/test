# Sauh tidak langsung: rujukan -> 4B3E(k) [disahkan] -> klip sasaran, SIFT+CLAHE berbilang skala.
import cv2, numpy as np, json, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'data'); from f1a_track import P
B4='copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV'; VF=np.load('work/f1a/VF_copy_4B3E.npy')
def grab(fn,i):
    cap=cv2.VideoCapture('assets/src/'+fn); cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); return f
def prep(f,s):
    g=cv2.cvtColor(cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    return cv2.createCLAHE(3.0,(8,8)).apply(g)
def H4(k): return cv2.findHomography(P,VF[k].astype(np.float32))[0]
def job(a):
    fn,i=a; f=grab(fn,i)
    if f is None: return fn,i,None
    det=cv2.SIFT_create(8000); bm=cv2.BFMatcher(); best=None
    tk=det.__class__
    for k in (0,130,260,389):
        b=grab(B4,k); kb,db=det.detectAndCompute(prep(b,0.5),None)
        for s in (0.25,0.4,0.6):
            kt,dt=det.detectAndCompute(prep(f,s),None)
            if dt is None: continue
            gd=[x for x,y in bm.knnMatch(db,dt,k=2) if x.distance<0.75*y.distance]
            if len(gd)<10: continue
            src=np.float32([kb[x.queryIdx].pt for x in gd])/0.5; dst=np.float32([kt[x.trainIdx].pt for x in gd])/s
            H,inl=cv2.findHomography(src,dst,cv2.RANSAC,6.0)
            if H is None: continue
            # sokongan tempatan: inlier dalam 1.6x poligon lot (bingkai 4B3E)
            q=VF[k]; c=q.mean(0); R=np.linalg.norm(q-c,axis=1).max()*1.6
            sin=src[inl.ravel()==1]; near=int((np.linalg.norm(sin-c,axis=1)<R).sum())
            n=int(inl.sum())
            if best is None or near>best['near'] or (near==best['near'] and n>best['inl']):
                Hr=H@H4(k); poly=cv2.perspectiveTransform(P[None],Hr)[0]
                best=dict(k=k,s=s,inl=n,near=near,tot=len(gd),H=Hr.tolist(),poly=poly.tolist())
    return fn,i,best
if __name__=='__main__':
    J=json.loads(sys.argv[1]); jobs=[(fn,i) for fn,L in J.items() for i in L]
    out={}
    with ProcessPoolExecutor(4) as ex:
        for fn,i,b in ex.map(job,jobs):
            out.setdefault(fn,{})[i]=b
            print(fn[:10],i,None if not b else (b['k'],b['s'],b['inl'],b['near'],b['tot'],np.round(b['poly'],0).astype(int).tolist()),flush=True)
    old={}
    try: old=json.load(open('work/f1a/via4b.json'))
    except: pass
    for fn in out: old.setdefault(fn,{}).update({str(k):v for k,v in out[fn].items()})
    json.dump(old,open('work/f1a/via4b.json','w'))
