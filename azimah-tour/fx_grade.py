import json, cv2, numpy as np
_g=json.load(open('grade2.json')); _T=np.array([x['t'] for x in _g])
def _iv(k,t): return float(np.interp(t,_T,[x[k] for x in _g]))
_x=np.arange(256)/255.0
def _tone(v,gam):
    v=np.clip(v,0,1)**(1/gam)
    v=0.5+(v-0.5)*1.06                                   # gentle contrast
    v=np.where(v>0.82,0.82+(v-0.82)*0.80,v)               # soft highlight roll-off (keeps white walls from clipping)
    v=np.where(v<0.04,0.04*np.clip(v/0.04,0,1)**1.15,v)   # clean blacks
    return np.clip(v*255,0,255).astype(np.uint8)
def sky_mask(img):
    b,g,r=[img[...,i].astype(np.int16) for i in range(3)]
    m=((b-r>14)&(b>120)).astype(np.float32)
    m[int(img.shape[0]*0.72):]=0
    return cv2.GaussianBlur(cv2.resize(m,(135,240),interpolation=cv2.INTER_AREA),(0,0),3).__array__().clip(0,1)
def grade(img,t,sky=0.0,warm=0.0):
    gm=_iv('gamma',t); lut=np.stack([_tone(_x*_iv(k,t),gm) for k in ('b','g','r')],1).reshape(256,1,3)
    out=cv2.LUT(img,lut)
    f=out.astype(np.float32); Lm=f@np.array([0.114,0.587,0.299],np.float32)
    sat=np.full(Lm.shape,1.04,np.float32)
    if sky>0:   # graduated sky: a touch deeper and richer, never touching the house
        m=cv2.resize(sky_mask(img),(img.shape[1],img.shape[0]))*sky
        ramp=np.linspace(1,0.4,img.shape[0],dtype=np.float32)[:,None]
        ex=1-0.10*m*ramp; sat=sat+0.14*m
        f*=ex[...,None]; Lm*=ex
    if warm>0:  # interior: pull the yellow cast of warm-LED-lit walls/ceilings toward neutral (bright, yellow pixels only)
        yel=((f[...,2]+f[...,1])*0.5-f[...,0])/np.maximum(Lm,1)
        w=np.clip((Lm-120)/70,0,1)*np.clip((yel-0.05)/0.12,0,1)*warm
        sat=sat*(1-0.42*w)
        f[...,0]+=w*6                                       # a hair of blue back into the highlights
    f=Lm[...,None]+(f-Lm[...,None])*sat[...,None]
    return np.clip(f,0,255).astype(np.uint8)
