# Semakan bebas sauh: padanan terus rujukan->bingkai k (SIFT ROI) dibanding poligon jejak VF[k]
import cv2, numpy as np, json, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'data'); from f1a_anchor import anchor, grab, P
fn='copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV'; V=np.load('work/f1a/VF_copy_4B3E.npy')
def job(k):
    fr=grab(fn,k); w=V[k][:,0].max()-V[k][:,0].min(); s=0.3*405/w  # skala ikut ketinggian
    best=None
    for ss in (s*0.85,s,s*1.15):
        r=anchor(fr,ss,thr=8.0)
        if best is None or r[1]>best[1]: best=r
    q=cv2.perspectiveTransform(P[None],best[0])[0]
    return k,best[1],best[3],np.linalg.norm(q-V[k],axis=1)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        R=list(ex.map(job,range(0,390,20)))
    for k,n,e,d in R: print(k,'inl',n,'medErr %.1f'%e,'beza bucu px',np.round(d,1))
    good=[d for k,n,e,d in R if n>=20]
    print('bingkai dgn inlier>=20:',len(good),'median beza bucu %.1f px'%np.median(np.concatenate(good)) if good else '')
