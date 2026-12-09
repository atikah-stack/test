import cv2, numpy as np, subprocess, sys
sys.path.insert(0,'/tmp/claude-0/s/406360602281/scratchpad')
from fp_rooms import ROOMS,K
from PIL import Image, ImageDraw, ImageFont
S='/tmp/claude-0/s/406360602281/scratchpad/fp/work/'
MF='/tmp/claude-0/s/406360602281/scratchpad/fonts/package/files/montserrat-latin-%d-normal.woff2'
W,H,FPS=1080,1920,30
ROOMS['living']=("RUANG TAMU",[(1070,650),(1255,650),(1255,858),(1070,858)])
# ---- schedule (seconds, room key or None, label)
SCHED=[(0,None,"LAMAN DEPAN"),(12,'porch',None),(22,'terr',None),(34,'living',None),(47,'dining',None),(57.5,'dry',None),(61,'wet',None),
 (70,'wash',None),(75,'bathA',None),(79.5,'dry',None),(81.5,'dining',None),(85,'living',None),(89,'family',None),(94,'master',None),
 (104,'colset',None),(113,'bath1',None),(119.5,'master',None),(122.5,'family',None),(128.5,'bed3',None),(138.5,'bathB',None),
 (145.5,'bed3',None),(148,'family',None),(150,'bed4',None),(159,'bathB',None),(167,'bed4',None),(178,'family',None),(185.5,'bed5',None),
 (196,'bathA',None),(203,'bed5',None),(206,'living',None)]
WP=[(0,960,1125),(10,965,1060),(14,975,985),(19,1060,960),(22,1165,1000),(26,1165,945),(30,1150,895),(34,1150,850),(40,1160,750),(46,1150,700),
 (50,975,735),(56,905,730),(59,940,600),(62,930,492),(67,925,435),(71,1035,545),(76,1035,440),(79,1035,545),(81,950,600),(84,960,735),
 (87,1150,735),(91,1360,720),(94,1465,812),(99,1515,930),(104,1600,880),(108,1650,870),(112,1600,935),(116,1645,1005),(119,1520,950),(122,1465,812),
 (126,1420,690),(129,1462,580),(133,1550,480),(140,1445,435),(144,1445,435),(146,1550,480),(148,1462,580),(149.5,1435,620),(151,1418,580),
 (155,1330,480),(160,1430,435),(166,1430,435),(170,1330,480),(176,1330,520),(178,1418,580),(181,1360,690),(184,1260,640),(186,1232,580),
 (191,1160,480),(196,1085,470),(198,1040,440),(202,1040,440),(204,1160,480),(206,1232,580),(209,1240,700),(213.3,1165,760)]
# ---- plan crop & placement (see-through overlay on top)
plan=cv2.imread(S+'plan-1.png'); X0,Y0,X1,Y1=745,315,1775,1160
crop=cv2.erode(plan[Y0:Y1,X0:X1],np.ones((2,2),np.uint8))
PW=820; sc=PW/(X1-X0); PHh=round((Y1-Y0)*sc); PX,PY=(W-PW)//2,190
g=cv2.cvtColor(cv2.resize(crop,(PW,PHh),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
LA=np.zeros((H,W),np.float32); LA[PY:PY+PHh,PX:PX+PW]=np.clip((235-g)/150,0,1)
PM=np.zeros((H,W),np.float32); pad=22
cv2.rectangle(PM,(PX-pad+30,PY-pad),(PX+PW+pad-30,PY+PHh+pad),1,-1); cv2.rectangle(PM,(PX-pad,PY-pad+30),(PX+PW+pad,PY+PHh+pad-30),1,-1)
for cx,cy in [(PX-pad+30,PY-pad+30),(PX+PW+pad-30,PY-pad+30),(PX-pad+30,PY+PHh+pad-30),(PX+PW+pad-30,PY+PHh+pad-30)]: cv2.circle(PM,(cx,cy),30,1,-1,cv2.LINE_AA)
PM=cv2.GaussianBlur(PM,(5,5),1.5)
def tp(x,y): return ((x*K-X0)*sc+PX,(y*K-Y0)*sc+PY)
POLY={k:np.array([tp(*p) for p in v[1]],np.float32) for k,v in ROOMS.items()}
GOLD=(40,170,245)  # BGR amber
def poly_layer(k):
    fill=np.zeros((H,W),np.float32); edge=np.zeros((H,W),np.float32)
    pts=(POLY[k]*4).astype(np.int32)
    cv2.fillPoly(fill,[pts],1.0,lineType=cv2.LINE_AA,shift=2); cv2.polylines(edge,[pts],True,1.0,4,cv2.LINE_AA,shift=2)
    return fill,edge
LAY={k:poly_layer(k) for k in POLY}
# ---- video band
VB0,VB1=0,860; SRC_Y=520
fade=np.ones((VB1,1,1),np.float32); f0,f1=590,860
t=np.clip((np.arange(VB1)-f0)/(f1-f0),0,1); fade[:,0,0]=1-(t*t*(3-2*t))
# ---- labels
LF=ImageFont.truetype(MF%700,34); SF=ImageFont.truetype(MF%600,28)
def pill(txt):
    tw=LF.getlength(txt); w=int(tw+84); h=62
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1),radius=31,fill=(20,24,30,200))
    d.ellipse((22,20,42,40),fill=(245,170,40,255)); d.text((56,12),txt,font=LF,fill=(255,255,255))
    return np.array(im)
labels={}
def lab(txt):
    if txt not in labels: labels[txt]=pill(txt)
    return labels[txt]
def legend():
    im=Image.new('RGBA',(600,50),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse((6,13,30,37),fill=(245,170,40,255)); d.text((44,8),"Kedudukan kamera dalam rumah",font=SF,fill=(70,70,70))
    return np.array(im)
LEG=legend()
def paste(fr,rgba,x0,y0,alpha=1.0):
    x0,y0=int(round(x0)),int(round(y0)); h,w=rgba.shape[:2]
    s=rgba[...,:3][...,::-1].astype(np.float32); a=rgba[...,3:4].astype(np.float32)/255*alpha
    r=fr[y0:y0+h,x0:x0+w].astype(np.float32); fr[y0:y0+h,x0:x0+w]=(r*(1-a)+s*a).astype(np.uint8)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def state(t):
    i=max(j for j,s in enumerate(SCHED) if s[0]<=t); return i
def pos(t):
    for a,b in zip(WP,WP[1:]):
        if a[0]<=t<=b[0]:
            u=ease((t-a[0])/(b[0]-a[0])) if b[0]>a[0] else 0
            return tp(a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u)
    return tp(*WP[-1][1:])
# ---- render
cap=cv2.VideoCapture(S+'sdr.mp4'); NF=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
TEST=[int(float(a)*FPS) for a in sys.argv[1:]]
if TEST: NF=max(TEST)+1
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','10','-pix_fmt','yuv420p',S+'fp_video2.mp4'],stdin=subprocess.PIPE)
XF=0.45; trail=[]
for n in range(NF):
    ok,img=cap.read()
    if not ok: break
    t=n/FPS; fr=img.astype(np.float32)*(1-0.42*PM[...,None])
    fr=fr*(1-0.92*LA[...,None])+255*0.92*LA[...,None]
    # highlights: current + fading previous
    i=state(t); ts=SCHED[i][0]
    hl=[]
    a_in=ease((t-ts)/XF)
    if SCHED[i][1]: hl.append((SCHED[i][1],a_in))
    if i>0 and SCHED[i-1][1] and SCHED[i-1][1]!=SCHED[i][1] and t-ts<XF: hl.append((SCHED[i-1][1],1-a_in))
    if i>0 and SCHED[i-1][1]==SCHED[i][1]: hl=[(SCHED[i][1],1.0)]
    for k,a in hl:
        f,e=LAY[k]; fr=fr*(1-0.32*a*f[...,None])+np.array(GOLD,np.float32)*0.32*a*f[...,None]
        fr=fr*(1-0.95*a*e[...,None])+np.array((20,130,230),np.float32)*0.95*a*e[...,None]
    fr=fr.astype(np.uint8)
    # trail (last 6s) + dot
    x,y=pos(t); trail.append((t,x,y)); trail=[p for p in trail if t-p[0]<6]
    ov=fr.copy()
    for (t0,x0,y0),(t1,x1,y1) in zip(trail,trail[1:]):
        if int(t1*3)%2==0: cv2.line(ov,(int(x0*4),int(y0*4)),(int(x1*4),int(y1*4)),(30,140,235),5,cv2.LINE_AA,shift=2)
    fr=cv2.addWeighted(ov,0.75,fr,0.25,0)
    pr=(t*1.2)%1.0; glow=fr.copy(); cv2.circle(glow,(int(x*4),int(y*4)),int((12+26*pr)*4),(40,160,245),-1,cv2.LINE_AA,shift=2)
    fr=cv2.addWeighted(glow,0.35*(1-pr),fr,1-0.35*(1-pr),0)
    cv2.circle(fr,(int(x*4),int(y*4)),15*4,(255,255,255),-1,cv2.LINE_AA,shift=2); cv2.circle(fr,(int(x*4),int(y*4)),11*4,(30,140,240),-1,cv2.LINE_AA,shift=2)
    # label
    key=SCHED[i][1]; txt=ROOMS[key][0] if key else SCHED[i][2]
    al=ease((t-ts)/0.35); paste(fr,lab(txt),(W-lab(txt).shape[1])/2,PY+PHh+42,al)
    if i>0:
        pk=SCHED[i-1][1]; ptxt=ROOMS[pk][0] if pk else SCHED[i-1][2]
        if ptxt!=txt and al<1: paste(fr,lab(ptxt),(W-lab(ptxt).shape[1])/2,PY+PHh+42,1-al)
    # global fade in/out
    if t<0.6: fr=(fr*ease(t/0.6)).astype(np.uint8)
    if TEST:
        if n in TEST: cv2.imwrite(S+f'test2_{n}.png',fr)
    else: enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print('frames',n)
