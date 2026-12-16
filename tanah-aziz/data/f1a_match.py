# Fasa 1A langkah 2: padanan SIFT + homografi RANSAC setiap klip dron vs rujukan asal
import cv2, numpy as np, json, sys
from concurrent.futures import ProcessPoolExecutor
R='assets/src/rujukan-kedudukan-tanah.png'
P=np.float32(json.load(open('data/pt9324_ref.json'))['bucu_px'])
CEN=P.mean(0)
def refdesc():
    ref=cv2.imread(R); b,g,r=[ref[:,:,i].astype(int) for i in range(3)]
    m=np.where(((r>200)&(g<80)&(b<80))|((r>215)&(g>215)&(b>215)),0,255).astype(np.uint8)
    m=cv2.erode(m,np.ones((9,9),np.uint8))
    det=cv2.SIFT_create(20000)
    k,d=det.detectAndCompute(cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY),m)
    return np.float32([p.pt for p in k]),d
RK,RD=None,None
def init():
    global RK,RD; RK,RD=refdesc()
def match(fr):
    det=cv2.SIFT_create(12000); bm=cv2.BFMatcher()
    best=None
    for s in (0.2,0.3,0.45,0.65):
        f=cv2.resize(fr,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        k,d=det.detectAndCompute(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None)
        if d is None or len(k)<10: continue
        gd=[a for a,b in bm.knnMatch(RD,d,k=2) if a.distance<0.8*b.distance]
        if len(gd)<8: continue
        src=RK[[m.queryIdx for m in gd]]; dst=np.float32([k[m.trainIdx].pt for m in gd])/s
        H,inl=cv2.findHomography(src,dst,cv2.RANSAC,10.0)
        if H is None: continue
        n=int(inl.sum()); src_in=src[inl.ravel()==1]
        near=int((np.linalg.norm(src_in-CEN,axis=1)<180).sum())
        if best is None or n>best['inl']:
            best=dict(s=s,inl=n,near=near,H=H.tolist(),tot=len(gd))
    return best
def plaus(H,shape):
    if H is None: return False,None
    q=cv2.perspectiveTransform(P[None],np.float64(H))[0]
    h,w=shape[:2]
    convex=cv2.isContourConvex(np.float32(q))
    area=cv2.contourArea(np.float32(q))
    inside=np.all((q[:,0]>-0.1*w)&(q[:,0]<1.1*w)&(q[:,1]>-0.1*h)&(q[:,1]<1.1*h))
    return bool(convex and area>400 and inside),q.tolist()
def job(args):
    fn,idx=args
    cap=cv2.VideoCapture('assets/src/'+fn); cap.set(cv2.CAP_PROP_POS_FRAMES,idx); ok,fr=cap.read()
    if not ok: return fn,idx,None
    b=match(fr)
    if b: b['ok'],b['poly']=plaus(b['H'],fr.shape)
    return fn,idx,b
if __name__=='__main__':
    clips=json.load(open('work/f1a/clips.json'))
    jobs=[]
    for fn,c in clips.items():
        step=max(1,round(c['fps']*float(sys.argv[1]) if len(sys.argv)>1 else c['fps']*0.5))
        jobs+= [(fn,i) for i in range(0,c['n'],step)]+[(fn,c['n']-2)]
    out={}
    with ProcessPoolExecutor(4,initializer=init) as ex:
        for fn,idx,b in ex.map(job,jobs):
            out.setdefault(fn,{})[idx]=b
            print(fn[:12],idx,None if not b else (b['inl'],b['near'],b['s'],b['ok']),flush=True)
    json.dump(out,open('work/f1a/match.json','w'))
