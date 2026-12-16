# Fasa 1A langkah 3: bingkai beranotasi (bingkai sebenar) + perbandingan sebelah-menyebelah dengan rujukan.
import cv2, numpy as np, json
from PIL import Image, ImageDraw, ImageFont
P=np.float32(json.load(open('data/pt9324_ref.json'))['bucu_px'])
REF=cv2.imread('assets/src/rujukan-kedudukan-tanah.png')
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
Y=(61,200,255); YR=(255,200,61); CY=(0,230,255)
LM={'L1 Simpang jalan':(322,1162),'L2 Struktur berjaring':(475,1022),'L3 Rumah Lot 13270':(607,990),
    'L4 Rumah Lot 13272':(615,840),'L5 Lot 13273':(420,840),'L6 Jalan sisi':(314,1000),'L7 Jalan utama':(560,1178)}
def grab(fn,i):
    cap=cv2.VideoCapture('assets/src/'+fn); cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); return f
def boundary(img,q,fill=True,label=True):
    h,w=img.shape[:2]; qi=np.round(q*16).astype(np.int32)
    if fill:
        m=img.copy(); cv2.fillPoly(m,[qi],Y,cv2.LINE_AA,shift=4); img[:]=cv2.addWeighted(img,0.80,m,0.20,0)
    g=np.zeros_like(img); cv2.polylines(g,[qi],True,Y,22,cv2.LINE_AA,shift=4); g=cv2.GaussianBlur(g,(0,0),14)
    img[:]=cv2.add(img,(g*0.7).astype(np.uint8))
    cv2.polylines(img,[qi],True,Y,7,cv2.LINE_AA,shift=4)
    return img
def texts(img,items):
    im=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im)
    for t,xy,col,sz,bold in items:
        d.text(xy,t,fill=col,font=ImageFont.truetype(FB if bold else FR,sz),stroke_width=max(2,sz//10),stroke_fill=(0,0,0))
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
def marker(img,p,t,items):
    p=(int(p[0]),int(p[1])); cv2.circle(img,p,12,(0,0,0),6); cv2.circle(img,p,12,(255,230,0),3)
    tx=p[0]+18 if p[0]+18+len(t)*18<1070 else p[0]-18-len(t)*18
    items.append((t,(tx,p[1]-14),(0,230,255),30,True))
def annotate(fn,i,fps,H=None,marks=(),conf='',method='',note=''):
    f=grab(fn,i); h,w=f.shape[:2]; items=[]
    if H is not None:
        q=cv2.perspectiveTransform(P[None],H)[0]; boundary(f,q)
        c=q.mean(0)
        if 0<c[0]<w and 0<c[1]<h: items.append(('PT 9324',(int(c[0])-80,int(c[1])-24),YR,44,True))
        for t,p in LM.items():
            if t.startswith('L2'): continue
            r=cv2.perspectiveTransform(np.float32([[p]]),H)[0,0]
            if 40<r[0]<w-200 and 300<r[1]<h-260: marker(f,r,t,items)
    for t,p in marks: marker(f,p,t,items)
    band=np.zeros((250,w,3),np.uint8); band[:]=(20,20,20); f[:250]=cv2.addWeighted(f[:250],0.25,band,0.75,0)
    fb=np.zeros((h-1700,w,3),np.uint8); f[1700:]=cv2.addWeighted(f[1700:],0.25,fb+20,0.75,0)
    items+= [(fn,(24,20),(255,255,255),23,True),
             (f'Bingkai {i}  |  Masa sumber {i/fps:6.3f} s  |  {fps:g} fps',(24,62),(255,255,255),30,True),
             (f'Keyakinan: {conf}',(24,112),YR,32,True),(method,(24,170),(220,220,220),21,False)]
    for k,line in enumerate(note.split('\n')): items.append((line,(24,1720+k*36),(235,235,235),27,False))
    return texts(f,items)
def refpanel(H=None,size=(1080,1920),crop=(190,430,780,1480)):
    r=REF.copy(); qi=np.round(P*16).astype(np.int32); cv2.polylines(r,[qi],True,Y,4,cv2.LINE_AA,shift=4)
    items=[]
    x0,y0,x1,y1=crop; c=r[y0:y1,x0:x1]; s=size[0]/c.shape[1]; c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    for t,p in LM.items():
        pp=((p[0]-x0)*s,(p[1]-y0)*s)
        pp=(pp[0],pp[1]+130)
        if 0<pp[0]<size[0]-150 and 130<pp[1]<size[1]: cv2.circle(c,(int(pp[0]),int(pp[1])-130),10,(255,230,0),3); items.append((t.split(' ')[0],(int(pp[0])+14,int(pp[1])-12),(0,230,255),30,True))
    out=np.zeros((size[1],size[0],3),np.uint8)+20; ch=min(c.shape[0],size[1]-130); out[130:130+ch]=c[:ch]
    items+=[('RUJUKAN ASAL (utara ke atas)',(24,30),YR,40,True),('rujukan-kedudukan-tanah.png — PT 9324 565 m² / 6,081 KPS',(24,82),(255,255,255),26,False)]
    return texts(out,items)
def warpedref(H,shape):
    w=cv2.warpPerspective(REF,H,(shape[1],shape[0])); qi=np.round(cv2.perspectiveTransform(P[None],H)[0]*16).astype(np.int32)
    cv2.polylines(w,[qi],True,Y,6,cv2.LINE_AA,shift=4)
    return texts(w,[('RUJUKAN diwarp ke perspektif bingkai',(24,30),YR,36,True),('(semakan visual penjajaran jalan/bumbung)',(24,80),(255,255,255),26,False)])
