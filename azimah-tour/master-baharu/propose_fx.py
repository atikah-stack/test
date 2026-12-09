import subprocess, numpy as np, cv2, sys
from fx_cable_m import remove_cables_m as remove_cables
def mf(t):
    b=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i","../dl/master.bin","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b[:1080*1920*3],np.uint8).reshape(1920,1080,3).copy()
def lab(im,txt):
    im=im.copy(); cv2.rectangle(im,(0,0),(im.shape[1],34),(0,0,0),-1); cv2.putText(im,txt,(10,24),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2,cv2.LINE_AA); return im
def light_grade(img,ext):
    f=img.astype(np.float32)/255
    if ext: f[...,0]*=0.975; f[...,2]*=1.012              # exterior: trim residual blue cast
    else:   f[...,0]*=1.012; f[...,2]*=0.99               # interior: trim residual warmth
    L=f@np.array([0.114,0.587,0.299],np.float32); p=np.percentile(L,98.5)
    g=np.clip(0.91/max(p,0.5),1.0,1.12)                    # lift whites toward ~232 without clipping
    f=f*g; f=np.clip(f,0,1)**0.95                          # gentle mid-tone lift
    f=np.where(f>0.9,0.9+(f-0.9)*0.7,f)                    # soft highlight roll-off
    return np.clip(f*255,0,255).astype(np.uint8)
S=(405,720)
for k,t in enumerate([0.3,1.2,2.2]):
    a=mf(t); b,_=remove_cables(a,ymax=1150)
    cv2.imwrite(f'sbn/cab_{k}.jpg',np.hstack([lab(cv2.resize(a,S),'MASTER'),lab(cv2.resize(b,S),'CADANGAN: KABEL DIBUANG')]),[cv2.IMWRITE_JPEG_QUALITY,84])
for k,t in enumerate([7.0,23.0,37.0,90.5,127.0,145.0]):
    a=mf(t); b=light_grade(a,t<15)
    cv2.imwrite(f'sbn/grd_{k}.jpg',np.hstack([lab(cv2.resize(a,S),'MASTER'),lab(cv2.resize(b,S),'CADANGAN: GRADE RINGAN')]),[cv2.IMWRITE_JPEG_QUALITY,84])
# client cuts
pn=np.loadtxt('../pts.txt')
for k,(t0,t1) in enumerate([(159.30,159.85),(162.45,162.80)]):
    ts=np.linspace(t0,t1,6); cv2.imwrite(f'sbn/cut_{k}.jpg',np.hstack([cv2.resize(mf(t),(216,384)) for t in ts]),[cv2.IMWRITE_JPEG_QUALITY,84])
print('ok')
