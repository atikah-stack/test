# Sauh rujukan->bingkai: SIFT dengan ROI rujukan + topeng label, skala bingkai s
import cv2, numpy as np, json, sys
R='assets/src/rujukan-kedudukan-tanah.png'
P=np.float32(json.load(open('data/pt9324_ref.json'))['bucu_px'])
def refkp(roi=(150,600,941,1450)):
    ref=cv2.imread(R); b,g,r=[ref[:,:,i].astype(int) for i in range(3)]
    m=np.where(((r>200)&(g<80)&(b<80))|((r>215)&(g>215)&(b>215)),0,255).astype(np.uint8)
    m=cv2.erode(m,np.ones((9,9),np.uint8)); rm=np.zeros_like(m); x0,y0,x1,y1=roi; rm[y0:y1,x0:x1]=255
    det=cv2.SIFT_create(10000); k,d=det.detectAndCompute(cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY),cv2.bitwise_and(m,rm))
    return ref,np.float32([p.pt for p in k]),d
def anchor(fr,s,roi=(150,600,941,1450),thr=10.0,ratio=0.8):
    ref,rk,rd=refkp(roi)
    f=cv2.resize(fr,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    det=cv2.SIFT_create(10000); k,d=det.detectAndCompute(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None)
    gd=[a for a,b in cv2.BFMatcher().knnMatch(rd,d,k=2) if a.distance<ratio*b.distance]
    src=rk[[m.queryIdx for m in gd]]; dst=np.float32([k[m.trainIdx].pt for m in gd])/s
    H,inl=cv2.findHomography(src,dst,cv2.RANSAC,thr)
    e=np.linalg.norm(cv2.perspectiveTransform(src[None],H)[0]-dst,axis=1)[inl.ravel()==1]
    return H,int(inl.sum()),len(gd),float(np.median(e)),src[inl.ravel()==1],dst[inl.ravel()==1]
def grab(fn,idx):
    cap=cv2.VideoCapture('assets/src/'+fn); cap.set(cv2.CAP_PROP_POS_FRAMES,idx); ok,fr=cap.read(); return fr
def blendcheck(fr,H,out):
    ref=cv2.imread(R); w=cv2.warpPerspective(ref,H,(fr.shape[1],fr.shape[0]))
    # papan dam: petak bersilih rujukan/bingkai untuk semak kesinambungan tepi jalan
    h,wd=fr.shape[:2]; t=120; yy,xx=np.mgrid[0:h,0:wd]; ch=((yy//t+xx//t)%2==0)&(w.sum(2)>0)
    o=fr.copy(); o[ch]=w[ch]
    q=cv2.perspectiveTransform(P[None],H)[0].astype(np.int32); cv2.polylines(o,[q],True,(61,200,255),5)
    cv2.imwrite(out,o)
if __name__=='__main__':
    fn,idx,s=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
    fr=grab(fn,idx)
    best=None
    for ss in [s*0.8,s,s*1.25]:
        for thr in (6.0,10.0):
            r=anchor(fr,ss,thr=thr)
            print(f's={ss:.3f} thr={thr} inl={r[1]}/{r[2]} med_err={r[3]:.2f}')
            if best is None or r[1]>best[0][1]: best=(r,ss)
    H=best[0][0]
    json.dump({'fn':fn,'idx':idx,'s':best[1],'inl':best[0][1],'H':H.tolist(),
      'poly':cv2.perspectiveTransform(P[None],H)[0].tolist()},open(f'work/f1a/anchor_{fn[:9]}_{idx}.json','w'))
    blendcheck(fr,H,f'work/f1a/chk_{fn[:9]}_{idx}.jpg')
