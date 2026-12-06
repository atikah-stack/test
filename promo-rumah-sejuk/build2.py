import cv2, numpy as np, subprocess, wave, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/tmp/claude-0/s/406360602281/scratchpad/tiktok1/'; O=R+'out2/'
FPS=30; W,H=1080,1920
FONT='/home/user/test/lppsa-tvc/assets/fonts/barlow-condensed-latin-800-normal.woff2'
YEL=(255,212,0)
SEG={'1':[(2.45,9.26),(9.53,10.44)],
 '2':[(0.36,6.24),(7.92,14.10),(14.38,15.88),(16.12,17.30),(17.70,24.26),(24.56,28.38),(28.80,33.36)],
 '3':[(1.24,6.93),(7.22,8.02),(8.60,10.14)],
 '4':[(1.40,8.70),(8.97,14.82),(15.18,16.32)]}
CH={'1':[(2.45,"Aircon tu *aircon* lah."),(3.98,"Tapi tuan-puan, tadi tu fikir dah,"),(5.50,"nak berapa tahun kita buat rumah ni"),(7.42,"sebelum siap tu,"),(8.30,"nak suruh rumah tu *sejuk* sikit.")],
 '2':[(0.36,"Janganlah rumah lengkap"),(1.72,"dengan pagar siap gini,"),(2.92,"baru nak fikir."),(3.96,"Tapi pembinaan tu kena *fikir* dah."),
  (7.92,"Mana-mana pelanggan kita"),(9.28,"bina rumah dengan kita,"),(10.42,"boleh dah dapat"),(11.42,"promosi *Pakej Rumah Sejuk*!"),
  (14.38,"Mana-mana ambil *Pakej Silver*"),(16.12,"macam ni,"),(17.70,"kita bagi *bata merah*"),(18.94,"dekat bahagian luar."),
  (19.92,"Lepas tu kalau ambil *Pakej Gold*"),(22.06,"macam ni,"),(22.74,"dapat *bata merah* dekat bahagian luar,"),
  (24.56,"dan juga pemasangan"),(26.14,"*aluminium bubble foil*"),(27.28,"dekat bahagian atap."),
  (28.80,"Dekat dinding pun kita *kurangkan haba*,"),(31.24,"dekat atap pun kita *kurangkan haba*.")],
 '3':[(1.24,"Mari-mari kita tengok."),(2.34,"Ni bukan cerita seram,"),(3.20,"dia gelap sikit."),(3.98,"Lagu ni lah, tuan-puan,"),
  (5.00,"kalau kita pasang *aluminium bubble foil*."),(7.22,"Kita pasang"),(8.60,"sebelum kita pasang *atap*.")],
 '4':[(1.40,"Harap nak upgrade sendiri"),(2.86,"*bata merah*,"),(3.90,"nak beli pula *aluminium bubble foil* tu,"),(6.38,"makan modal jugak, tuan-puan."),
  (8.97,"Untuk *promosi* ni,"),(10.12,"kita nak *5 orang terawal* sahaja!"),(11.88,"Mana-mana orang Kelantan,"),(13.10,"orang Ganu nak bina rumah,"),(15.18,"*Klik link bawah* selalu!")]}
# ---- timeline
TL=[]
for c in '1234':
    for s,e in SEG[c]:
        for f in range(round(s*FPS),round(e*FPS)): TL.append((c,f))
def out_f(c,src):
    for k,(cc,f) in enumerate(TL):
        if cc==c and f>=round(src*FPS)-0: return k
NDLG=len(TL); HOLD=3.5; OUT=1.8
N=NDLG+round((HOLD+OUT)*FPS); T=N/FPS; OUT0=N-round(OUT*FPS)
# chunks -> out frames
chunks=[]
for c in '1234':
    for i,(s,txt) in enumerate(CH[c]): chunks.append([c,s,txt,out_f(c,s)])
for i,ch in enumerate(chunks): ch.append(chunks[i+1][3] if i+1<len(chunks) else NDLG)
# framing per chunk
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
def grab(c,f):
    cap=cv2.VideoCapture(R+f'sdr/{c}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES,f); ok,img=cap.read(); return img
alt=0; FR=[]
for c,s,txt,a,b in chunks:
    img=grab(c,TL[(a+b)//2][1]); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    fs=casc.detectMultiScale(g,1.1,6,minSize=(60,60))
    fs=[f for f in fs if f[1]<1300]
    if len(fs): x,y,w,h=max(fs,key=lambda r:r[2]); fx,fy=x+w/2,y+h/2
    else: fx,fy=540,800
    if '*' in txt: z=1.16
    else: z=[1.0,1.09][alt%2]; alt+=1
    FR.append((fx,fy,z)); print(f'{c} {s:5.2f} face={len(fs)>0} ({fx:.0f},{fy:.0f}) z={z} {txt}')
def frame_crop(img,fx,fy,z):
    if z==1.0: return img
    w,h=W/z,H/z; l=min(max(fx-w/2,0),W-w); t=min(max(fy-h*0.42,0),H-h)
    M=np.float32([[z,0,-z*l],[0,z,-z*t]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC)
chunk_of=np.zeros(N,int)-1
for i,ch in enumerate(chunks): chunk_of[ch[3]:ch[4]]=i
# ---- key times (frames)
P1=out_f('2',11.42); P1X=out_f('2',28.80); SIL=out_f('2',14.38); GOLD=out_f('2',20.90); P2=out_f('4',8.97)
BR0=out_f('4',3.90); BR1=out_f('4',6.38)
CUTS=[out_f('2',0.36),out_f('3',1.24),out_f('4',1.40),P1X]
print('frames',N,'dialog',NDLG/FPS,'P1',P1/FPS,'P1X',P1X/FPS,'P2',P2/FPS,'cuts',[c/FPS for c in CUTS])
# ---- poster
po=cv2.imread(R+'dl/poster'); ph,pw=po.shape[:2]; sc=W/pw; PH=round(ph*sc); PY=(H-PH)//2-40
bg=cv2.resize(po,(round(pw*H/ph*1.15),round(H*1.15))); bx=(bg.shape[1]-W)//2; by=(bg.shape[0]-H)//2
bg=(cv2.GaussianBlur(bg[by:by+H,bx:bx+W],(0,0),40)*0.55).astype(np.uint8)
canvas=bg.copy(); canvas[PY:PY+PH]=cv2.resize(po,(W,PH),interpolation=cv2.INTER_AREA)
def pt(x,y): return (x*sc,PY+y*sc)
TGT={'full':(540,960,1.0),'silver':(*pt(255,690),1.35),'gold':(*pt(690,690),1.35)}
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def pzoom(cx,cy,z,ay):
    hw=540/z; cx=min(max(cx,hw),W-hw); top=cy-ay/z; top=min(max(top,0),H-H/z)
    M=np.float32([[z,0,540-z*cx],[0,z,-z*top]]); return cv2.warpAffine(canvas,M,(W,H),flags=cv2.INTER_CUBIC)
def poster_at(n):
    keys=[(P1,'full'),(SIL,'silver'),(GOLD,'gold'),(P2,'full')]; cur=(540,960,1.0,960)
    for kt,name in keys:
        if n>=kt:
            t=TGT[name]; tgt=(t[0],t[1],t[2],960 if name=='full' else 860); a=ease((n-kt)/FPS/0.6)
            cur=tuple(cur[i]+(tgt[i]-cur[i])*a for i in range(4))
    cx,cy,z,ay=cur
    if n>=P2: z*=1+0.05*(n-P2)/(N-P2)
    ton=P1 if n<P1X else P2; k=ease((n-ton)/FPS/0.25); z*=1.10-0.10*k
    if z==1.0: return canvas.copy()
    return pzoom(cx,cy,z,ay*(1 if z>1.001 else 1))
# ---- outro
oimg=cv2.resize(cv2.imread('/home/user/test/hook-kolam/assets/img/o_full.jpg'),(W,H),interpolation=cv2.INTER_AREA)
obg=(cv2.GaussianBlur(oimg,(0,0),40)*0.6).astype(np.uint8)
def outro_at(n):
    z=0.94+0.06*ease((n-OUT0)/(N-OUT0)); sm=cv2.resize(oimg,(round(W*z),round(H*z)),interpolation=cv2.INTER_AREA)
    f=obg.copy(); y0=(H-sm.shape[0])//2; x0=(W-sm.shape[1])//2; f[y0:y0+sm.shape[0],x0:x0+sm.shape[1]]=sm; return f
# ---- text
def font(sz): return ImageFont.truetype(FONT,sz)
def rich(txt,sz,maxw,stroke,lh=1.08):
    f=font(sz); words=[]; hl=False
    for raw in txt.split(' '):
        pieces=[]
        for part in re.split(r'(\*)',raw):
            if part=='*': hl=not hl; continue
            if part: pieces.append((part,hl))
        words.append(pieces)
    wl=lambda w: sum(f.getlength(p) for p,_ in w)
    sp=f.getlength(' '); lines=[[]]; lw=0
    for w in words:
        if lines[-1] and lw+sp+wl(w)>maxw: lines.append([]); lw=0
        lw+=(sp if lines[-1] else 0)+wl(w); lines[-1].append(w)
    if len(lines)==2 and len(lines[1])==1 and len(lines[0])>2: lines[1].insert(0,lines[0].pop())
    lhpx=int(sz*lh); im=Image.new('RGBA',(W,lhpx*len(lines)+60),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for li,ln in enumerate(lines):
        tw=sum(wl(w) for w in ln)+sp*(len(ln)-1); x=(W-tw)/2; y=30+li*lhpx
        for w in ln:
            for p,h in w:
                ds.text((x+3,y+6),p,font=f,fill=(0,0,0,170),stroke_width=stroke,stroke_fill=(0,0,0,170))
                d.text((x,y),p,font=f,fill=YEL if h else (255,255,255),stroke_width=stroke,stroke_fill=(0,0,0)); x+=f.getlength(p)
            x+=sp
    sh=sh.filter(ImageFilter.GaussianBlur(6)); sh.alpha_composite(im); return np.array(sh), len(lines)
SUBX=-40  # shift left from TikTok buttons
subs=[]
for c,s,txt,a,b in chunks:
    im,nl=rich(txt,80,800,5); subs.append(im)
def paste(fr,rgba,cx_off,ybottom,scale=1.0,alpha=1.0):
    im=rgba
    if scale!=1.0: im=cv2.resize(rgba,(round(rgba.shape[1]*scale),round(rgba.shape[0]*scale)),interpolation=cv2.INTER_LINEAR)
    h,w=im.shape[:2]; x0=round((W-w)/2+cx_off); y0=round(ybottom-h)
    xa,ya=max(x0,0),max(y0,0); xb,yb=min(x0+w,W),min(y0+h,H)
    sub=im[ya-y0:yb-y0,xa-x0:xb-x0].astype(np.float32); al=sub[...,3:4]/255*alpha
    roi=fr[ya:yb,xa:xb].astype(np.float32); roi=roi*(1-al)+sub[...,2::-1]*al; fr[ya:yb,xa:xb]=roi.astype(np.uint8)
hook1,_=rich("RUMAH *SEJUK*",168,960,9,1.0); hook2,_=rich("TANPA HARAP *AIRCON*?",112,1000,7,1.0)
HOOKEND=round(1.9*FPS)
grad=np.linspace(0.55,0,760)[:,None,None]
# ---- transitions
def zblur(img,s):
    acc=np.zeros_like(img,np.float32)
    for k in range(5):
        z=s*(1+0.025*k); M=np.float32([[z,0,540-z*540],[0,z,960-z*960]]); acc+=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR)
    return (acc/5).astype(np.uint8)
# ---- render
caps={};pos={};last={}
def get(c,f):
    if c not in caps: caps[c]=cv2.VideoCapture(R+f'sdr/{c}.mp4'); pos[c]=-1; last[c]=None
    while pos[c]<f:
        ok,img=caps[c].read(); pos[c]+=1
        if ok: last[c]=img
    return last[c]
br=cv2.VideoCapture(R+'sdr/IMG_2319.mp4')
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','8','-pix_fmt','yuv420p',O+'video.mp4'],stdin=subprocess.PIPE)
foot=None
for n in range(N):
    if n<NDLG:
        c,f=TL[n]; img=get(c,f); ci=chunk_of[n]
        if BR0<=n<BR1:
            ok,b=br.read(); img=b if ok else img
        else: img=frame_crop(img,*FR[ci])
        foot=img
    fr=foot
    if P1<=n<P1X or n>=P2:
        pf=poster_at(n); fr=pf
        ton=P1 if n<P1X else P2
        if n-ton<4: fr=cv2.addWeighted(fr,1,np.full_like(fr,255),0.35*(1-(n-ton)/4),0)
    for cb in CUTS:
        d=n-cb
        if -5<=d<5: fr=zblur(fr,1+0.16*(1-abs(d+0.5)/5.5))
    if n>=OUT0:
        a=ease((n-OUT0)/FPS/0.45)
        o=outro_at(n)
        if a<1: fr=cv2.addWeighted(o,a,zblur(fr,1+0.12*a),1-a,0)
        else: fr=o
    fr=fr.copy()
    if n<HOOKEND:
        t=n/FPS; s=0.6+0.48*ease(t/0.14) if t<0.14 else 1.08-0.08*ease((t-0.14)/0.1)
        al=1-ease((t-1.65)/0.25)
        fr[:760]=(fr[:760]*(1-grad*al)).astype(np.uint8)
        paste(fr,hook1,0,480,s,al); t2=max(t-0.12,0); s2=0.6+0.48*ease(t2/0.14) if t2<0.14 else 1.08-0.08*ease((t2-0.14)/0.1)
        paste(fr,hook2,0,650,s2 if t>=0.12 else 0.01,al if t>=0.12 else 0)
    if n<NDLG and chunk_of[n]>=0:
        ci=chunk_of[n]; k=n-chunks[ci][3]; sc_=0.92+0.08*ease(k/3)
        paste(fr,subs[ci],SUBX,1440,sc_)
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
enc.stdin.close(); enc.wait()
# ---- audio: voice
fl=[]; i=0
for c in '1234':
    for s,e in SEG[c]:
        fl.append(f"[{'1234'.index(c)}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e-s-0.015:.3f}:d=0.015[a{i}]"); i+=1
fl.append(''.join(f'[a{k}]' for k in range(i))+f'concat=n={i}:v=0:a=1,aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,apad=whole_dur={T}[ao]')
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',R+f'sdr/{c}.mp4'] for c in '1234'],[])+['-filter_complex',';'.join(fl),'-map','[ao]','-t',str(T),'-ar','48000','-ac','2',O+'voice.wav'],check=True)
# ---- sfx
SR=48000; sfx=np.zeros(int(T*SR)+SR)
rng=np.random.default_rng(1)
def add(sig,t,db):
    i=int(t*SR); sfx[i:i+len(sig)]+=sig/np.max(np.abs(sig))*10**(db/20)
tt=np.arange(int(0.09*SR))/SR; f=900*np.exp(-tt*18)+380; pop=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*45)*np.minimum(tt/0.003,1)
tt=np.arange(int(0.7*SR))/SR; boom=np.sin(2*np.pi*np.cumsum(70*np.exp(-tt*3)+42)/SR)*np.exp(-tt*6)
nz=rng.standard_normal(len(tt)); 
for _ in range(3): nz=np.convolve(nz,np.ones(12)/12,'same')
imp=boom+0.6*nz*np.exp(-tt*30)
tt=np.arange(int(0.5*SR))/SR; nz=rng.standard_normal(len(tt)); cut=300+5000*np.sin(np.pi*tt/0.5)**2; y=np.zeros_like(nz); a=0
for k in range(len(nz)):
    al=1-np.exp(-2*np.pi*cut[k]/SR); a+=al*(nz[k]-a); y[k]=a
sw=y*np.sin(np.pi*tt/0.5)**2
add(pop,0.02,-17); add(imp,P1/FPS,-15); add(imp,P2/FPS,-15); add(sw,OUT0/FPS-0.15,-19)
s=(np.clip(sfx[:int(T*SR)],-1,1)*32767).astype(np.int16); st=np.repeat(s[:,None],2,1)
wv=wave.open(O+'sfx.wav','wb'); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(st.tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',O+'voice.wav','-i',O+'sfx.wav','-filter_complex',f'[0:a][1:a]amix=inputs=2:normalize=0,afade=t=out:st={T-0.8}:d=0.8,alimiter=limit=0.89[m]','-map','[m]','-c:a','pcm_s16le',O+'audio.wav'],check=True)
print('done',T)
