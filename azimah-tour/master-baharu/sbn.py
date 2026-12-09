# Storyboard stills from the NEW master (client look, no extra grading) + proposed graphics.
import json, subprocess, numpy as np, cv2, os
P=json.load(open('plan_new.json')); C=np.load('curve_new.npy'); pn=np.loadtxt('../pts.txt'); best=np.load('../best.npy'); po=np.loadtxt('../../azimah/drive/pts.txt')
from scipy.ndimage import median_filter
cam=np.maximum.accumulate(po[median_filter(best,5)])
os.makedirs('sbn',exist_ok=True); os.makedirs('ovs',exist_ok=True)
def mframe(k):
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,pn[k]-0.002):.4f}","-i","../dl/master.bin","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b[:1080*1920*3],np.uint8).reshape(1920,1080,3).copy()
def at_out(t):
    c=float(np.interp(t,C[1],C[0])); k=int(np.argmin(abs(cam-c))); return k
jobs=[]
for i,s in enumerate(P['segments']):
    a,b=s['out']; g=[g for g in P['graphics'] if a-0.2<=g['out'][0]<b]
    t=(g[0]['out'][0]+min(1.3,(g[0]['out'][1]-g[0]['out'][0])*0.55)) if g else (a+b)/2
    if g and g[0]['kind']=='hook': t=1.6
    jobs.append((f'seg_{i:02d}',t))
for i,g in enumerate(P['graphics']):
    a,b=g['out']; t=a+1.5 if g['kind']=='hook' else min(a+1.2,(a+b)/2+0.3)
    if g['kind']=='info2': t=a+1.8
    jobs.append((f'gfx_{i:02d}',t))
ns=sorted(set(int(round(t*25)) for _,t in jobs))
json.dump(ns,open('ovs/need.json','w'))
subprocess.run(["node","ovr_list.js"],check=True)
meta=[]
for name,t in jobs:
    n=int(round(t*25)); k=at_out(n/25); img=mframe(k)
    p=f'ovs/o_{n:05d}.png'
    if os.path.exists(p):
        o=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=o[...,3:4].astype(np.float32)/255; img=(img*(1-a)+o[...,:3]*a).astype(np.uint8)
    cv2.imwrite(f'sbn/{name}.jpg',cv2.resize(img,(432,768),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,82])
    if name.startswith('gfx_'):
        v=img.copy(); ov=v.copy()
        for r in [((0,0),(1080,250)),((0,1470),(1080,1920)),((0,250),(100,1470)),((900,250),(1080,1470))]: cv2.rectangle(ov,*r,(0,0,255),-1)
        v=cv2.addWeighted(ov,0.28,v,0.72,0); cv2.rectangle(v,(100,250),(900,1470),(0,255,255),3)
        cv2.imwrite(f'sbn/{name}_g.jpg',cv2.resize(v,(432,768),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,82])
    meta.append(dict(name=name,t=t,master=float(pn[k])))
json.dump(meta,open('sbn/index.json','w')); print('ok',len(meta))
