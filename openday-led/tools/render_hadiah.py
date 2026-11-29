# Open Day LED stand motion graphic: 1080x3240, 30fps, 7s seamless loop, built from poster layers.
import cv2, numpy as np, subprocess, math, sys
W,H,FPS,DUR=1080,3240,30,7.0
N=int(DUR*FPS)
P='/home/user/test/openday-led/'
src=cv2.imread(P+'assets/img/poster2-1080.png').astype(np.float32)/255
OUT=sys.argv[1] if len(sys.argv)>1 else P+'renders/openday-led-hadiah-1080x3240.mp4'
PREV=sys.argv[2] if len(sys.argv)>2 else None

def ring_color(x0,y0,x1,y1,r=6):
    X0,Y0,X1,Y1=max(0,x0-r),max(0,y0-r),min(W,x1+r),min(H,y1+r)
    reg=src[Y0:Y1,X0:X1]; m=np.ones(reg.shape[:2],bool); m[(y0-Y0)+2:(y1-Y0)-2,(x0-X0)+2:(x1-X0)-2]=False
    return np.median(reg[m],axis=0)
def fg_mask(x0,y0,x1,y1,th=0.13,k=45):
    r=(src[y0:y1,x0:x1]*255).astype(np.uint8)
    bg=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    d=(bg.astype(np.float32)-r.astype(np.float32)).max(2)/255
    m=(d>th).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    return cv2.dilate(m,np.ones((9,9),np.uint8))
def obj_mask(x0,y0,x1,y1,th=0.10):
    r=src[y0:y1,x0:x1]; bg=ring_color(x0,y0,x1,y1)
    m=(np.abs(r-bg[None,None,:]).max(2)>th).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    out=np.zeros_like(m)
    for c in cs:
        if cv2.contourArea(c)>400: cv2.drawContours(out,[c],-1,255,-1)
    return cv2.dilate(out,np.ones((7,7),np.uint8))
def rect_mask(x0,y0,x1,y1,f=8):
    m=np.zeros((y1-y0,x1-x0),np.uint8); m[f:-f,f:-f]=255
    return m

# ---- layers ----
L={}
def add(name,rect,kind,k=45):
    x0,y0,x1,y1=rect
    m=fg_mask(*rect,k=k) if kind=='text' else (obj_mask(*rect) if kind=='obj' else np.full((y1-y0,x1-x0),255,np.uint8))
    L[name]=dict(rect=rect,kind=kind,mask=m)
add('logo',(392,70,702,274),'text',k=101)
add('house',(0,488,352,814),'rect')
add('bldg',(838,478,1080,846),'rect')
add('open',(148,298,578,474),'text',k=101)
add('day',(578,298,938,474),'text',k=101)
add('mi',(228,476,882,548),'text')
add('y2026',(318,548,878,636),'text',k=101)
add('tag',(382,638,816,730),'text')
add('gifticon',(138,858,280,1006),'obj')
add('hadiah',(290,866,978,1058),'text')
PROD={'book':((92,1072,472,1400),(68,1388,446,1552)),
      'interior':((522,1098,1012,1400),(518,1392,1010,1554)),
      'sofa':((48,1638,438,1842),(48,1840,428,1998)),
      'fridge':((468,1572,668,1856),(438,1852,702,1988)),
      'moto':((702,1572,1002,1862),(708,1858,1014,1990))}
def grow(r,d=14): return (max(0,r[0]-d),max(0,r[1]-d),min(W,r[2]+d),min(H,r[3]+d))
PROD={k:(grow(pr,8),grow(pl,16)) for k,(pr,pl) in PROD.items()}
bp=PROD['book'][1]; PROD['book']=(PROD['book'][0],(bp[0],bp[1],510,bp[3]))
for k,(pr,pl) in PROD.items(): add(k,pr,'obj'); add(k+'_pl',pl,'obj')
add('terms',(200,2018,880,2108),'text')
add('info1',(40,2170,1040,2314),'rect')
add('info2',(40,2334,1040,2472),'rect')
add('info3',(40,2492,1040,2638),'rect')
leaves=[(304,24,378,64),(86,270,148,312),(804,648,844,682),(956,798,1012,836),(956,2612,1054,2696),(92,2770,172,2840)]
for i,r in enumerate(leaves): add(f'leaf{i}',r,'text')

for rl in ('house','bldg'):
    R=L[rl]; rx0,ry0,rx1,ry1=R['rect']
    for tl_ in ('mi','y2026','tag','open','day'):
        T=L[tl_]; tx0,ty0,tx1,ty1=T['rect']
        ix0,iy0,ix1,iy1=max(rx0,tx0),max(ry0,ty0),min(rx1,tx1),min(ry1,ty1)
        if ix0<ix1 and iy0<iy1:
            R['mask'][iy0-ry0:iy1-ry0,ix0-rx0:ix1-rx0]&=cv2.bitwise_not(T['mask'][iy0-ty0:iy1-ty0,ix0-tx0:ix1-tx0])
# ---- background plate: inpaint every layer area ----
CREAM=np.median(src[1560:1600,440:520].reshape(-1,3),axis=0)
plate=src.copy()
for k,l in L.items():
    x0,y0,x1,y1=l['rect']
    if l['kind']=='text':
        reg=(src[y0:y1,x0:x1]*255).astype(np.uint8)
        fine=cv2.inpaint(reg,l['mask'],9,cv2.INPAINT_TELEA).astype(np.float32)/255
        a=cv2.GaussianBlur(l['mask'].astype(np.float32)/255,(0,0),2)[...,None]
        plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+cv2.GaussianBlur(fine,(0,0),1.5)*a
    elif l['kind']=='obj':
        c=CREAM
        a=np.zeros((y1-y0,x1-x0),np.float32); f=4; a[f:-f,f:-f]=1; a=cv2.GaussianBlur(a,(0,0),4)[...,None]
        plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+c[None,None,:]*a
    else:
        c=ring_color(x0,y0,x1,y1,10)
        a=np.zeros((y1-y0,x1-x0),np.float32); f=6; a[f:-f,f:-f]=1; a=cv2.GaussianBlur(a,(0,0),6)[...,None]
        plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+c[None,None,:]*a
for k,l in L.items():
    x0,y0,x1,y1=l['rect']
    a=l['mask'].astype(np.float32)/255
    if l['kind'] in ('text','obj'): a=cv2.GaussianBlur(a,(0,0),1.2)
    else:
        a2=np.zeros_like(a); f=10; a2[f:-f,f:-f]=1; a=cv2.GaussianBlur(a2,(0,0),5)*cv2.GaussianBlur(a,(0,0),1.0)
    l['img']=src[y0:y1,x0:x1].copy(); l['a']=a

# ---- helpers ----
def clamp(x): return max(0.0,min(1.0,x))
def ease_out(x): x=clamp(x); return 1-(1-x)**3
def ease_inout(x): x=clamp(x); return x*x*(3-2*x)
def back_out(x,s=1.8):
    x=clamp(x); x-=1; return x*x*((s+1)*x+s)+1
def prog(t,a,b): return clamp((t-a)/(b-a))

def draw(canvas,l,tx=0,ty=0,sc=1.0,op=1.0,wipe=None,rot=0.0,clipy=None):
    if op<=0.001: return
    x0,y0,x1,y1=l['rect']; w,h=x1-x0,y1-y0
    img,a=l['img'],l['a']
    if wipe is not None:
        a=a.copy(); cut=int(w*wipe); feather=40
        ramp=np.clip((cut-np.arange(w))/feather+1,0,1); a=a*ramp[None,:]
    mg=int(max(abs(tx),abs(ty))+max(w,h)*abs(sc-1)+20)
    X0,Y0=max(0,x0-mg),max(0,y0-mg); X1,Y1=min(W,x1+mg),min(H,y1+mg)
    cx,cy=w/2,h/2
    M=cv2.getRotationMatrix2D((cx,cy),rot,sc).astype(np.float32); M[0,2]+=(x0-X0)+tx; M[1,2]+=(y0-Y0)+ty
    wi=cv2.warpAffine(img,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    wa=cv2.warpAffine(a,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,None]*op
    if clipy is not None:
        cy0=clipy-Y0
        if cy0<wa.shape[0]: wa[max(0,cy0):]=0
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


def mask_hsv(rect,fn):
    x0,y0,x1,y1=rect; h=cv2.cvtColor((src[y0:y1,x0:x1]*255).astype(np.uint8),cv2.COLOR_BGR2HSV)
    return cv2.GaussianBlur(fn(h).astype(np.float32),(0,0),1.2)
SEC=(24,884,1058,2140)
goldm=mask_hsv(SEC,lambda h:(h[...,0]>8)&(h[...,0]<32)&(h[...,1]>70)&(h[...,2]>140))
PLAT=(40,1380,1020,2000)
platm=mask_hsv(PLAT,lambda h:(h[...,0]>8)&(h[...,0]<32)&(h[...,1]>60)&(h[...,2]>120))
red=lambda h:((h[...,0]<10)|(h[...,0]>168))&(h[...,1]>120)&(h[...,2]>110)
PUL=[(588,2238,1010,2282),(598,2356,988,2412),(606,2506,908,2558)]
pulm=[mask_hsv(r,red) for r in PUL]
TOPB=(640,0,1080,340); BOTB=(0,2780,1080,3240)
topbm=mask_hsv(TOPB,lambda h:red(h)|(h[...,2]<60))
botbm=mask_hsv(BOTB,lambda h:red(h)|(h[...,2]<60))
WEB=(214,3106,866,3174)
webm=mask_hsv(WEB,lambda h:(h[...,2]>200)&(h[...,1]<60))
HOUSE=(340,2670,1060,3110)
icons=[(50,2180,202,2308),(50,2343,202,2470),(50,2500,202,2630)]
rng=np.random.default_rng(11)
spark=[]
for i in range(60):
    if i<40: x,y,t0=rng.uniform(70,1010),rng.uniform(1380,1990),rng.uniform(2.5,6.3)
    else: x,y,t0=rng.uniform(60,1020),rng.uniform(890,2130),rng.uniform(2.1,6.3)
    spark.append((x,y,t0,rng.uniform(0.5,0.9),rng.uniform(5,10)))
def draw_sparks(canvas,t):
    for (x,y,t0,d,s) in spark:
        p=(t-t0)/d
        if p<0 or p>1: continue
        a=math.sin(math.pi*p)*0.8; sz=s*(0.6+0.4*math.sin(math.pi*p))
        xi,yi=int(x),int(y); R=int(sz*3)+2
        X0,Y0,X1,Y1=max(0,xi-R),max(0,yi-R),min(W,xi+R),min(H,yi+R)
        X,Y=np.meshgrid(np.arange(X0,X1)-x,np.arange(Y0,Y1)-y)
        st=np.exp(-(np.abs(X)*np.abs(Y))/(sz*0.5))*np.exp(-(X**2+Y**2)/(2*(sz*1.6)**2))
        core=np.exp(-(X**2+Y**2)/(2*(sz*0.35)**2))
        v=np.clip(st+core,0,1)*a
        canvas[Y0:Y1,X0:X1]=np.clip(canvas[Y0:Y1,X0:X1]+v[...,None]*np.array([0.45,0.85,1.0],np.float32),0,1)
def shadow(canvas,rect,amt):
    if amt<=0.01: return
    x0,y0,x1,y1=rect; cx=(x0+x1)/2; w=(x1-x0)*0.42; yb=y0+18
    X0,X1=int(cx-w-20),int(cx+w+20); Y0,Y1=yb-22,yb+22
    X,Y=np.meshgrid(np.arange(X0,X1)-cx,np.arange(Y0,Y1)-yb)
    s=np.exp(-(X/w)**2*2-(Y/12)**2)*0.28*amt
    canvas[Y0:Y1,X0:X1]*=(1-s[...,None])
KFLAG=(34,70,322,260); TFLAG=(798,86,1054,298)
def frame(t):
    c=plate.copy()
    flag_warp(c,KFLAG,t,amp=5,lam=170,phase=0); flag_warp(c,TFLAG,t,amp=5,lam=150,phase=1.3)
    for i in range(len(leaves)):
        l=L[f'leaf{i}']; ph=2*math.pi*(t/DUR)+i*1.1
        draw(c,l,tx=8*math.sin(ph),ty=10*math.sin(ph+0.7)-4,rot=6*math.sin(ph+0.3))
    end=ease_inout(prog(t,6.65,7.0)); vis=1-end
    def V(a,b): return ease_out(prog(t,a,b))*vis
    # header
    p=prog(t,0.05,0.55); draw(c,L['logo'],sc=0.82+0.18*back_out(p,1.4),op=V(0.05,0.4))
    p=ease_out(prog(t,0.15,0.9)); draw(c,L['house'],tx=-45*(1-p),sc=1.06-0.06*p,op=V(0.15,0.6))
    p=ease_out(prog(t,0.2,0.95)); draw(c,L['bldg'],tx=45*(1-p),sc=1.06-0.06*p,op=V(0.2,0.65))
    sweep(c,TOPB,prog(t,0.2,0.95),mask=topbm,width=90,strength=0.5)
    sweep(c,BOTB,prog(t,0.35,1.1),mask=botbm,width=120,strength=0.45)
    # headline
    p=ease_out(prog(t,1.0,1.35)); draw(c,L['open'],tx=-420*(1-p),op=V(1.0,1.25))
    p=ease_out(prog(t,1.1,1.45)); draw(c,L['day'],tx=420*(1-p),op=V(1.1,1.35))
    p=ease_out(prog(t,1.28,1.6)); draw(c,L['mi'],ty=46*(1-p),op=V(1.28,1.55))
    p=prog(t,1.42,1.82); draw(c,L['y2026'],sc=0.55+0.45*back_out(p,2.3),op=V(1.42,1.6))
    draw(c,L['tag'],ty=10*(1-ease_out(prog(t,1.65,2.0))),op=V(1.65,2.0))
    # gift section
    p=prog(t,2.0,2.45); draw(c,L['gifticon'],sc=0.6+0.4*back_out(p,2.6),ty=-22*math.sin(math.pi*prog(t,2.35,2.7)),op=V(2.0,2.15))
    p=ease_out(prog(t,2.08,2.45)); draw(c,L['hadiah'],tx=60*(1-p),op=V(2.08,2.35))
    sweep(c,SEC,prog(t,2.15,2.85),mask=goldm,width=180,strength=1.5,color=(0.35,0.8,1.0))
    order=[('book',2.35),('interior',2.5),('sofa',2.65),('fridge',2.8),('moto',2.95)]
    for k,a in order:
        pr,pl=PROD[k]
        p=prog(t,a,a+0.4); draw(c,L[k+'_pl'],sc=0.82+0.18*back_out(p,1.6),op=V(a,a+0.2))
        b=prog(t,a+0.18,a+0.68); e=back_out(b,1.5)
        shadow(c,pl,ease_out(b)*vis*(1-ease_out(prog(t,a+0.7,a+1.2))))
        clip=pl[1]+30 if b<1 else None
        if k=='book':
            draw(c,L[k],ty=120*(1-e),rot=-7*(1-ease_out(b))+1.2*math.sin(math.pi*prog(t,a+0.7,a+1.5)),sc=0.9+0.1*e,op=V(a+0.18,a+0.35),clipy=clip)
        elif k=='interior':
            draw(c,L[k],ty=90*(1-e),sc=0.78+0.22*e,op=V(a+0.18,a+0.35),clipy=clip)
            if b>0: glow(c,pr,L[k]['a'],0.22*math.sin(math.pi*prog(t,a+0.45,a+1.4))*vis,(0.35,0.7,1.0))
        elif k=='moto':
            fw=math.sin(math.pi*prog(t,a+0.7,a+1.4))
            draw(c,L[k],ty=110*(1-e),tx=22*fw,op=V(a+0.18,a+0.35),clipy=clip)
        else:
            draw(c,L[k],ty=120*(1-e),op=V(a+0.18,a+0.35),clipy=clip)
            if k=='fridge': sweep(c,pr,prog(t,a+0.65,a+1.3),mask=L[k]['a'],width=50,strength=0.6)
    draw(c,L['terms'],op=V(3.45,3.8))
    sweep(c,PLAT,prog(t,3.4,4.0),mask=platm,width=140,strength=0.55,color=(0.6,0.9,1.0))
    # info
    for i,(nm,a) in enumerate((('info1',4.0),('info2',4.2),('info3',4.4))):
        p=ease_out(prog(t,a,a+0.35)); draw(c,L[nm],tx=-140*(1-p),op=V(a,a+0.25))
    for i,ic in enumerate(icons):
        b=prog(t,4.3+i*0.2,4.75+i*0.2)
        if 0<b<1 and vis>0.99:
            tmp=dict(rect=ic,img=src[ic[1]:ic[3],ic[0]:ic[2]].copy(),a=np.ones((ic[3]-ic[1],ic[2]-ic[0]),np.float32))
            tmp['a'][:4]=0;tmp['a'][-4:]=0;tmp['a'][:,:4]=0;tmp['a'][:,-4:]=0
            draw(c,tmp,sc=1+0.12*math.sin(math.pi*b),ty=-14*math.sin(math.pi*b))
    for i,(r,m) in enumerate(zip(PUL,pulm)):
        st=4.6+i*0.2
        if t>st: glow(c,r,m,0.3*(0.5-0.5*math.cos(2*math.pi*(t-st)/1.1))*vis,(0.15,0.15,1.0))
    # hero
    sweep(c,HOUSE,prog(t,5.0,6.3),width=220,strength=0.18,color=(0.55,0.8,1.0))
    if t>5.0:
        lift=0.06*math.sin(math.pi*prog(t,5.0,6.6))*vis
        x0,y0,x1,y1=HOUSE; c[y0:y1,x0:x1]=np.clip(c[y0:y1,x0:x1]*(1+lift)+np.array([0,0.01,0.025],np.float32)*lift*8,0,1)
    sweep(c,WEB,prog(t,5.2,5.85),mask=webm,width=70,strength=0.7,color=(0.6,0.85,1.0))
    draw_sparks(c,t)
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
