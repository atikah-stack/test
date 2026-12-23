# FULL INTEGRATED PREVIEW V2 (not final). 1080x1920, 30 fps CFR, H.264. Presenter clean cut + hook + captions + B-roll (Opt B) +
# drone/blueprint (Opt B) + speed-ramped tour with room overlays + closing. No music/SFX.
import subprocess,sys,json,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bp_comp import comp
S=sys.argv[1]; OUT=sys.argv[2]; W,H,FPS=1080,1920,30; RAW=S+'/raw1/dl/raw.bin'
# ---------- timeline constants (source seconds) ----------
CUT=(10.47,11.17)                 # clean-cut: dead pause after "...awam je, tuan puan."
PRES_END=29.60                    # tour (speed ramp) starts here
BR_IN,BR_SPLIT,BR_OUT=5.10,5.95,6.95   # V2: return to presenter just before 'Tak duk'   # B-roll Opt B (re-timed to true audio)
DR_IN=18.80; DR_N=181; DIS=6      # drone + blueprint Opt B (re-timed +0.25 s to true audio)
HOOK_ACC=2.23                     # accent on "Pasir Puteh" (true audio)
s2o=lambda s: s if s<CUT[0] else s-(CUT[1]-CUT[0])
# presenter output frames -> source time
pres_src=[n/FPS for n in range(int(round(CUT[0]*FPS)))]+[CUT[1]+n/FPS for n in range(int(round((PRES_END-CUT[1])*FPS)))]
NP=len(pres_src)
tm=json.load(open(S+'/full/w/tour_sched3.json')); tsrc=tm['src']; tV=tm['V']; sch=tm['sched']
for r in sch: r['T_in']=r['t_in']+NP/FPS; r['T_out']=r['t_out']+NP/FPS
NT=len(tsrc); N=NP+NT; FADE=15
caps=json.load(open(S+'/v2/captions_v2.json'))
# ---------- helpers ----------
c01=lambda x:min(max(x,0.0),1.0)
def smooth(x): x=c01(x); return x*x*(3-2*x)
def back(x,k=1.25): x=c01(x); x-=1; return 1+x*x*((k+1)*x+k)
def eout(x): x=c01(x); return 1-(1-x)**3
def ein(x): x=c01(x); return x*x*x
def load_layer(p):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; ys,xs=np.where(a[...,3]>0.004)
    y0,y1,x0,x1=max(ys.min()-30,0),min(ys.max()+31,H),max(xs.min()-30,0),min(xs.max()+31,W)
    pm=a[y0:y1,x0:x1,2::-1]*a[y0:y1,x0:x1,3:4]; return dict(pm=pm,al=a[y0:y1,x0:x1,3:4],box=(x0,y0,x1,y1),c=((xs.min()+xs.max())/2,(ys.min()+ys.max())/2))
def put(fr,L,op,sc=1.0,dy=0.0):
    if op<=0.003: return
    x0,y0,x1,y1=L['box']; cx,cy=L['c']
    if abs(sc-1)<1e-4:
        yy0=int(round(y0+dy)); pm,al=L['pm'],L['al']
        sl=fr[yy0:yy0+pm.shape[0],x0:x1]; sl[:]=sl*(1-al*op)+pm*255*op; return
    M=np.float32([[sc,0,cx-sc*cx],[0,sc,cy-sc*cy+dy]])
    bx0,by0=int(max(0,cx-(cx-x0)*sc-4)),int(max(0,cy-(cy-y0)*sc+dy-4)); bx1,by1=int(min(W,cx+(x1-cx)*sc+4)),int(min(H,cy+(y1-cy)*sc+dy+4))
    Mi=M.copy(); Mi[0,2]-=bx0; Mi[1,2]-=by0; Mi[0,2]+=M[0,0]*x0; Mi[1,2]+=M[1,1]*y0
    pm=cv2.warpAffine(L['pm'],Mi,(bx1-bx0,by1-by0),flags=cv2.INTER_CUBIC); al=cv2.warpAffine(L['al'],Mi,(bx1-bx0,by1-by0),flags=cv2.INTER_CUBIC)[...,None]
    sl=fr[by0:by1,bx0:bx1]; sl[:]=sl*(1-al*op)+pm*255*op
def zoom(im,s,cx=540,cy=1000):
    if abs(s-1)<1e-4: return im
    M=np.float32([[s,0,cx-s*cx],[0,s,cy-s*cy]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def decode(path,ss,fps,n=None,extra=':out_color_matrix=bt709',t=None):
    cmd=['ffmpeg','-v','error','-ss',f'{ss}','-i',path]+(['-t',str(t)] if t else [])+['-an','-vf',f'fps={fps},scale={W}:{H}:flags=accurate_rnd+full_chroma_int'+extra,'-f','rawvideo','-pix_fmt','rgb24','-']
    p=subprocess.Popen(cmd,stdout=subprocess.PIPE)
    def gen():
        while True:
            b=p.stdout.read(W*H*3)
            if len(b)<W*H*3: return
            yield np.frombuffer(b,np.uint8).reshape(H,W,3)
    return gen()
# ---------- assets ----------
HA=load_layer(S+'/full/hookly/hook_a.png'); HB=load_layer(S+'/full/hookly/hook_b.png')
yy=np.arange(H,dtype=np.float32)[:,None,None]; ND=0.26*np.clip((600-yy)/260,0,1)**0.8*np.clip((yy-120)/120,0,1)
CAP=[load_layer(S+f'/full/cap/cap_{i:02d}.png') for i in range(len(caps))]
CARD={(r['no'],l):load_layer(S+f"/v2/cards/r{r['no']:02d}_{l}.png") for r in sch for l in 'nd'}
F02=list(decode(S+'/broll/t/sdr_02.mp4',6.80,30,extra='',t=1.2)); F04=list(decode(S+'/broll/t/sdr_04.mp4',1.00,30,extra='',t=1.5))
ref=None
def lab_stats(im): L=cv2.cvtColor(im[:int(H*.55)],cv2.COLOR_RGB2LAB).reshape(-1,3).astype(np.float32); return L.mean(0),L.std(0)
def matcher(clip,ref,k=.5):
    mr,sr=lab_stats(ref); mc,sc=lab_stats(clip[len(clip)//2]); g=1+k*(sr/sc-1); o=k*(mr-mc)
    def f(im):
        L=cv2.cvtColor(im,cv2.COLOR_RGB2LAB).astype(np.float32); L=(L-mc)*g+mc+o
        return cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB)
    return f
def sharpen(im,a=.35): bl=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1+a,bl,-a,0)
def bzoom(im,s,cy=.42):
    w,h=W/s,H/s; x0=(W-w)/2; y0=(H-h)*cy; M=np.float32([[s,0,-x0*s],[0,s,-y0*s]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC)
cap=cv2.VideoCapture(S+'/drone/t/drone_slow.mp4'); DR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    DR.append(f)
# ---------- 'Tak duk, tak duk' badges (tracked to head) ----------
HEAD=json.load(open(S+'/v2/head.json'))
_hx=np.convolve([h['hx1']-62 for h in HEAD],np.ones(7)/7,'same'); _ht=np.convolve([h['top'] for h in HEAD],np.ones(7)/7,'same')
_hx[:3]=_hx[3]; _hx[-3:]=_hx[-4]; _ht[:3]=_ht[3]; _ht[-3:]=_ht[-4]
def head_at(s):
    i=min(max(int(round((s-6.8)*30)),0),len(HEAD)-1); return float(_hx[i]),float(_ht[i])
RED=(229,72,77)
def draw_badge(fr,X,Y,u,ue,zs):
    if u<0: return
    pop=back(u/0.22,1.6); ring=eout(u/0.16); x1=c01((u-0.06)/0.10); x2=c01((u-0.12)/0.10)
    op=smooth(u/0.06)*(1-smooth(ue/0.20)) if ue>0 else smooth(u/0.06)
    sc=(0.70+0.30*pop)*(1-0.15*smooth(ue/0.20) if ue>0 else 1)*zs
    if op<=0.003: return
    SS=4; R=56*sc; P=int(R+40); n=2*P*SS
    can=np.zeros((n,n),np.uint8); c=n//2; r=int(R*SS)
    disc=np.zeros((n,n),np.uint8); cv2.circle(disc,(c,c),int(r+4*sc*SS),255,-1,cv2.LINE_AA)
    if ring>0: cv2.ellipse(can,(c,c),(r,r),-90,0,360*ring,255,int(7*sc*SS),cv2.LINE_AA)
    a=int(R*0.42*SS)
    if x1>0: cv2.line(can,(c-a,c-a),(int(c-a+2*a*x1),int(c-a+2*a*x1)),255,int(10*sc*SS),cv2.LINE_AA)
    if x2>0: cv2.line(can,(c+a,c-a),(int(c+a-2*a*x2),int(c-a+2*a*x2)),255,int(10*sc*SS),cv2.LINE_AA)
    m=cv2.resize(can,(2*P,2*P),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    dk=cv2.resize(disc,(2*P,2*P),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    sh=cv2.GaussianBlur(dk,(0,0),8)*0.35
    x0,y0=int(round(X))-P,int(round(Y))-P
    xa,ya,xb,yb=max(x0,0),max(y0,0),min(x0+2*P,W),min(y0+2*P,H)
    if xa>=xb or ya>=yb: return
    mm=m[ya-y0:yb-y0,xa-x0:xb-x0,None]*op; ss=np.roll(sh,(4,0),(0,1))[ya-y0:yb-y0,xa-x0:xb-x0,None]*op
    dd=dk[ya-y0:yb-y0,xa-x0:xb-x0,None]*op*0.92*smooth(u/0.10)
    sl=fr[ya:yb,xa:xb]; sl[:]=sl*(1-ss); sl[:]=sl*(1-dd)+255*dd; sl[:]=sl*(1-mm)+np.array(RED,np.float32)*mm
# ---------- presenter zoom profile (hide clean-cut jump) ----------
FACE=(590,980)
def pres_zoom(s):
    # returns (scale, cx, cy)  — V2 keyframes
    if s<3.90: return 1.0,540,1000                                        # hook locked
    if s<BR_IN: return 1.0+0.03*smooth((s-3.90)/(BR_IN-3.90)),540,1000      # K1 digital push-in 100->103%
    if s<6.95: return 1.03,540,1000                                       # (under B-roll)
    if s<7.35: return 1.09,FACE[0],FACE[1]                                # K2 punch-in 109% on cut back ("Tak duk,")
    if s<7.43: return 1.09+0.06*smooth((s-7.35)/0.08),FACE[0],FACE[1]     # K3 punch-in 115% ("tak duk.")
    if s<7.85: return 1.15,FACE[0],FACE[1]
    if s<8.45: return 1.15-0.15*smooth((s-7.85)/0.60),FACE[0],FACE[1]     # K4 punch-out ease -> 100%
    if s<CUT[0]: return 1.0,540,1000
    if s<DR_IN: return 1.05+0.02*(s-CUT[1])/(DR_IN-CUT[1]),540,1000       # K5 clean-cut punch 105% + slow push 107%
    if s<28.15: return 1.06+0.04*smooth((s-24.83)/(28.15-24.83)),540,1000  # K6 slow push-in 106->110%
    if s<28.90: return 1.10,540,1000
    return 1.10-0.10*smooth((s-28.90)/(PRES_END-28.90)),540,1000          # K7 ease-out into tour (same take)
# ---------- encoder ----------
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',S+'/full/w/audio_v2.wav','-map','0:v','-map','1:a',
  '-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-r','30','-fps_mode','cfr','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
pres=decode(RAW,0,30,t=PRES_END+0.1); pidx=-1; pfr=None
SRCF=60000/1001; tour=decode(RAW,29.0,SRCF); tidx=-1; tfr=None; T0=29.0
log=[]; brm=None
for n in range(N):
    t=n/FPS
    if n<NP:
        s=pres_src[n]; want=int(round(s*FPS))
        while pidx<want: pfr=next(pres); pidx+=1
        if ref is None: ref=pfr.copy() if False else None
        zs,zx,zy=pres_zoom(s); fr=zoom(pfr,zs,zx,zy).astype(np.float32); kind='presenter'
        # B-roll
        if BR_IN<=s<BR_OUT:
            if brm is None:
                r5=np.array(pfr)  # current presenter frame as colour reference
                brm=(matcher(F02,r5),matcher(F04,r5))
            if s<BR_SPLIT: j=int(round((s-BR_IN)*FPS)); fr=bzoom(brm[0](F02[min(j,len(F02)-1)]),1.0+0.02*(s-BR_IN)/(BR_SPLIT-BR_IN),.40).astype(np.float32); kind='broll-F02'
            else: j=int(round((s-BR_SPLIT)*FPS)); fr=bzoom(sharpen(brm[1](F04[min(j,len(F04)-1)])),1.04+0.08*(s-BR_SPLIT)/(BR_OUT-BR_SPLIT),.42).astype(np.float32); kind='broll-F04'
        # drone + blueprint
        k=int(round((s-DR_IN)*FPS))
        if 0<=k<DR_N:
            d=comp(DR[min(k,len(DR)-1)],f'{S}/v2/bpB/o_{k:03d}.png')[...,::-1].astype(np.float32)
            a=smooth(min(1,(k+1)/DIS,(DR_N-k)/DIS)); fr=d*a+fr*(1-a); kind='drone+blueprint'
        # hook
        if t<4.0:
            def st(t,t0,t1,s0,kk,e0,e1,acc=None):
                if t<e0: u=(t-t0)/(t1-t0); op=smooth(u*1.6); sc=s0+(1-s0)*back(u,kk); dy=(1-smooth(u))*10
                else: u=(t-e0)/(e1-e0); op=1-smooth(u); sc=1-0.04*ein(u); dy=-14*smooth(u)
                if acc and acc<=t<=acc+0.36: sc*=1+0.045*np.sin(np.pi*(t-acc)/0.36)**2
                return (op if t>=t0 else 0.0),sc,dy
            a=st(t,0.00,0.34,0.86,1.2,3.46,3.80); b=st(t,0.10,0.50,0.78,1.7,3.54,3.90,HOOK_ACC)
            kk=max(a[0],b[0]); fr*=(1-ND*kk)
            put(fr,HA,*a); put(fr,HB,*b)
        # captions (source-timed)
        for i,(c0,c1,_) in enumerate(caps):
            nxt=caps[i+1][0] if i+1<len(caps) else 99
            end=min(c1+0.35,nxt)
            if c0-0.01<=s<end:
                u=(s-c0)/0.18; op=smooth(u*1.4)*(1-smooth((s-(end-0.10))/0.10)); sc=0.90+0.10*back(u,1.4)
                put(fr,CAP[i],op,sc,(1-eout(u))*8)
        if 6.95<=s<8.10:
            for c0,side in ((6.97,-1),(7.35,1)):
                hx,ht=head_at(s); bx,by=hx+side*105,ht-80
                X=zx+(bx-zx)*zs; Y=zy+(by-zy)*zs
                draw_badge(fr,X,Y,s-c0,s-7.85,zs)
        src=s
    else:
        j=n-NP; s=tsrc[j]; want=int(round((s-T0)*SRCF))
        while tidx<want: tfr=next(tour); tidx+=1
        tz=1.0+0.06*smooth((s-47.8)/2.0)-0.06*smooth((s-51.6)/1.2) if 47.8<=s<52.8 else 1.0   # K8 chandelier push-in 106%
        fr=zoom(tfr,tz,540,700).astype(np.float32); kind='tour'; src=s
        for r in sch:
            if r['T_in']-0.01<=t<=r['T_out']+0.4:
                for l,dl in (('n',0.0),('d',0.12)):
                    if t<r['T_out']: kq=eout((t-r['T_in']-dl)/0.5); al=kq; dy=(1-kq)*14
                    else: kq=min((t-r['T_out'])/0.35,1); al=1-kq; dy=-kq*6
                    put(fr,CARD[(r['no'],l)],al,1.0,dy)
        if n>=N-FADE: fr*=(N-1-n)/FADE
    enc.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    log.append([round(t,3),round(float(src),3),kind,round(float(tV[n-NP]) if n>=NP else 1.0,3)])
    if n%300==0: print(n,'/',N,flush=True)
enc.stdin.close(); enc.wait()
json.dump(dict(N=N,NP=NP,log=log,sched=sch,cut=CUT,br=[BR_IN,BR_SPLIT,BR_OUT],dr=[DR_IN,DR_IN+DR_N/FPS]),open(S+'/v2/render_log.json','w'))
print('done',N,N/FPS)
