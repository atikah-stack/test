# Fasa 1B: tiga pratonton gerakan. Tiada muzik/SFX. P1 & P2 membawa audio asal presenter sahaja.
import cv2, numpy as np, json, subprocess, sys, os
sys.path.insert(0,'data'); from f1a_annot import boundary, P
OUT='renders/fasa1b'; W='work/f1b/ov'; os.makedirs(OUT,exist_ok=True); os.makedirs(W,exist_ok=True)
PR='assets/src/raw-presenter-1.mov'; B4='assets/src/copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV'
VF=np.load('work/f1a/VF_copy_4B3E.npy'); AN=json.load(open('work/f1b/presenter_analysis.json'))
c01=lambda x: min(1,max(0,x)); eo=lambda x: 1-(1-c01(x))**3; ei=lambda x: c01(x)**2
def shoot(jobs):
    json.dump(jobs,open(W+'/jobs.json','w')); subprocess.run(['node','design/shoot.js',W+'/jobs.json'],check=True,env=dict(os.environ,NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip()))
def over(dst,png):
    o=cv2.imread(png,cv2.IMREAD_UNCHANGED); a=o[:,:,3:].astype(np.float32)/255
    return (o[:,:,:3]*a+dst*(1-a)).astype(np.uint8)
def rrmask(w,h,r):
    m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(r,0),(w-r,h),255,-1); cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for x,y in ((r,r),(w-r,r),(r,h-r),(w-r,h-r)): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(3,3),0).astype(np.float32)/255
def frames(path,i0,n,step=1):
    cap=cv2.VideoCapture(path); cap.set(cv2.CAP_PROP_POS_FRAMES,i0); out=[]
    for k in range(n*step):
        ok,f=cap.read()
        if k%step==0: out.append(f)
    return out
def encode(name,imgs,audio=None):
    path=f'{OUT}/{name}'; cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-']
    if audio: cmd+=['-ss',str(audio[0]),'-t',str(audio[1]),'-i',PR,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k']
    cmd+=['-c:v','libx264','-preset','slow','-crf','14','-profile:v','high','-pix_fmt','yuv420p','-r','25','-movflags','+faststart','-shortest',path]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for im in imgs: p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(path,len(imgs))
def alpha(i0,n):
    return [a[:,:,:1].astype(np.float32)/255 for a in frames('work/f1b/alpha_r50_full.mkv',i0,n)]

which=sys.argv[1:] or ['p1','p2','p3']
# ---------- P1: panel dron dijejak di belakang presenter ----------
if 'p1' in which:
    t0,t1=15.00,19.50; i0=int(t0*25); n=int(round((t1-t0)*25)); D=n/25
    F=frames(PR,i0,n); A=alpha(i0,n); DR=frames(B4,100,n,2)
    cx,cy=VF[100:100+2*n:2].reshape(-1,2).mean(0) if False else VF[100:100+2*n:2].mean((0,1))
    CW,CH=1000,800; x0=int(np.clip(cx-CW/2,0,1080-CW)); y0=int(np.clip(cy-300,0,1920-CH)); S=0.86; PW,PH=int(CW*S),int(CH*S)
    PX,PY=110,250; M=rrmask(PW,PH,32)
    cum=np.cumsum([[r.get('dx',0),r.get('dy',0)] for r in AN[i0:i0+n]],0)*0.6
    jobs=[];geo=[]
    for k in range(n):
        t=k/25; p=eo(t/0.5); out=1-ei((t-(D-0.35))/0.35); op=p*out; sc=0.94+0.06*p
        ox,oy=PX+cum[k,0],PY+cum[k,1]+(1-p)*24; geo.append((ox,oy,sc,op))
        jobs.append(dict(out=f'{W}/p1_{k:04d}.png',q=dict(mode='p1',t=f'{t:.4f}',dur=f'{D}',x=f'{ox+24:.1f}',y=f'{oy+24:.1f}')))
    shoot(jobs); imgs=[]
    for k in range(n):
        d=DR[k].copy(); boundary(d,VF[100+2*k].astype(np.float64)); crop=cv2.resize(d[y0:y0+CH,x0:x0+CW],(PW,PH),interpolation=cv2.INTER_AREA)
        ox,oy,sc,op=geo[k]; L=F[k].astype(np.float32)
        if op>0.001:
            w,h=int(PW*sc),int(PH*sc); cr=cv2.resize(crop,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); m=cv2.resize(M,(w,h))[:,:,None]*op
            X=int(ox+(PW-w)/2); Y=int(oy+(PH-h)/2)
            sh=np.zeros(L.shape[:2],np.float32); sh[Y+18:Y+18+h,X:X+w]=m[:,:,0]; sh=cv2.GaussianBlur(sh,(0,0),22)[:,:,None]*0.55
            L=L*(1-sh)
            bd=np.zeros((h,w),np.uint8); cv2.rectangle(bd,(0,0),(w-1,h-1),255,4); bd=(bd.astype(np.float32)/255*cv2.resize(M,(w,h)))[:,:,None]*0.35*op
            reg=L[Y:Y+h,X:X+w]; reg=cr*m+reg*(1-m); reg=255*bd+reg*(1-bd); L[Y:Y+h,X:X+w]=reg
        L=over(L.astype(np.uint8),f'{W}/p1_{k:04d}.png').astype(np.float32)
        imgs.append((F[k]*A[k]+L*(1-A[k])).astype(np.uint8))
    encode('TA-1B-PRATONTON-1-PANEL-BELAKANG-PRESENTER.mp4',imgs,(t0,D))
# ---------- P2: kad maklumat terapung di ruang langit ----------
if 'p2' in which:
    t0,t1=29.35,33.45; i0=int(round(t0*25)); n=int(round((t1-t0)*25)); D=n/25
    F=frames(PR,i0,n); A=alpha(i0,n); RX,RY,RW,RH=120,280,840,380; M=rrmask(RW,RH,36)
    shoot([dict(out=f'{W}/p2_{k:04d}.png',q=dict(mode='p2',t=f'{k/25:.4f}',dur=f'{D}')) for k in range(n)]); imgs=[]
    for k in range(n):
        t=k/25; op=eo(t/0.4)*(1-ei((t-(D-0.35))/0.35)); f=F[k].astype(np.float32); L=f.copy()
        if op>0.001:
            dy=int((1-eo(t/0.4))*16); Y=RY+dy
            bl=cv2.GaussianBlur(F[k][Y-40:Y+RH+40,RX-40:RX+RW+40],(0,0),18)[40:-40,40:-40].astype(np.float32)
            card=bl*0.42+np.float32([16,14,12])*0.58*0.6; m=M[:,:,None]*op
            L[Y:Y+RH,RX:RX+RW]=card*m+L[Y:Y+RH,RX:RX+RW]*(1-m)
        L=over(L.astype(np.uint8),f'{W}/p2_{k:04d}.png').astype(np.float32)
        imgs.append((f*A[k]+L*(1-A[k])).astype(np.uint8))
    encode('TA-1B-PRATONTON-2-MAKLUMAT-TERAPUNG.mp4',imgs,(t0,D))
# ---------- P3: sempadan dijejak tanah, lukisan progresif + label ----------
if 'p3' in which:
    n=125; D=n/25; DR=frames(B4,0,n,2); jobs=[]
    for k in range(n):
        q=VF[2*k]; c=q.mean(0); jobs.append(dict(out=f'{W}/p3_{k:04d}.png',q=dict(mode='p3',t=f'{k/25:.4f}',dur='99',x=f'{c[0]:.1f}',y=f'{c[1]+10:.1f}')))
    shoot(jobs); imgs=[]
    for k in range(n):
        t=k/25; f=DR[k].copy(); q=VF[2*k].astype(np.float64); Y=(61,200,255)
        draw=eo((t-0.25)/1.35); fill=eo((t-1.3)/0.6)
        if fill>0:
            m=f.copy(); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],Y,cv2.LINE_AA,shift=4); f=cv2.addWeighted(f,1-0.20*fill,m,0.20*fill,0)
        if draw>0:
            pts=np.vstack([q,q[:1]]); seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); L=seg.sum()*draw; path=[pts[0]]
            for a,b,s in zip(pts[:-1],pts[1:],seg):
                if L<=0: break
                path.append(a+(b-a)*min(1,L/s)); L-=s
            pl=np.round(np.array(path)*16).astype(np.int32)
            g=np.zeros_like(f); cv2.polylines(g,[pl],False,Y,22,cv2.LINE_AA,shift=4); g=cv2.GaussianBlur(g,(0,0),14); f=cv2.add(f,(g*0.7).astype(np.uint8))
            cv2.polylines(f,[pl],False,Y,7,cv2.LINE_AA,shift=4)
            if draw<1: cv2.circle(f,tuple(np.round(path[-1]).astype(int)),9,(255,255,255),-1,cv2.LINE_AA)
        if t>1.5:  # pil gelap lembut di bawah label (dijejak)
            c=q.mean(0); m=np.zeros(f.shape[:2],np.float32); cv2.ellipse(m,(int(c[0]),int(c[1]+10)),(190,120),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),30)[:,:,None]*0.45*eo((t-1.5)/0.5)
            f=(f*(1-m)).astype(np.uint8)
        imgs.append(over(f,f'{W}/p3_{k:04d}.png'))
    encode('TA-1B-PRATONTON-3-SEMPADAN-DIJEJAK.mp4',imgs)
