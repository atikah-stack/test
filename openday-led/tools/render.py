# Open Day LED stand motion graphic: 1080x3240, 30fps, 7s seamless loop, built from poster layers.
import cv2, numpy as np, subprocess, math, sys
W,H,FPS,DUR=1080,3240,30,7.0
N=int(DUR*FPS)
P='/home/user/test/openday-led/'
src=cv2.imread(P+'assets/img/poster-1080.png').astype(np.float32)/255
OUT=sys.argv[1] if len(sys.argv)>1 else P+'renders/openday-led-1080x3240.mp4'
PREV=sys.argv[2] if len(sys.argv)>2 else None

def ring_color(x0,y0,x1,y1,r=6):
    X0,Y0,X1,Y1=max(0,x0-r),max(0,y0-r),min(W,x1+r),min(H,y1+r)
    reg=src[Y0:Y1,X0:X1]; m=np.ones(reg.shape[:2],bool); m[(y0-Y0)+2:(y1-Y0)-2,(x0-X0)+2:(x1-X0)-2]=False
    return np.median(reg[m],axis=0)
def fg_mask(x0,y0,x1,y1,th=0.13):
    r=src[y0:y1,x0:x1]; bg=ring_color(x0,y0,x1,y1)
    d=np.abs(r-bg[None,None,:]).max(2); m=(d>th).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    return cv2.dilate(m,np.ones((9,9),np.uint8))
def rect_mask(x0,y0,x1,y1,f=8):
    m=np.zeros((y1-y0,x1-x0),np.uint8); m[f:-f,f:-f]=255
    return m

# ---- layers ----
L={}
def add(name,rect,kind):
    x0,y0,x1,y1=rect
    m=fg_mask(*rect) if kind=='text' else np.full((y1-y0,x1-x0),255,np.uint8)
    L[name]=dict(rect=rect,kind=kind,mask=m)
add('logo',(362,100,725,326),'text')
add('house',(0,340,348,690),'rect')
add('bldg',(792,300,1080,745),'rect')
add('open',(318,390,792,570),'text')
add('day',(366,570,792,750),'text')
add('mi',(120,752,968,846),'text')
add('y2026',(120,846,968,948),'text')
add('tag',(262,946,820,1070),'text')
add('dua',(104,1116,976,1262),'text')
add('photo1',(58,1254,1028,1756),'rect')
add('date1',(176,1758,884,1872),'text')
add('photo2',(58,1898,1028,2410),'rect')
add('date2',(176,2412,884,2528),'text')
add('info1',(246,2556,1040,2776),'rect')
add('info2',(246,2780,1040,2970),'rect')
add('info3',(246,2972,1040,3138),'rect')
leaves=[(372,20,440,78),(218,296,282,352),(840,656,904,712),(978,920,1068,996),(108,1012,176,1072),(26,2594,102,2662)]
for i,r in enumerate(leaves): add(f'leaf{i}',r,'text')

# ---- background plate: inpaint every layer area ----
plate=src.copy()
for k,l in L.items():
    x0,y0,x1,y1=l['rect']
    if l['kind']=='text':
        reg=(src[y0:y1,x0:x1]*255).astype(np.uint8)
        fine=cv2.inpaint(reg,l['mask'],9,cv2.INPAINT_TELEA).astype(np.float32)/255
        a=cv2.GaussianBlur(l['mask'].astype(np.float32)/255,(0,0),2)[...,None]
        plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+cv2.GaussianBlur(fine,(0,0),1.5)*a
    else:
        c=ring_color(x0,y0,x1,y1,10)
        a=np.zeros((y1-y0,x1-x0),np.float32); f=6; a[f:-f,f:-f]=1; a=cv2.GaussianBlur(a,(0,0),6)[...,None]
        plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+c[None,None,:]*a
for k,l in L.items():
    x0,y0,x1,y1=l['rect']
    a=l['mask'].astype(np.float32)/255
    if l['kind']=='text': a=cv2.GaussianBlur(a,(0,0),1.2)
    else:
        a=np.zeros_like(a); f=10; a[f:-f,f:-f]=1; a=cv2.GaussianBlur(a,(0,0),5)
    l['img']=src[y0:y1,x0:x1].copy(); l['a']=a

# ---- helpers ----
def clamp(x): return max(0.0,min(1.0,x))
def ease_out(x): x=clamp(x); return 1-(1-x)**3
def ease_inout(x): x=clamp(x); return x*x*(3-2*x)
def back_out(x,s=1.8):
    x=clamp(x); x-=1; return x*x*((s+1)*x+s)+1
def prog(t,a,b): return clamp((t-a)/(b-a))

def draw(canvas,l,tx=0,ty=0,sc=1.0,op=1.0,wipe=None):
    if op<=0.001: return
    x0,y0,x1,y1=l['rect']; w,h=x1-x0,y1-y0
    img,a=l['img'],l['a']
    if wipe is not None:
        a=a.copy(); cut=int(w*wipe); feather=40
        ramp=np.clip((cut-np.arange(w))/feather+1,0,1); a=a*ramp[None,:]
    mg=int(max(abs(tx),abs(ty))+max(w,h)*abs(sc-1)+20)
    X0,Y0=max(0,x0-mg),max(0,y0-mg); X1,Y1=min(W,x1+mg),min(H,y1+mg)
    cx,cy=w/2,h/2
    M=np.float32([[sc,0,(x0-X0)+tx+cx-sc*cx],[0,sc,(y0-Y0)+ty+cy-sc*cy]])
    wi=cv2.warpAffine(img,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    wa=cv2.warpAffine(a,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,None]*op
    canvas[Y0:Y1,X0:X1]=canvas[Y0:Y1,X0:X1]*(1-wa)+wi*wa

def flag_warp(canvas,rect,t,amp=5.0,lam=150,speed=1/1.75,phase=0):
    x0,y0,x1,y1=rect; w,h=x1-x0,y1-y0
    reg=src[y0:y1,x0:x1]
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    wx=np.clip(X/(w*0.25),0,1)*np.clip((w-X)/(w*0.12),0,1)
    wy=np.clip(Y/(h*0.12),0,1)*np.clip((h-Y)/(h*0.12),0,1)
    win=wx*wy
    ph=2*np.pi*(X/lam - t*speed)+phase
    dy=amp*np.sin(ph)*win; dx=amp*0.35*np.cos(ph)*win
    out=cv2.remap(reg,X+dx,Y+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    shade=1+0.07*np.cos(ph)*win
    canvas[y0:y1,x0:x1]=np.clip(out*shade[...,None],0,1)

def sweep(canvas,rect,p,mask=None,width=120,strength=0.55,color=(1,1,1)):
    if p<=0 or p>=1: return
    x0,y0,x1,y1=rect; w,h=x1-x0,y1-y0
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    pos=-width+(w+h*0.5+2*width)*p
    d=(X+Y*0.5)-pos
    band=np.exp(-(d/width)**2)*strength
    if mask is not None: band=band*mask
    canvas[y0:y1,x0:x1]=np.clip(canvas[y0:y1,x0:x1]+band[...,None]*np.array(color,np.float32),0,1)

def glow(canvas,rect,mask,amt,color):
    if amt<=0.003: return
    x0,y0,x1,y1=rect
    g=cv2.GaussianBlur(mask,(0,0),9)[...,None]*amt
    canvas[y0:y1,x0:x1]=np.clip(canvas[y0:y1,x0:x1]+g*np.array(color,np.float32),0,1)

# gold border mask within location section, red text masks for pulses
sec=(40,1150,1042,2548)
r=src[sec[1]:sec[3],sec[0]:sec[2]]
hsv=cv2.cvtColor((r*255).astype(np.uint8),cv2.COLOR_BGR2HSV)
goldm=((hsv[...,0]>10)&(hsv[...,0]<32)&(hsv[...,1]>60)&(hsv[...,2]>150)).astype(np.float32)
goldm=cv2.GaussianBlur(cv2.dilate(goldm,np.ones((3,3),np.uint8)),(0,0),1.5)
def redmask(rect):
    x0,y0,x1,y1=rect; h=cv2.cvtColor((src[y0:y1,x0:x1]*255).astype(np.uint8),cv2.COLOR_BGR2HSV)
    return (((h[...,0]<10)|(h[...,0]>170))&(h[...,1]>120)&(h[...,2]>120)).astype(np.float32)
R100=(522,2850,926,2904); RDAF=(522,3046,968,3104)
m100=redmask(R100); mDAF=redmask(RDAF)
WEB=(300,3164,804,3222)
wm=cv2.cvtColor((src[WEB[1]:WEB[3],WEB[0]:WEB[2]]*255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
webm=(wm>200).astype(np.float32)
icons=[(292,2590,446,2750),(304,2808,438,2940),(318,2980,424,3124)]

rng=np.random.default_rng(7)
spark=[]
regions=[(70,1160,1010,2540),(260,2570,1030,3130),(130,840,960,960)]
for i in range(46):
    rg=regions[i%3]
    spark.append((rng.uniform(rg[0],rg[2]),rng.uniform(rg[1],rg[3]),rng.uniform(2.1,6.2),rng.uniform(0.5,0.9),rng.uniform(5,11)))
def draw_sparks(canvas,t):
    for (x,y,t0,d,s) in spark:
        p=(t-t0)/d
        if p<0 or p>1: continue
        a=math.sin(math.pi*p)*0.85; sz=s*(0.6+0.4*math.sin(math.pi*p))
        xi,yi=int(x),int(y); R=int(sz*3)+2
        X0,Y0,X1,Y1=max(0,xi-R),max(0,yi-R),min(W,xi+R),min(H,yi+R)
        X,Y=np.meshgrid(np.arange(X0,X1)-x,np.arange(Y0,Y1)-y)
        st=np.exp(-(np.abs(X)*np.abs(Y))/(sz*0.5))*np.exp(-(X**2+Y**2)/(2*(sz*1.6)**2))
        core=np.exp(-(X**2+Y**2)/(2*(sz*0.35)**2))
        v=np.clip(st+core,0,1)*a
        canvas[Y0:Y1,X0:X1]=np.clip(canvas[Y0:Y1,X0:X1]+v[...,None]*np.array([0.45,0.85,1.0],np.float32),0,1)

KFLAG=(30,64,326,262); TFLAG=(800,138,1054,344)
def frame(t):
    c=plate.copy()
    # flags always waving
    flag_warp(c,KFLAG,t,amp=5,lam=170,phase=0); flag_warp(c,TFLAG,t,amp=5,lam=150,phase=1.3)
    # leaves float (loop-safe)
    lo=ease_out(prog(t,0.0,0.6))*(1-ease_inout(prog(t,6.65,7.0)))
    for i in range(len(leaves)):
        l=L[f'leaf{i}']; ph=2*math.pi*(t/DUR)+i*1.1
        draw(c,l,tx=8*math.sin(ph),ty=10*math.sin(ph*1+0.7)-4,op=1.0)
    end=ease_inout(prog(t,6.65,7.0))
    vis=1-end
    def V(a,b): return ease_out(prog(t,a,b))*vis
    # opening
    p=prog(t,0.1,0.6); draw(c,L['logo'],sc=0.85+0.15*back_out(p,1.4),op=V(0.1,0.45))
    p=ease_out(prog(t,0.15,0.85)); draw(c,L['house'],tx=-40*(1-p),sc=1.05-0.05*p,op=V(0.15,0.6))
    p=ease_out(prog(t,0.2,0.9)); draw(c,L['bldg'],tx=40*(1-p),sc=1.05-0.05*p,op=V(0.2,0.65))
    # headline
    p=ease_out(prog(t,1.0,1.35)); draw(c,L['open'],tx=-320*(1-p),op=V(1.0,1.25))
    p=ease_out(prog(t,1.12,1.47)); draw(c,L['day'],tx=320*(1-p),op=V(1.12,1.37))
    p=ease_out(prog(t,1.28,1.6)); draw(c,L['mi'],ty=46*(1-p),op=V(1.28,1.55))
    p=prog(t,1.42,1.82); draw(c,L['y2026'],sc=0.6+0.4*back_out(p,2.2),op=V(1.42,1.6))
    p=ease_inout(prog(t,1.6,2.05)); draw(c,L['tag'],op=V(1.6,1.75),wipe=p if p<1 else None)
    # locations (in place of gift section)
    p=ease_out(prog(t,2.0,2.35)); draw(c,L['dua'],ty=40*(1-p),op=V(2.0,2.25))
    sweep(c,sec,prog(t,2.05,2.6),mask=goldm,width=160,strength=1.4,color=(0.35,0.8,1.0))
    for nm,a in (('photo1',2.45),('photo2',2.85)):
        p=prog(t,a,a+0.45); draw(c,L[nm],ty=70*(1-ease_out(p)),sc=0.9+0.1*back_out(p,1.6),op=V(a,a+0.25))
        sweep(c,L[nm]['rect'],prog(t,a+0.4,a+0.95),width=110,strength=0.35)
    for nm,a in (('date1',2.7),('date2',3.1)):
        p=ease_out(prog(t,a,a+0.35)); draw(c,L[nm],tx=-80*(1-p),op=V(a,a+0.25))
    # promo info, slide in from bottom
    for i,(nm,a) in enumerate((('info1',4.0),('info2',4.22),('info3',4.44))):
        p=ease_out(prog(t,a,a+0.35)); draw(c,L[nm],ty=90*(1-p),op=V(a,a+0.25))
    # icon bounce (in-place scale), after boxes settle
    for i,ic in enumerate(icons):
        b=prog(t,4.3+i*0.22,4.75+i*0.22)
        if 0<b<1 and vis>0.99:
            s=1+0.12*math.sin(math.pi*b)
            tmp=dict(rect=ic,img=src[ic[1]:ic[3],ic[0]:ic[2]].copy(),a=np.ones((ic[3]-ic[1],ic[2]-ic[0]),np.float32))
            tmp['a'][:4]=0;tmp['a'][-4:]=0;tmp['a'][:,:4]=0;tmp['a'][:,-4:]=0
            draw(c,tmp,sc=s,ty=-14*math.sin(math.pi*b))
    # red pulses
    if t>4.6: glow(c,R100,m100,0.28*max(0,math.sin(math.pi*((t-4.6)/1.0)))*vis,(0.15,0.15,1.0))
    if t>4.8: glow(c,RDAF,mDAF,0.32*(0.5-0.5*math.cos(2*math.pi*(t-4.8)/1.1))*vis,(0.15,0.15,1.0))
    sweep(c,WEB,prog(t,4.7,5.3),mask=webm,width=60,strength=0.6,color=(0.6,0.85,1.0))
    # ambient
    if 5.2<t<6.6:
        for nm,a in (('photo1',5.3),('photo2',5.9)):
            sweep(c,L[nm]['rect'],prog(t,a,a+0.7),width=110,strength=0.22)
    draw_sparks(c,t)
    # base brightness at loop seam
    b=0.94+0.06*ease_out(prog(t,0,0.4)) if t<0.4 else (1-0.06*end)
    return np.clip(c*b,0,1)

if PREV:
    ts=[float(x) for x in PREV.split(',')]
    ims=[cv2.resize((frame(t)*255).astype(np.uint8),(360,1080)) for t in ts]
    cv2.imwrite(OUT,np.hstack(ims)); sys.exit()
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-preset","slow","-crf","9","-profile:v","high","-level","5.1","-pix_fmt","yuv420p","-movflags","+faststart","-an",OUT],stdin=subprocess.PIPE)
for i in range(N):
    ff.stdin.write((frame(i/FPS)*255+0.5).astype(np.uint8).tobytes())
    if i%30==0: print(i,flush=True)
ff.stdin.close(); ff.wait(); print("done",OUT)
