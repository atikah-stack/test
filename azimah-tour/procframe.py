# Single output frame through the exact render pipeline (for storyboard stills).
import os, subprocess, numpy as np, cv2
import geom
from fx_cable import remove_cables
from fx_mirror import apply_mirror
from fx_grade import grade
FPS=25; W,H=1080,1920
TM="zscale=w=1080:h=1920:tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=bgr24"
ts,out=np.load('curve.npy'); pts=np.loadtxt('../drive/pts.txt'); N=len(pts)
def raw_frame(i):
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,pts[i]-0.001):.4f}","-i","../drive/raw.bin","-frames:v","1","-vf",TM,"-f","rawvideo","-"],capture_output=True).stdout
    return np.frombuffer(b[:W*H*3],np.uint8).reshape(H,W,3).copy()
def frame_at(t,gfx=True,fx=True):
    n=int(round(t*FPS)); t=n/FPS
    ix=float(np.interp(np.interp(t,out,ts),pts,np.arange(N))); i=min(int(round(ix)),N-1); r=pts[i]
    img=raw_frame(i)
    if not fx: return img,r
    if r<10.4: img,_=remove_cables(img,ymax=1150 if r<4.5 else 950)
    img=apply_mirror(i,img)
    g=grade(img,r,float(np.clip((31-r)/2,0,1)),warm=float(np.clip((r-31)/2,0,1)))
    g=cv2.warpAffine(g,geom.matrix(ix,t),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT101)
    p=f"ovf/o_{n:05d}.png"
    if gfx and os.path.exists(p):
        o=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=o[...,3:4].astype(np.float32)/255; g=(g*(1-a)+o[...,:3]*a).astype(np.uint8)
    return g,r
def guides(img):
    v=img.copy(); ov=v.copy()
    cv2.rectangle(ov,(0,0),(W,250),(0,0,255),-1); cv2.rectangle(ov,(0,1470),(W,H),(0,0,255),-1)
    cv2.rectangle(ov,(0,250),(100,1470),(0,0,255),-1); cv2.rectangle(ov,(900,250),(W,1470),(0,0,255),-1)
    v=cv2.addWeighted(ov,0.28,v,0.72,0); cv2.rectangle(v,(100,250),(900,1470),(0,255,255),3)
    cv2.line(v,(540,250),(540,1470),(0,255,255),1)
    return v
