import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import cv2, numpy as np, json, subprocess
src, out = sys.argv[1], sys.argv[2]
W,H=270,480
p=subprocess.Popen(["ffmpeg","-v","error","-i",src,"-an","-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-fps_mode","passthrough","-"],stdout=subprocess.PIPE)
pts=[float(l.split(',')[0]) for l in open(sys.argv[3]) if l.strip()]; pts.sort()
prev=None; res=[]; i=0
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    g=np.frombuffer(b,np.uint8).reshape(H,W)
    if prev is not None:
        pt=cv2.goodFeaturesToTrack(prev,300,0.01,7)
        dx=dy=rot=sc=0.0; ok=0
        if pt is not None and len(pt)>=10:
            nx,st,_=cv2.calcOpticalFlowPyrLK(prev,g,pt,None,winSize=(21,21),maxLevel=3)
            a=pt[st==1]; c=nx[st==1]
            if len(a)>=8:
                M,inl=cv2.estimateAffinePartial2D(a,c,method=cv2.RANSAC,ransacReprojThreshold=2.0)
                if M is not None:
                    dx,dy=float(M[0,2]),float(M[1,2]); sc=float(np.hypot(M[0,0],M[1,0]))-1; rot=float(np.degrees(np.arctan2(M[1,0],M[0,0]))); ok=1
        blur=float(cv2.Laplacian(g,cv2.CV_64F).var())
        res.append([pts[i] if i<len(pts) else None,dx,dy,rot,sc,ok,blur])
    prev=g; i+=1
json.dump(res,open(out,"w"))
print("frames",i)
