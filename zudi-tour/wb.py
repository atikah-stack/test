import subprocess, numpy as np, json
W,H=135,240; FPS=4
raw=subprocess.run(["ffmpeg","-v","error","-i","../drive/raw.bin","-vf",f"fps={FPS},scale={W}:{H},format=rgb24","-f","rawvideo","-"],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)
res=[]
for i,x in enumerate(f):
    px=x.reshape(-1,3); l=px.mean(1); mx=px.max(1); mn=px.min(1)
    sat=(mx-mn)/np.maximum(mx,1)
    m=(l>120)&(l<238)&(sat<0.18)   # near-neutral bright surfaces (white walls / ceiling)
    n=m.sum()
    if n<200: res.append(None); continue
    r,g,b=px[m].mean(0)
    res.append(dict(t=i/FPS,r=float(r),g=float(g),b=float(b),n=int(n),luma=float(l.mean())))
json.dump(res,open('wb.json','w'))
for s in range(0,101,2):
    rr=[x for x in res if x and s<=x['t']<s+2]
    if not rr: print(s,'-'); continue
    r=np.mean([x['r'] for x in rr]); g=np.mean([x['g'] for x in rr]); b=np.mean([x['b'] for x in rr]); L=np.mean([x['luma'] for x in rr])
    print(f"{s:3d}s  R/G={r/g:.3f} B/G={b/g:.3f}  (R-B)={r-b:5.1f}  luma={L:5.1f}")
