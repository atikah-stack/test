# Track callout anchors on the CLIENT MASTER frames (540x960 proxy, every master frame), coords at 1080x1920.
import cv2, numpy as np, json
pn=np.loadtxt('../pts.txt'); P=json.load(open('plan_m.json'))
ANCH={"LANDSKAP HALAMAN":(2.935,(345,1010)),"SPLIT-LEVEL":(5.436,(700,830)),"IMPRINT CONCRETE":(9.379,(520,1360))}
cap=cv2.VideoCapture('../proxy.mp4')
def gray(i): cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); return cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),f
def step(g0,g1,p,R=70):
    m=np.zeros_like(g0); cv2.circle(m,(int(p[0]),int(p[1])),R,255,-1)
    q=cv2.goodFeaturesToTrack(g0,120,0.005,4,mask=m)
    if q is None or len(q)<6: return p
    q1,st,_=cv2.calcOpticalFlowPyrLK(g0,g1,q,None,winSize=(21,21),maxLevel=3); dd=(q1-q)[st[:,0]==1].reshape(-1,2)
    return p+np.median(dd,0) if len(dd)>=4 else p
out={}; vis=[]
for g in P['graphics']:
    if g['kind']!='call': continue
    ta,(x,y)=ANCH[g['t2']]; ia=int(np.argmin(abs(pn-ta))); i0=int(np.argmin(abs(pn-g['master'][0])))-3; i1=int(np.argmin(abs(pn-g['master'][1])))+3
    T={ia:np.array([x/2,y/2],float)}
    for rng in (range(ia,i1),range(ia,i0,-1)):
        p=T[ia].copy(); gg,_=gray(rng[0])
        for i in rng:
            j=i+1 if rng.step==1 else i-1; gj,_=gray(j); p=step(gg,gj,p); T[j]=p.copy(); gg=gj
    ks=sorted(T); out[g['t2']]=dict(i0=ks[0],xy=[(T[k]*2).round(1).tolist() for k in ks])
    for k in (ks[0],ia,ks[-1]):
        _,fr=gray(k); fr=fr.copy(); cv2.circle(fr,(int(T[k][0]),int(T[k][1])),9,(0,255,255),3); vis.append(cv2.resize(fr,(180,320)))
json.dump(out,open('track_m.json','w')); cv2.imwrite('../t/trk.jpg',np.hstack(vis)); print({k:(v['i0'],len(v['xy'])) for k,v in out.items()})
