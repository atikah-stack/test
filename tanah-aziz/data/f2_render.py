# Fasa 2: render pratonton suntingan penuh. Guna: python3 f2_render.py [mula_s tamat_s] [--nooverlay]
import cv2, numpy as np, json, subprocess, sys, os
sys.path.insert(0,'data'); from edl_v2 import KEEP, timeline
from f1a_annot import P
S='assets/src/'; W='work/f2/ov'; os.makedirs(W,exist_ok=True); os.makedirs('renders/fasa2',exist_ok=True)
VF=np.load('work/f1a/VF_copy_4B3E.npy'); AN=json.load(open('work/f1b/presenter_analysis.json'))
Y=(61,200,255); c01=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-c01(x))**3; ei=lambda x:c01(x)**2
CL={'144':(S+'copy_144FC4FD-CCD7-435D-8D95-6DE12BD0F3E5.MOV',62.5),'1836':(S+'copy_183605CB-21B8-462D-AD33-06F146DF4955.MOV',1000000/18181),
    '4B3E':(S+'copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV',50),'DJI':(S+'dji_fly_20261210_124150_0335_1796890071545_video_d_logm.mov',25),
    'JU':(S+'jalan-utama-ke-tanah.mov',50),'4E71':(S+'copy_4E71482E-3622-4163-88B6-096183437ACF.MOV',50)}
# (jenis, mula_out, tamat_out, parameter)
SHOTS=[('d',0.00,2.60,dict(c='144',s0=0.0,push=(1.0,1.05))),('p',2.60,6.60,dict(sc=1.0,kf=[(2.60,1.0),(4.70,1.015),(5.05,1.04),(5.80,1.04),(6.15,1.08)])),('d',6.60,8.28,dict(c='1836',s0=0.0)),
 ('p',8.28,11.48,dict(sc=1.0)),('p',11.48,14.28,dict(sc=1.06,kf=[(11.48,1.06),(13.599,1.06),(13.60,1.03)])),('p',14.28,19.16,dict(sc=1.0,panel='drone')),('p',19.16,22.88,dict(sc=1.06)),
 ('p',22.88,24.72,dict(sc=1.0)),('d',24.72,28.88,dict(c='4B3E',s0=3.60,lot=True)),('d',28.88,34.40,dict(c='DJI',s0=0.0,grade=True)),
 ('p',34.40,36.52,dict(sc=1.0)),('p',36.52,41.56,dict(sc=1.06,panel='ref',pend=38.66,kf=[(36.52,1.06),(37.439,1.06),(37.44,1.0)])),('d',41.56,44.12,dict(c='JU',s0=5.0,lm='pantai')),('d',44.12,49.12,dict(c='JU',s0=0.0,speed=0.75,lm='jalan')),
 ('d',49.12,56.04,dict(c='4E71',s0=0.05)),('d',56.04,58.00,dict(c='DJI',s0=5.60,grade=True)),
 ('p',58.00,59.64,dict(sc=1.0)),('p',59.64,60.80,dict(sc=1.06)),('p',60.80,62.24,dict(sc=1.0))]
TL,N=timeline()
LMT=json.load(open('work/f2l/track_landmark.json')); LMOFF={'pantai':(0,-12),'jalan':(0,0)}   # f2l_track.py
def src_frame(prm,lt,fps): return int(round((prm['s0']+lt*prm.get('speed',1.0))*fps))
def lm_point(prm,j):
    d=LMT[prm['lm']].get(str(j))
    if d is None: return None
    x,y=d['x']+LMOFF[prm['lm']][0],d['y']+LMOFF[prm['lm']][1]
    lo=min(1,max(0,(x-70)/130))*min(1,max(0,(1010-x)/130)); return x,y,lo

def out2src(k):
    for d in TL:
        if d['out'][0]<=k<d['out'][1]: return d['src'][0]+k-d['out'][0]
class Reader:
    def __init__(s,p): s.c=cv2.VideoCapture(p); s.i=-1; s.f=None
    def get(s,i):
        if i<s.i or i>s.i+30: s.c.set(cv2.CAP_PROP_POS_FRAMES,i); s.i=i-1
        while s.i<i:
            ok,f=s.c.read(); s.i+=1
            if ok: s.f=f
        return s.f
R={k:Reader(v[0]) for k,v in CL.items()}; RP=Reader(S+'raw-presenter-1.mov'); RA=Reader('work/f1b/alpha_r50_full.mkv')
# gred ringan DJI -> statistik Lab 4B3E (Reinhard), dikira sekali
def lab_stats(f): L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); return L.mean(0),L.std(0)
mD,sD=lab_stats(Reader(CL['DJI'][0]).get(120)); mB,sB=lab_stats(Reader(CL['4B3E'][0]).get(300))
def grade(f):
    L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32); L=(L-mD)/sD*sB+mB; return cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
def scale_about(img,s,cx=540,cy=900,interp=cv2.INTER_LINEAR):
    if abs(s-1)<1e-4: return img
    M=np.float32([[s,0,cx*(1-s)],[0,s,cy*(1-s)]]); return cv2.warpAffine(img,M,(1080,1920),flags=interp,borderMode=cv2.BORDER_REFLECT)
def fit_drone(f):
    h,w=f.shape[:2]
    if (w,h)==(1080,1920): return f
    s=1080/w; g=cv2.resize(f,(1080,int(round(h*s))),interpolation=cv2.INTER_AREA); y=(g.shape[0]-1920)//2; return g[y:y+1920]
def draw_boundary(f,q,draw,fill,thick=7,glow=22):
    if fill>0:
        m=f.copy(); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],Y,cv2.LINE_AA,shift=4); f=cv2.addWeighted(f,1-0.18*fill,m,0.18*fill,0)
    if draw>0:
        pts=np.vstack([q,q[:1]]); seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); Lr=seg.sum()*draw; path=[pts[0]]
        for a,b,s in zip(pts[:-1],pts[1:],seg):
            if Lr<=0: break
            path.append(a+(b-a)*min(1,Lr/s)); Lr-=s
        pl=np.round(np.array(path)*16).astype(np.int32)
        g=np.zeros_like(f); cv2.polylines(g,[pl],False,Y,glow,cv2.LINE_AA,shift=4); g=cv2.GaussianBlur(g,(0,0),glow*0.6); f=cv2.add(f,(g*0.6).astype(np.uint8))
        cv2.polylines(f,[pl],False,Y,thick,cv2.LINE_AA,shift=4)
    return f
def rrmask(w,h,r):
    m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(r,0),(w-r,h),255,-1); cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for x,y in ((r,r),(w-r,r),(r,h-r),(w-r,h-r)): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(3,3),0).astype(np.float32)/255
PX,PY,PW,PH=110,250,860,688; PM=rrmask(PW,PH,30); REF=cv2.imread(S+'rujukan-kedudukan-tanah.png')
def panel_content(kind,lt,dur):
    if kind=='drone':
        j=min(int(round(lt*50)),388); d=R['4B3E'].get(j).copy(); q=VF[j].astype(np.float64)
        d=draw_boundary(d,q,eo((lt-0.55)/1.4),eo((lt-1.7)/0.6))
        c=VF[0:244:2].mean((0,1)); x0=int(np.clip(c[0]-500,0,80)); y0=int(np.clip(c[1]-300,0,1120))
        return cv2.resize(d[y0:y0+800,x0:x0+1000],(PW,PH),interpolation=cv2.INTER_AREA)
    # imej rujukan asal: Ken Burns perlahan ke PT 9324 (nisbah 1.25 dikekalkan)
    z=eo(lt/dur*0.9); cw=700-200*z; ch=cw/1.25; cx,cy=420+5*z,1010
    M=np.float32([[PW/cw,0,-(cx-cw/2)*PW/cw],[0,PH/ch,-(cy-ch/2)*PH/ch]])
    return cv2.warpAffine(REF,M,(PW,PH),flags=cv2.INTER_CUBIC)
def add_panel(B,kind,lt,dur,i0src,isrc):
    p=eo(lt/0.5); out=1-ei((lt-(dur-0.35))/0.35); op=p*out
    if op<=0.001: return B
    cum=np.sum([[AN[i].get('dx',0),AN[i].get('dy',0)] for i in range(i0src+1,isrc+1)],axis=0)*0.6 if isrc>i0src else np.zeros(2)
    if kind=='drone': cum=np.array([0.0,float(np.clip(cum[1],-10,10))])   # V4: pusat mendatar tetap
    sc=0.95+0.05*p; w,h=int(PW*sc),int(PH*sc); X=int(PX+cum[0]+(PW-w)/2); Yy=int(PY+cum[1]+(PH-h)/2+(1-p)*20)
    cr=cv2.resize(panel_content(kind,lt,dur),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); m=cv2.resize(PM,(w,h))[:,:,None]*op
    sh=np.zeros(B.shape[:2],np.float32); sh[Yy+12:Yy+12+h,X:X+w]=m[:,:,0]; sh=cv2.GaussianBlur(sh,(0,0),18)[:,:,None]*0.28
    B=B*(1-sh); B[Yy:Yy+h,X:X+w]=cr*m+B[Yy:Yy+h,X:X+w]*(1-m); return B
def shot_at(t):
    for s in SHOTS:
        if s[1]-1e-6<=t<s[2]-1e-6: return s
    return SHOTS[-1]
def over(dst,png):
    o=cv2.imread(png,cv2.IMREAD_UNCHANGED); a=o[:,:,3:].astype(np.float32)/255
    return o[:,:,:3]*a+dst*(1-a)
def overlay_map(k0,k1):
    import hashlib
    DH=hashlib.md5(open('design/f2_overlay.html','rb').read()+open('design/f2_cues.js','rb').read()).hexdigest()[:10]
    C='work/f2/ovc'; os.makedirs(C,exist_ok=True)
    def cpath(q): return f"{C}/{hashlib.md5((DH+json.dumps(q,sort_keys=True)).encode()).hexdigest()}.png"
    jobs=[]; OV={}
    for k in range(k0,k1):
        t=k/25; s=shot_at(t); lot=None
        if s[0]=='d' and s[3].get('lot'):
            j=min(int(round((s[3]['s0']+t-s[1])*50)),388); lot=VF[j].mean(0)
        q=dict(t=f'{t:.3f}',shot=s[0],layer='front')
        if lot is not None: q.update(lx=f'{lot[0]:.1f}',ly=f'{lot[1]+8:.1f}')
        if s[0]=='d' and s[3].get('lm'):
            pt=lm_point(s[3],src_frame(s[3],t-s[1],CL[s[3]['c']][1]))
            if pt: q.update(lmk=s[3]['lm'],px=f'{pt[0]:.1f}',py=f'{pt[1]:.1f}',lo=f'{pt[2]:.3f}')
        OV[('f',k)]=cpath(q); jobs.append(dict(out=OV[('f',k)],q=q))
        if s[0]=='p':
            qb=dict(t=f'{t:.3f}',shot='p',layer='back'); OV[('b',k)]=cpath(qb); jobs.append(dict(out=OV[('b',k)],q=qb))
    return OV,jobs
if __name__=='__main__':
    a=float(sys.argv[1]) if len(sys.argv)>2 else 0; b=float(sys.argv[2]) if len(sys.argv)>2 else N/25
    k0,k1=int(round(a*25)),min(N,int(round(b*25))); name=sys.argv[3] if len(sys.argv)>3 else 'TA-FASA2-PRATONTON-PENUH'
    PREV='--preview' in sys.argv          # pratonton pantas: 720x1280, x264 'fast'; 1080x1920 penuh hanya untuk kelulusan akhir
    OW,OH=(720,1280) if PREV else (1080,1920)
    OV,jobs=overlay_map(k0,k1)
    jobs=[j for j in jobs if not os.path.exists(j['out'])]; print('overlay baharu',len(jobs),'/ cache',len(OV)-len(jobs),flush=True)
    json.dump(jobs,open(W+'/jobs.json','w'))
    if jobs: subprocess.run(['node','design/shoot.js',W+'/jobs.json'],check=True,env=dict(os.environ,PAGE='f2_overlay.html',NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip()))
    vid=f'work/f2/{name}_v.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','25','-i','-','-c:v','libx264','-preset','fast' if PREV else 'slow','-crf','18' if PREV else '14','-profile:v','high','-pix_fmt','yuv420p',vid],stdin=subprocess.PIPE)
    log=[]
    for k in range(k0,k1):
        t=k/25; s=shot_at(t); lt=t-s[1]; prm=s[3]
        if s[0]=='d':
            path,fps=CL[prm['c']]; j=src_frame(prm,lt,fps); f=fit_drone(R[prm['c']].get(j))
            if prm.get('grade'): f=grade(f)
            if 'push' in prm: p0,p1=prm['push']; f=scale_about(f,p0+(p1-p0)*eo(lt/(s[2]-s[1])),540,960)
            if prm.get('lot'):
                j2=min(int(round((prm['s0']+lt)*50)),388); q=VF[j2].astype(np.float64); f=draw_boundary(f,q,eo((lt-0.15)/1.2),eo((lt-1.0)/0.6))
                if t>=26.09:
                    cc=q.mean(0); m=np.zeros(f.shape[:2],np.float32); cv2.ellipse(m,(int(cc[0]),int(cc[1]+8)),(215,135),0,0,360,1,-1)
                    m=cv2.GaussianBlur(m,(0,0),32)[:,:,None]*0.42*eo((t-26.09)/0.5)*(1-ei((t-(s[2]-0.3))/0.3)); f=(f*(1-m)).astype(np.uint8)
            out=over(f.astype(np.float32),OV[('f',k)]); log.append((k,'d',prm['c'],j))
        else:
            isrc=out2src(k); fr=RP.get(isrc); al=RA.get(isrc)[:,:,0]
            sc=prm['sc'] if not isinstance(prm['sc'],tuple) else prm['sc'][0]+(prm['sc'][1]-prm['sc'][0])*(lt/(s[2]-s[1]))
            if 'kf' in prm:
                K=prm['kf']; sc=K[-1][1]
                for (ta,va),(tb,vb) in zip(K[:-1],K[1:]):
                    if ta<=t<tb: u=(t-ta)/(tb-ta); sc=va+(vb-va)*(u*u*(3-2*u)); break
            fr=scale_about(fr,sc); al=scale_about(al,sc).astype(np.float32)[:,:,None]/255
            F=fr.astype(np.float32); B=F.copy()
            if prm.get('panel'):
                pend=prm.get('pend',s[2]); 
                if t<pend: B=add_panel(B,prm['panel'],lt,pend-s[1],out2src(int(round(s[1]*25))),isrc)
            B=over(B,OV[('b',k)]); out=F*al+B*(1-al); out=over(out,OV[('f',k)]); log.append((k,'p',isrc,round(sc,4)))
        o8=np.clip(out,0,255).astype(np.uint8)
        if PREV: o8=cv2.resize(o8,(OW,OH),interpolation=cv2.INTER_AREA)
        ff.stdin.write(o8.tobytes())
        if k%100==0: print(f'komposit {k-k0}/{k1-k0}',flush=True)
    ff.stdin.close(); ff.wait()
    json.dump(log,open(f'work/f2/{name}_log.json','w'))
    fin=f'renders/fasa2/{name}-{OW}x{OH}-25fps.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',vid,'-ss',f'{k0/25}','-t',f'{(k1-k0)/25}','-i','work/f2/audio_v2.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-shortest',fin],check=True)
    print(fin,k1-k0,'bingkai')
