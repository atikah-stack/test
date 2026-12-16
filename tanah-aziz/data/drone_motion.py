import cv2, numpy as np, sys, glob, os, json
res={}
for f in sorted(glob.glob('assets/src/*')):
    b=os.path.basename(f)
    if b.endswith('.png') or b.startswith('raw-presenter'): continue
    cap=cv2.VideoCapture(f); prev=None; dxs=[];dys=[];rots=[];sc=[];bright=[];sharp=[]
    while True:
        ok,fr=cap.read()
        if not ok: break
        g=cv2.cvtColor(cv2.resize(fr,(fr.shape[1]//4,fr.shape[0]//4)),cv2.COLOR_BGR2GRAY)
        bright.append(g.mean()); sharp.append(cv2.Laplacian(g,cv2.CV_64F).var())
        if prev is not None:
            p0=cv2.goodFeaturesToTrack(prev,300,0.01,8)
            if p0 is not None:
                p1,st,_=cv2.calcOpticalFlowPyrLK(prev,g,p0,None)
                m,inl=cv2.estimateAffinePartial2D(p0[st==1],p1[st==1])
                if m is not None:
                    dxs.append(m[0,2]*4); dys.append(m[1,2]*4); rots.append(np.degrees(np.arctan2(m[1,0],m[0,0]))); sc.append(np.hypot(m[0,0],m[1,0]))
        prev=g
    d=np.array([dxs,dys]).T; sp=np.hypot(d[:,0],d[:,1])
    # jitter = baki halaju selepas melicinkan (purata bergerak 9)
    k=np.ones(9)/9; jit=np.hypot(d[:,0]-np.convolve(d[:,0],k,'same'),d[:,1]-np.convolve(d[:,1],k,'same'))[5:-5]
    res[b]=dict(frames=len(bright),mean_px_per_frame=round(float(sp.mean()),2),dir_deg=round(float(np.degrees(np.arctan2(d[:,1].mean(),d[:,0].mean()))),0),
      rot_deg_total=round(float(np.sum(rots)),1),zoom_total=round(float(np.prod(sc)),3),jitter_px=round(float(np.median(jit)),2),
      luma=round(float(np.mean(bright)),0),sharp=round(float(np.median(sharp)),0))
    print(b,res[b],flush=True)
json.dump(res,open('work/drone_motion.json','w'),indent=1)
