# Analisis rakaman presenter: kedudukan subjek (dari matte RVM), gerakan kamera (aliran latar), ruang negatif, kestabilan tepi.
import cv2, numpy as np, json
V=cv2.VideoCapture('assets/src/raw-presenter-1.mov'); A=cv2.VideoCapture('work/f1b/alpha_r50_full.mkv')
fps=V.get(cv2.CAP_PROP_FPS); rows=[]; pg=None; pa=None; i=0
while True:
    ok,f=V.read(); ok2,a=A.read()
    if not ok or not ok2: break
    a=a[:,:,0]; g=cv2.cvtColor(cv2.resize(f,(540,960)),cv2.COLOR_BGR2GRAY); s=cv2.resize(a,(540,960))
    m=s>128; ys,xs=np.where(m)
    r=dict(i=i,t=i/fps,cov=float(m.mean()))
    if len(xs):
        r.update(x0=int(xs.min()*2),x1=int(xs.max()*2),top=int(ys.min()*2),cx=float(xs.mean()*2))
        # kepala: baris teratas dalam jalur tengah badan
        col=np.where(m[:, max(0,int(xs.mean())-60):int(xs.mean())+60].any(1))[0]; r['head']=int(col.min()*2) if len(col) else None
        r['edgeL']=bool(m[:,0:3].any()); r['edgeR']=bool(m[:,-3:].any()); r['edgeT']=bool(m[0:3].any())
    r['sky_free']=float(1-m[125:350].mean())   # y 250-700 bingkai penuh
    soft=(s>12)&(s<243); r['soft']=float(soft.sum()/max(1,m.sum()))
    if pg is not None:
        bg=(cv2.dilate(m.astype(np.uint8),np.ones((25,25)))==0).astype(np.uint8)*255
        p=cv2.goodFeaturesToTrack(pg,300,0.01,10,mask=pbg)
        if p is not None and len(p)>20:
            q,st,_=cv2.calcOpticalFlowPyrLK(pg,g,p,None)
            M,inl=cv2.estimateAffinePartial2D(p[st==1],q[st==1])
            if M is not None: r['dx']=float(M[0,2]*2); r['dy']=float(M[1,2]*2); r['rot']=float(np.degrees(np.arctan2(M[1,0],M[0,0]))); r['sc']=float(np.hypot(M[0,0],M[1,0]))
        band=cv2.dilate((soft).astype(np.uint8),np.ones((5,5)))>0
        r['flick']=float(np.abs(s.astype(int)-pa.astype(int))[band].mean()) if band.any() else 0
    pg=g; pa=s; pbg=(cv2.dilate(m.astype(np.uint8),np.ones((25,25)))==0).astype(np.uint8)*255; rows.append(r); i+=1
json.dump(rows,open('work/f1b/presenter_analysis.json','w'))
print('bingkai',len(rows))
