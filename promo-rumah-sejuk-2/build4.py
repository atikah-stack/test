import cv2, numpy as np, subprocess, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/tmp/claude-0/s/406360602281/scratchpad/tr3/'; O=R+'out4/'; REPO='/home/user/test/'
FPS=30; W,H=1080,1920
BARLOW=REPO+'lppsa-tvc/assets/fonts/barlow-condensed-latin-800-normal.woff2'
INTER='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
MF='/tmp/claude-0/s/406360602281/scratchpad/fonts/package/files/montserrat-latin-%d-normal.woff2'
YEL=(245,196,58)
SEG={'1':[(1.60,5.72),(6.05,8.08),(8.42,12.26)],'2':[(1.75,6.64),(7.10,11.82),(12.08,14.86)],'3':[(0.00,1.26),(2.80,9.83),(10.08,16.78)]}
CH={'1':[(1.60,"Jangan tunggu rumah dah siap,"),(3.10,"baru fikir gano nak kurangkan haba dalam rumah."),(6.05,"Untuk mereka yang merancang nak bina rumah,"),(8.42,"jom manfaatkan promosi Pakej Rumah Sejuk"),(10.98,"dari Mahligai Idaman.")],
 '2':[(1.75,"Dengan Pakej Silver je,"),(2.98,"anda dah boleh dapat bata merah"),(4.80,"dekat bahagian dinding luar rumah."),(7.10,"Tak cukup, nak lagi?"),(8.40,"Ambil Pakej Gold."),(9.40,"Anda akan dapat bata merah bahagian luar"),(12.08,"dan juga aluminium bubble foil"),(13.78,"dekat bahagian atap.")],
 '3':[(0.0,"3, 2, 1"),(2.80,"Rumah ni bukan nak duduk sehari dua je,"),(4.70,"tapi bertahun-tahun."),(5.98,"Jadi keselesaan ni kenalah jadi keutamaan."),(9.38,"Jadi orang Kelantan, orang Ganu,"),(11.38,"mana-mana nak bina rumah tu,"),(12.92,"cepat-cepat hubungi Mahligai Idaman sekarang"),(14.66,"dan juga dapatkan promosi ini.")]}
SUBCH={'1':[(1.60,"Jangan tunggu rumah dah siap,"),(3.10,"baru fikir gano"),(4.14,"nak kurangkan haba dalam rumah."),(6.05,"Untuk mereka yang merancang"),(7.38,"nak bina rumah,"),(8.42,"jom manfaatkan promosi"),(9.60,"Pakej Rumah Sejuk"),(11.00,"dari Mahligai Idaman.")],
 '2':[(1.75,"Dengan Pakej Silver je,"),(2.98,"anda dah boleh dapat bata merah"),(4.80,"dekat bahagian dinding"),(5.80,"luar rumah."),(7.10,"Tak cukup, nak lagi?"),(8.40,"Ambil Pakej Gold."),(9.40,"Anda akan dapat bata merah"),(10.92,"bahagian luar"),(12.08,"dan juga aluminium bubble foil"),(13.78,"dekat bahagian atap.")],
 '3':[(0.0,"3, 2, 1"),(2.80,"Rumah ni bukan nak duduk"),(4.10,"sehari dua je,"),(4.70,"tapi bertahun-tahun."),(5.98,"Jadi keselesaan ni"),(7.36,"kenalah jadi keutamaan."),(9.38,"Jadi orang Kelantan,"),(10.76,"orang Ganu,"),(11.38,"mana-mana nak bina rumah tu,"),(12.92,"cepat-cepat hubungi"),(13.92,"Mahligai Idaman sekarang"),(14.66,"dan juga dapatkan promosi ini.")]}
TL=[]
for c in '123':
    for s,e in SEG[c]:
        for f in range(round(s*FPS),round(e*FPS)): TL.append((c,f))
def of(c,src):
    for k,(cc,f) in enumerate(TL):
        if cc==c and f>=round(src*FPS): return k
    return len(TL)
NDLG=len(TL); PST=of('3',12.92); OUTN=round(3.6*FPS); OUT0=PST+round(7*FPS); TAIL=OUT0-NDLG; N=OUT0+OUTN; T=N/FPS
chunks=[]
for c in '123':
    for s,txt in CH[c]: chunks.append([c,s,txt,of(c,s)])
for i,ch in enumerate(chunks): ch.append(chunks[i+1][3] if i+1<len(chunks) else NDLG+TAIL)
chunk_of=np.full(N,-1)
for i,ch in enumerate(chunks): chunk_of[ch[3]:ch[4]]=i
schunks=[]
for c in '123':
    for s_,txt in SUBCH[c]: schunks.append([c,s_,txt,of(c,s_)])
for i,ch in enumerate(schunks): ch.append(schunks[i+1][3] if i+1<len(schunks) else NDLG+round(0.3*FPS))
schunk_of=np.full(N,-1)
for i,ch in enumerate(schunks): schunk_of[ch[3]:ch[4]]=i
# key frames
HOOKN=round(2.3*FPS)
PROMO=(of('1',9.04),of('2',1.75))
SILH=(of('2',2.04),of('2',7.10)); GOLDH=(of('2',8.80),NDLG if False else of('3',0.0))
BATA1=(of('2',4.00),of('2',7.10)); BATA2=(of('2',10.14),of('2',12.08)); FOIL=(of('2',12.44),of('3',0.0))
CUTS=[of('2',1.75),of('3',0.0)]
print('T',T,'dialog',NDLG/FPS,'cuts',[c/FPS for c in CUTS],'promo',PROMO[0]/FPS,'sil',SILH[0]/FPS,'gold',GOLDH[0]/FPS,'foil',FOIL[0]/FPS)
# framing
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
def grab(c,f):
    cap=cv2.VideoCapture(R+f'sdr/{c}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES,f); return cap.read()[1]
FR=[]; alt=0
for c,s,txt,a,b in chunks:
    g=cv2.cvtColor(grab(c,TL[min((a+b)//2,NDLG-1)][1]),cv2.COLOR_BGR2GRAY)
    fs=[f for f in casc.detectMultiScale(g,1.1,6,minSize=(50,50)) if 300<f[1]+f[3]/2<1250]
    fx,fy=(fs and (max(fs,key=lambda r:r[2])[0]+max(fs,key=lambda r:r[2])[2]/2, max(fs,key=lambda r:r[2])[1]+max(fs,key=lambda r:r[2])[3]/2)) or (540,760)
    over=any(lo<=a<hi or lo<b<=hi for lo,hi in [BATA1,BATA2,FOIL])
    z=1.0 if over else [1.0,1.12][alt%2]; alt+=1
    FR.append((fx,fy,z)); print(f'{c} {s:5.2f} face={bool(fs)} ({fx:.0f},{fy:.0f}) z={z} | {txt}')
def crop(img,fx,fy,z):
    if z==1.0: return img
    w,h=W/z,H/z; l=min(max(fx-w/2,0),W-w); t=min(max(fy-h*0.38,0),H-h)
    return cv2.warpAffine(img,np.float32([[z,0,-z*l],[0,z,-z*t]]),(W,H),flags=cv2.INTER_CUBIC)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def zblur(img,s):
    acc=np.zeros_like(img,np.float32)
    for k in range(5):
        z=s*(1+0.022*k); acc+=cv2.warpAffine(img,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(W,H),flags=cv2.INTER_LINEAR)
    return (acc/5).astype(np.uint8)
# ---- text helpers
def rgba_paste(fr,im,x0,y0,alpha=1.0,scale=1.0):
    if scale!=1.0:
        h0,w0=im.shape[:2]; im=cv2.resize(im,(max(1,round(w0*scale)),max(1,round(h0*scale))),interpolation=cv2.INTER_LINEAR)
        x0-= (im.shape[1]-w0)/2; y0-=(im.shape[0]-h0)/2
    x0,y0=round(x0),round(y0); h,w=im.shape[:2]
    xa,ya=max(x0,0),max(y0,0); xb,yb=min(x0+w,W),min(y0+h,H)
    if xb<=xa or yb<=ya: return
    s=im[ya-y0:yb-y0,xa-x0:xb-x0].astype(np.float32); a=s[...,3:4]/255*alpha
    r=fr[ya:yb,xa:xb].astype(np.float32); fr[ya:yb,xa:xb]=(r*(1-a)+s[...,2::-1]*a).astype(np.uint8)
def wrap(f,txt,maxw):
    lines=[[]]
    for w in txt.split():
        t=' '.join(lines[-1]+[w])
        if lines[-1] and f.getlength(t)>maxw: lines.append([w])
        else: lines[-1].append(w)
    if len(lines)==2 and len(lines[1])==1 and len(lines[0])>2: lines[1].insert(0,lines[0].pop())
    return [' '.join(l) for l in lines]
SF=ImageFont.truetype(MF%600,46)
def sub_img(txt):
    lines=wrap(SF,txt,900); lh=58; px,py=24,10
    tw=max(SF.getlength(l) for l in lines); bw=int(tw+2*px); bh=lh*len(lines)+2*py
    im=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,bw-1,bh-1),radius=14,fill=(22,22,22,205))
    for i,l in enumerate(lines): d.text(((bw-SF.getlength(l))/2,py+i*lh+2),l,font=SF,fill=(255,255,255))
    return np.array(im)
def title_img(text,col,sz,maxw=900):
    f=ImageFont.truetype(MF%800,sz)
    while f.getlength(text)>maxw: sz-=2; f=ImageFont.truetype(MF%800,sz)
    tw=f.getlength(text); bb=f.getbbox(text)
    im=Image.new('RGBA',(int(tw)+80,bb[3]+60),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    ds.text((40,36),text,font=f,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(9))
    d.text((40,30),text,font=f,fill=col); sh.alpha_composite(im); return np.array(sh)
def two_part(parts,sz,maxw=900):
    f=ImageFont.truetype(MF%800,sz)
    while f.getlength(''.join(t for t,_ in parts))>maxw: sz-=2; f=ImageFont.truetype(MF%800,sz)
    tw=f.getlength(''.join(t for t,_ in parts)); bb=f.getbbox('A')
    im=Image.new('RGBA',(int(tw)+80,bb[3]+60),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); x=40
    for t,c in parts: ds.text((x,36),t,font=f,fill=(0,0,0,150)); d.text((x,30),t,font=f,fill=c); x+=f.getlength(t)
    sh=sh.filter(ImageFilter.GaussianBlur(9)); sh.alpha_composite(im); return np.array(sh)
WH=(255,255,255)
SUBS=[sub_img(ch[2]) for ch in schunks]
HOOKA=title_img("JANGAN TUNGGU",WH,110); HOOKB=title_img("RUMAH SIAP!",YEL,145)
TPA=title_img("PROMOSI",WH,110); TPB=title_img("PAKEJ RUMAH SEJUK",YEL,145)
TSIL=two_part([("PAKEJ ",WH),("SILVER",YEL)],96)
TGOLD=two_part([("PAKEJ ",WH),("GOLD",YEL)],96)
lg=cv2.imread(REPO+'lppsa-tvc/assets/img/logo.png',cv2.IMREAD_UNCHANGED); ys,xs=np.where(lg[...,3]>10); lg=lg[ys.min():ys.max()+1,xs.min():xs.max()+1]
lw=124; lg=cv2.resize(lg,(lw,round(lg.shape[0]*lw/lg.shape[1])),interpolation=cv2.INTER_AREA)
LOGO=np.zeros((lg.shape[0],lg.shape[1],4),np.uint8); LOGO[...,:3]=255; LOGO[...,3]=lg[...,3]
def pop_scale(k):
    t=k/FPS; return 0.7+0.4*ease(t/0.12) if t<0.12 else 1.1-0.1*ease((t-0.12)/0.1)
# ---- overlay cards (real footage, labelled)
CW,CHh=460,276
LF=ImageFont.truetype(MF%700,24)
def card_frame(src,label):
    img=cv2.resize(src,(CW,CHh),interpolation=cv2.INTER_AREA)
    im=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).convert('RGBA')
    mask=Image.new('L',(CW,CHh),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,CW-1,CHh-1),radius=28,fill=255)
    out=Image.new('RGBA',(CW+16,CHh+16),(0,0,0,0)); d=ImageDraw.Draw(out)
    d.rounded_rectangle((0,0,CW+15,CHh+15),radius=34,fill=(255,255,255,255))
    out.paste(im,(8,8),mask); d=ImageDraw.Draw(out)
    lw=LF.getlength(label)+40; x0=(CW+16-lw)/2; y0=CHh-40
    d.rounded_rectangle((x0,y0,x0+lw,y0+36),radius=18,fill=(255,207,0,255))
    d.text((x0+20,y0+4),label,font=LF,fill=(20,20,20))
    return np.array(out)
bcap=cv2.VideoCapture(R+'sdr/bata.mp4'); fcap=cv2.VideoCapture(R+'sdr/IMG_2319.mp4')
def nextf(cap,y0,y1):
    ok,img=cap.read()
    if not ok: cap.set(cv2.CAP_PROP_POS_FRAMES,0); ok,img=cap.read()
    return img[y0:y1]
po=cv2.imread('/tmp/claude-0/s/406360602281/scratchpad/tr2/dl/poster'); ph,pw=po.shape[:2]; PH=round(ph*W/pw); PY=(H-PH)//2
bgp=cv2.resize(po,(round(pw*H/ph*1.15),round(H*1.15))); bx=(bgp.shape[1]-W)//2; by=(bgp.shape[0]-H)//2
bgp=(cv2.GaussianBlur(bgp[by:by+H,bx:bx+W],(0,0),40)*0.55).astype(np.uint8)
PCAN=bgp.copy(); PCAN[PY:PY+PH]=cv2.resize(po,(W,PH),interpolation=cv2.INTER_AREA)
def poster_at(k):
    z=(1.07-0.07*ease(k/FPS/0.3))*(1+0.035*k/(OUT0-PST))
    return cv2.warpAffine(PCAN,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(W,H),flags=cv2.INTER_CUBIC)
# ---- outro
oimg=cv2.resize(cv2.imread(REPO+'hook-kolam/assets/img/o_full.jpg'),(W,H),interpolation=cv2.INTER_AREA)
CARDS=[(143,198,543,662),(653,250,1028,770)]; PINS=[(478,880),(742,995)]
def outro_at(k):
    t=k/FPS; A=2.4
    base=oimg.copy()
    if t<A:
        for i,(x0,y0,x1,y1) in enumerate(CARDS):
            s=1+0.022*np.sin(np.pi*min(t/A,1))*(1 if i==0 else 0.8); ph=0.06*np.sin(2*np.pi*t/A+i)
            cw,chh=x1-x0+16,y1-y0+16; cut=oimg[y0-8:y1+8,x0-8:x1+8]
            sc=cv2.resize(cut,(round(cw*s),round(chh*s)),interpolation=cv2.INTER_CUBIC)
            cx,cy=(x0+x1)/2,(y0+y1)/2-6*np.sin(np.pi*min(t/A,1))
            X=round(cx-sc.shape[1]/2); Y=round(cy-sc.shape[0]/2)
            m=np.zeros(sc.shape[:2],np.float32); m[6:-6,6:-6]=1; m=cv2.GaussianBlur(m,(9,9),3)[...,None]
            roi=base[Y:Y+sc.shape[0],X:X+sc.shape[1]].astype(np.float32); base[Y:Y+sc.shape[0],X:X+sc.shape[1]]=(roi*(1-m)+sc*m).astype(np.uint8)
        ov=base.copy()
        for i,(px,py) in enumerate(PINS):
            for j in range(2):
                p=((t*1.1+j*0.5+i*0.25)%1.0); r=int(18+60*p); a=(1-p)*0.8*(1-ease((t-A+0.4)/0.4))
                if a>0.02:
                    lay=base.copy(); cv2.circle(lay,(px,py),r,(40,40,235),4,cv2.LINE_AA); ov=cv2.addWeighted(lay,a,ov,1-a,0) if False else ov
                    cv2.circle(ov,(px,py),r,(60,60,240),4,cv2.LINE_AA); base=cv2.addWeighted(ov,a,base,1-a,0); ov=base.copy()
    z=1.06-0.06*ease(t/A)
    return base if z<=1.0005 else cv2.warpAffine(base,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(W,H),flags=cv2.INTER_CUBIC)
# ---- render
caps={};pos={};last={}
def get(c,f):
    if c not in caps: caps[c]=cv2.VideoCapture(R+f'sdr/{c}.mp4'); pos[c]=-1; last[c]=None
    while pos[c]<f:
        ok,img=caps[c].read(); pos[c]+=1
        if ok: last[c]=img
    return last[c]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','8','-pix_fmt','yuv420p',O+'video.mp4'],stdin=subprocess.PIPE)
foot=None; cover=None
for n in range(N):
    if n<NDLG:
        c,f=TL[n]; ci=chunk_of[n]; foot=crop(get(c,f),*FR[ci])
    fr=foot.copy()
    for cb in CUTS:
        d=n-cb
        if -5<=d<5: fr=zblur(fr,1+0.15*(1-abs(d+0.5)/5.5))
    inpost=PST<=n<OUT0
    if not inpost: rgba_paste(fr,LOGO,(W-LOGO.shape[1])/2,88-LOGO.shape[0]/2)
    def two(a,b,rng):
        if rng[0]<=n<rng[1]:
            al=1-ease((n-rng[1]+6)/6); k=n-rng[0]
            rgba_paste(fr,a,(W-a.shape[1])/2,305-a.shape[0]/2-3,al,pop_scale(k))
            rgba_paste(fr,b,(W-b.shape[1])/2,450-b.shape[0]/2-3,al if k>=4 else 0,pop_scale(max(k-4,0)))
    two(HOOKA,HOOKB,(0,HOOKN))
    def hdr(img,rng,y):
        if rng[0]<=n<rng[1]:
            al=1-ease((n-rng[1]+6)/6); rgba_paste(fr,img,(W-img.shape[1])/2,y,al,pop_scale(n-rng[0]))
    two(TPA,TPB,PROMO); hdr(TSIL,SILH,175); hdr(TGOLD,GOLDH,175)
    for rng,cap,yy,label in [(BATA1,bcap,(620,1300),"BATA MERAH • DINDING LUAR"),(BATA2,bcap,(620,1300),"BATA MERAH • BAHAGIAN LUAR"),(FOIL,fcap,(700,1350),"ALUMINIUM BUBBLE FOIL • ATAP")]:
        if rng[0]<=n<rng[1]:
            k=n-rng[0]; al=ease(k/5)*(1-ease((n-rng[1]+5)/5)); cf=card_frame(nextf(cap,*yy),label)
            rgba_paste(fr,cf,(W-cf.shape[1])/2,305+30*(1-ease(k/6)),al)
    if inpost:
        k=n-PST; pf=poster_at(k); fr=pf if k>=4 else cv2.addWeighted(pf,1,np.full_like(pf,255),0.3*(1-k/4),0)
    if schunk_of[n]>=0 and n<OUT0:
        ci=schunk_of[n]; im=SUBS[ci]; k=n-schunks[ci][3]; yc=1440 if inpost else 1261
        rgba_paste(fr,im,(W-im.shape[1])/2,yc-im.shape[0]/2,min(1,0.4+k/3))
    if n>=OUT0:
        k=n-OUT0; a=ease(k/FPS/0.45); o=outro_at(k)
        fr=o if a>=1 else cv2.addWeighted(o,a,zblur(fr,1+0.12*a),1-a,0)
    if n==round(3.0*FPS): cover=foot.copy()
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
enc.stdin.close(); enc.wait()
cv=cover.copy(); rgba_paste(cv,LOGO,(W-LOGO.shape[1])/2,88-LOGO.shape[0]/2); rgba_paste(cv,HOOKA,(W-HOOKA.shape[1])/2,305-HOOKA.shape[0]/2-3); rgba_paste(cv,HOOKB,(W-HOOKB.shape[1])/2,450-HOOKB.shape[0]/2-3); cv2.imwrite(O+'cover.jpg',cv,[cv2.IMWRITE_JPEG_QUALITY,95])
# ---- audio
fl=[];i=0
for c in '123':
    for s,e in SEG[c]:
        fl.append(f"[{'123'.index(c)}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e-s-0.015:.3f}:d=0.015[a{i}]"); i+=1
fl.append(''.join(f'[a{k}]' for k in range(i))+f'concat=n={i}:v=0:a=1,aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,apad=whole_dur={T}[ao]')
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',R+f'sdr/{c}.mp4'] for c in '123'],[])+['-filter_complex',';'.join(fl),'-map','[ao]','-t',str(T),'-ar','48000','-ac','2',O+'voice.wav'],check=True)
mus=REPO+'gubah-bina/assets/audio/music-elevenlabs.mp3'; moff=max(0,51.8-T)
dl=(NDLG+6)/FPS
vol=f"if(lt(t,{dl}),0.13,0.13+0.22*min(1,(t-{dl})/0.6))"
SFXD=REPO+'lot-kg-wek/assets/sfx/'
ev=[('pop.mp3',0.05,0.35)]+[('whoosh-short.mp3',c/FPS-0.2,0.35) for c in CUTS]+[('pop.mp3',x/FPS,0.3) for x in (PROMO[0],SILH[0],GOLDH[0])]+[('click-soft.mp3',x/FPS,0.35) for x in (BATA1[0],BATA2[0],FOIL[0])]+[('impact-bass-1.mp3',PST/FPS,0.28)]+[('whoosh.mp3',OUT0/FPS-0.15,0.45),('sparkle.mp3',OUT0/FPS+0.5,0.18)]
ins=['-i',O+'voice.wav','-ss',str(moff),'-i',mus]; fl=[f"[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume='{vol}':eval=frame,afade=t=in:d=0.4,afade=t=out:st={T-1.0}:d=1.0[m]"]
for j,(f,t,v) in enumerate(ev):
    ins+=['-i',SFXD+f]; fl.append(f"[{j+2}:a]aresample=48000,volume={v},adelay={int(max(t,0)*1000)}|{int(max(t,0)*1000)}[s{j}]")
fl.append('[0:a][m]'+''.join(f'[s{j}]' for j in range(len(ev)))+f'amix=inputs={len(ev)+2}:normalize=0:duration=first,alimiter=limit=0.89[out]')
subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fl),'-map','[out]','-ac','2','-c:a','pcm_s16le',O+'audio.wav'],check=True)
print('done',T)
