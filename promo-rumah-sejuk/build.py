import cv2, numpy as np, subprocess, wave, json, sys
R='/tmp/claude-0/s/406360602281/scratchpad/tiktok1/'
FPS=30; W,H=1080,1920
def rms_track(c):
    w=wave.open(R+f'tr/{c}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32); return a
AUD={c:rms_track(c) for c in '1234'}
def snap(c,t,r=0.08):
    a=AUD[c]; best=t; bv=1e18
    for x in np.arange(t-r,t+r+1e-6,1/FPS):
        i=int(x*16000); v=np.mean(a[max(0,i-160):i+160]**2) if i>0 else 1e18
        if v<bv: bv,best=v,x
    return round(best*FPS)/FPS
# (clip, start, end, punch)
SEG=[('1',2.30,9.18,1.0),('1',9.56,10.42,1.12),
 ('2',0.36,7.67,1.0),('2',7.92,14.10,1.08),('2',14.35,15.88,1.0),('2',16.12,17.30,1.0),('2',17.68,24.26,1.0),('2',24.54,28.39,1.0),('2',28.77,31.10,1.08),('2',31.10,33.40,1.15),
 ('3',1.40,2.30,1.0),('3',2.50,3.83,1.1),('3',4.06,7.05,1.0),('3',7.30,8.04,1.08),('3',8.62,10.62,1.0),
 ('4',1.38,8.71,1.0),('4',8.97,14.83,1.0),('4',15.17,16.35,1.0)]
SEG=[(c,snap(c,s),snap(c,e),p) for c,s,e,p in SEG]
# timeline entries
TL=[]; t=0.0
for i,(c,s,e,p) in enumerate(SEG):
    f0,f1=round(s*FPS),round(e*FPS)
    for f in range(f0,f1): TL.append(dict(c=c,f=f,src=f/FPS,p=p,seg=i))
def out_t(c,src):
    for k,x in enumerate(TL):
        if x['c']==c and x['src']>=src-1e-6: return k/FPS
DIALOG_END=len(TL)/FPS
P_ON1=out_t('2',11.0); P_OFF1=out_t('2',28.77); SIL=out_t('2',14.35); GOLD=out_t('2',20.52); P_ON2=out_t('4',8.97)
BR0=out_t('4',4.05); BR1=out_t('4',6.25)
HOLD=3.5; OUT=1.8; XF=0.4
TOTAL=DIALOG_END+HOLD+OUT
print('dialog',DIALOG_END,'total',TOTAL,P_ON1,SIL,GOLD,P_OFF1,P_ON2,BR0,BR1)
json.dump(dict(seg=SEG),open(R+'out/seg.json','w'))
# poster canvas
po=cv2.imread(R+'dl/poster'); ph,pw=po.shape[:2]; sc=W/pw; PH=round(ph*sc)
bg=cv2.resize(po,(round(pw*H/ph*1.15),round(H*1.15)))
bx=(bg.shape[1]-W)//2; by=(bg.shape[0]-H)//2; bg=bg[by:by+H,bx:bx+W]
bg=cv2.GaussianBlur(bg,(0,0),40); bg=(bg*0.55).astype(np.uint8)
PY=(H-PH)//2-40
canvas=bg.copy(); canvas[PY:PY+PH]=cv2.resize(po,(W,PH),interpolation=cv2.INTER_AREA)
def pt(x,y): return (x*sc, PY+y*sc)
TGT={'full':(540,PY+PH/2,1.0),'silver':(*pt(250,680),1.5),'gold':(*pt(690,690),1.5)}
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def zoom(img,cx,cy,z,ax=540,ay=960):
    M=np.float32([[z,0,ax-z*cx],[0,z,ay-z*cy]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def poster_state(t):
    # returns cx,cy,z
    keys=[(P_ON1,'full'),(SIL,'silver'),(GOLD,'gold'),(P_ON2,'full')]
    cur=TGT['full']; 
    for k,(kt,name) in enumerate(keys):
        if t>=kt:
            prev=cur; cur=TGT[name]; a=ease((t-kt)/0.6)
            cur=tuple(prev[i]+(cur[i]-prev[i])*a for i in range(3))
    return cur
def poster_frame(t,ton):
    cx,cy,z=poster_state(t)
    if t>=P_ON2: z*=1+0.05*(t-P_ON2)/(TOTAL-P_ON2)
    k=ease((t-ton)/0.3); z*=1.06-0.06*k
    hw=540/z; cx=min(max(cx,hw),W-hw); hh=960/z; cy=min(max(cy,hh),H-hh)
    return zoom(canvas,cx,cy,z), k
oimg=cv2.imread('/home/user/test/hook-kolam/assets/img/o_full.jpg'); oimg=cv2.resize(oimg,(W,H),interpolation=cv2.INTER_AREA)
obg=(cv2.GaussianBlur(oimg,(0,0),40)*0.6).astype(np.uint8)
def outro_frame(t):
    x=(t-(TOTAL-OUT))/OUT; z=0.94+0.06*ease(x) if True else 1
    sm=cv2.resize(oimg,(round(W*z),round(H*z)),interpolation=cv2.INTER_AREA)
    f=obg.copy(); y0=(H-sm.shape[0])//2; x0=(W-sm.shape[1])//2; f[y0:y0+sm.shape[0],x0:x0+sm.shape[1]]=sm
    return f
# readers
caps={}; pos={}; last={}
def get(c,f):
    if c not in caps: caps[c]=cv2.VideoCapture(R+f'sdr/{c}.mp4'); pos[c]=-1; last[c]=None
    cap=caps[c]
    while pos[c]<f:
        ok,img=cap.read(); pos[c]+=1
        if ok: last[c]=img
    return last[c]
br=cv2.VideoCapture(R+'sdr/IMG_2319.mp4')
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','8','-pix_fmt','yuv420p',R+'out/video.mp4'],stdin=subprocess.PIPE)
N=round(TOTAL*FPS); lastfoot=None
for n in range(N):
    t=n/FPS
    if n<len(TL):
        x=TL[n]; img=get(x['c'],x['f'])
        if x['p']!=1.0: img=zoom(img,540,820,x['p'],540,820)
        if BR0<=t<BR1:
            ok,b=br.read(); img=b if ok else img
        foot=img
    else: foot=lastfoot
    lastfoot=foot
    ton=None
    if P_ON1<=t<P_OFF1: ton=P_ON1
    elif t>=P_ON2: ton=P_ON2
    fr=foot
    if ton is not None:
        pf,k=poster_frame(t,ton); fr=cv2.addWeighted(pf,k,foot,1-k,0) if k<1 else pf
    if t>=TOTAL-OUT:
        a=ease((t-(TOTAL-OUT))/XF); fr=cv2.addWeighted(outro_frame(t),a,fr,1-a,0)
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
enc.stdin.close(); enc.wait()
# audio
parts=[]; fl=[]
for i,(c,s,e,p) in enumerate(SEG):
    fl.append(f"[{'1234'.index(c)}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={e-s-0.02:.3f}:d=0.02[a{i}]")
fl.append(''.join(f'[a{i}]' for i in range(len(SEG)))+f'concat=n={len(SEG)}:v=0:a=1,apad=whole_dur={TOTAL},afade=t=out:st={DIALOG_END+HOLD+OUT-1.0}:d=1.0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
cmd=['ffmpeg','-v','error','-y']+sum([['-i',R+f'sdr/{c}.mp4'] for c in '1234'],[])+['-filter_complex',';'.join(fl),'-map','[ao]','-t',str(TOTAL),'-c:a','pcm_s16le',R+'out/audio.wav']
subprocess.run(cmd,check=True)
print('done',N)
