# Cable removal tuned for the client's master grade: detect on a brightened copy (matches the detector's tuning), fill the original.
import cv2, numpy as np
from fx_cable import remove_cables
def remove_cables_m(img,ymax=1150,gain=1.22):
    det=np.clip(255*((img.astype(np.float32)/255*gain).clip(0,1)**0.88),0,255).astype(np.uint8)
    o,_=remove_cables(det,ymax=ymax)
    m=(np.abs(o.astype(np.int16)-det).sum(2)>6).astype(np.uint8)
    if m.sum()==0: return img,0
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))).astype(np.float32)
    ys=np.where(m.any(1))[0]; y0,y1=max(0,ys.min()-60),min(img.shape[0],ys.max()+61)
    sub=img[y0:y1].astype(np.float32); mv=1-m[y0:y1]
    fill=cv2.GaussianBlur(sub*mv[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(mv,(0,0),14)[...,None],1e-3)
    a=np.clip(cv2.GaussianBlur(m[y0:y1],(0,0),1.5)*1.6,0,1)[...,None]
    out=img.copy(); out[y0:y1]=np.clip(sub*(1-a)+fill*a,0,255).astype(np.uint8); return out,int(m.sum())
