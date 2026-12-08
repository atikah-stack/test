# Puan Azimah one-take: full pipeline renderer.  usage: render_az.py OUT.mp4 t0 t1 [--compare] [--nogfx]
# HDR HLG -> SDR tone-map, cable removal (exterior), mirror clean-plate (bilik air 1), neutral grade + graduated sky,
# light stabilisation + 1.06 crop + opening push-in, optical-flow in-betweens for the 0.7x porch, overlay graphics. NO AUDIO.
import sys, os, subprocess, numpy as np, cv2
import geom
from fx_cable import remove_cables
from fx_mirror import apply_mirror
from fx_grade import grade
from fx_interp import between
FPS=25; W,H=1080,1920; FS=W*H*3
TM="zscale=w=1080:h=1920:tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=bgr24"
out_path=sys.argv[1]; T0=float(sys.argv[2]); T1=float(sys.argv[3]); CMP='--compare' in sys.argv; GFX='--nogfx' not in sys.argv
ts,out=np.load('curve.npy'); pts=np.loadtxt('../drive/pts.txt'); N=len(pts)
n0=int(round(T0*FPS)); n1=int(round(min(T1,out[-1])*FPS))
def idx_of(n): return float(np.interp(np.interp(n/FPS,out,ts),pts,np.arange(N)))
IDX=[idx_of(n) for n in range(n0,n1)]
start=max(0,int(np.floor(IDX[0]))-1)
dec=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,pts[start]-0.02):.4f}","-i","../drive/raw.bin","-vf",TM,"-fps_mode","passthrough","-f","rawvideo","-"],stdout=subprocess.PIPE)
# figure out the index of the first decoded frame (seek lands on the frame at/after the requested time)
cur=int(np.searchsorted(pts,max(0,pts[start]-0.02)-1e-6))
ow,oh=(1080,960) if CMP else (W,H)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{ow}x{oh}","-framerate",str(FPS),"-i","-","-an",
  "-c:v","libx264","-preset","slow","-crf","16","-profile:v","high","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
  "-color_range","tv","-r",str(FPS),"-movflags","+faststart",out_path],stdin=subprocess.PIPE)
cache={}
def get(i):
    global cur
    while cur<=i:
        b=dec.stdout.read(FS)
        if len(b)<FS: return cache[max(cache)]
        cache[cur]=np.frombuffer(b,np.uint8).reshape(H,W,3); cur+=1
        for k in [k for k in cache if k<cur-3]: del cache[k]
    return cache[i]
def clean(i,img):
    r=pts[i]
    if r<10.4: img,_=remove_cables(img,ymax=1150 if r<4.5 else 950)
    return apply_mirror(i,img)
proc={}
def cleaned(i):
    if i not in proc:
        proc[i]=clean(i,get(i).copy())
        for k in [k for k in proc if k<i-3]: del proc[k]
    return proc[i]
for j,n in enumerate(range(n0,n1)):
    ix=IDX[j]; t=n/FPS; i0=int(np.floor(ix)); f=ix-i0
    slow = j>0 and (IDX[j]-IDX[j-1])<0.97
    if slow and 0.03<f<0.97: img=between(cleaned(i0),cleaned(min(i0+1,N-1)),f)
    else:
        i=min(int(round(ix)),N-1); img=cleaned(i)
    r=float(np.interp(ix,np.arange(N),pts))
    sky=float(np.clip((31-r)/2,0,1))                    # exterior only, fades out at the front door
    g=grade(img,r,sky,warm=float(np.clip((r-31)/2,0,1)))
    M=geom.matrix(ix,t)
    g=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT101)
    if GFX:
        p=f"ovf/o_{n:05d}.png"
        if os.path.exists(p):
            o=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=o[...,3:4].astype(np.float32)/255
            g=(g*(1-a)+o[...,:3]*a).astype(np.uint8)
    if t>out[-1]-0.5: g=(g*max(0.0,(out[-1]-t)/0.5)).astype(np.uint8)   # soft fade-out at the very end
    if CMP:
        src=cv2.resize(get(min(int(round(ix)),N-1)),(540,960),interpolation=cv2.INTER_AREA); g=np.hstack([src,cv2.resize(g,(540,960),interpolation=cv2.INTER_AREA)])
    enc.stdin.write(np.ascontiguousarray(g).tobytes())
enc.stdin.close(); dec.kill(); print('frames',n1-n0,'rc',enc.wait())
