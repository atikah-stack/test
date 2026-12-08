# Optical-flow in-between frame (for the porch slow-down below 1.0x).
import cv2, numpy as np
_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def between(a,b,f):
    if f<0.02: return a
    if f>0.98: return b
    S=0.5; ga=cv2.cvtColor(cv2.resize(a,None,fx=S,fy=S),cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(cv2.resize(b,None,fx=S,fy=S),cv2.COLOR_BGR2GRAY)
    fab=cv2.resize(_dis.calc(ga,gb,None),(a.shape[1],a.shape[0]))/S; fba=cv2.resize(_dis.calc(gb,ga,None),(a.shape[1],a.shape[0]))/S
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    wa=cv2.remap(a,X-f*fab[...,0],Y-f*fab[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    wb=cv2.remap(b,X-(1-f)*fba[...,0],Y-(1-f)*fba[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(wa,1-f,wb,f,0)
