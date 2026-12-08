import cv2, numpy as np, json
_d=json.load(open('mirror_track.json')); I0,I1=_d['i0'],_d['i1']; HS=[np.array(h) for h in _d['H']]
REF=cv2.imread('mirror_ref.png'); MASK=cv2.imread('mirror_mask.png',0)
SOFT=cv2.GaussianBlur((MASK>0).astype(np.float32),(0,0),6)
def apply_mirror(idx,img):
    """idx = source frame index. Replaces the mirror interior with the tracked clean plate."""
    if not (I0<idx<=I1): return img
    H=HS[idx-I0]; h,w=img.shape[:2]
    a=cv2.warpPerspective(SOFT,H,(w,h))
    if a.max()<0.05: return img
    plate=cv2.warpPerspective(REF,H,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    # match exposure/colour with a band just outside the mirror (the LED ring + tiles)
    band=(cv2.warpPerspective(cv2.dilate(MASK,np.ones((61,61),np.uint8))-cv2.dilate(MASK,np.ones((31,31),np.uint8)),H,(w,h))>0)
    band&=(a<0.01)
    if band.sum()>500:
        g=(img[band].astype(np.float32).mean(0)+1)/(cv2.warpPerspective(REF,H,(w,h))[band].astype(np.float32).mean(0)+1)
        plate*=np.clip(g,0.8,1.25)
    a=a[...,None]
    return np.clip(img*(1-a)+plate*a,0,255).astype(np.uint8)
