import cv2, numpy as np
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))
def remove_cables(img, ymax=950):
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    H,W=gray.shape
    # thick dark structures (roof, trees, walls): first one in each column bounds the sky
    dark=(gray<120).astype(np.uint8)
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(15,15)))
    n,lab,st,_=cv2.connectedComponentsWithStats(dark)
    big=np.zeros_like(dark)
    for i in range(1,n):
        if st[i,4]>1500 and st[i,3]>20: big[lab==i]=1     # buildings / roofs / trees only, not cable bundles
    dark=big
    has=dark.any(0); first=np.where(has,dark.argmax(0),H)
    first=cv2.erode(first.astype(np.float32).reshape(1,-1),np.ones((1,81))).ravel()   # min over ±20 columns
    ylim=np.minimum(first-30,ymax)
    rows=np.arange(H)[:,None]
    region=rows<ylim[None,:]
    # sky (incl. clouds) as one connected area from the top edge; cables bridged by a short vertical closing
    b_,g_,r_=[img[:,:,i].astype(np.int16) for i in range(3)]
    mx=np.maximum(np.maximum(b_,g_),r_); mn=np.minimum(np.minimum(b_,g_),r_)
    skyish=(((b_-r_)>12)&(gray>110))|((gray>175)&((mx-mn)<0.35*np.maximum(mx,1)))
    sk=cv2.morphologyEx(skyish.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(3,15)))
    n0,lab0,st0,_=cv2.connectedComponentsWithStats(sk)
    sky=np.zeros_like(sk)
    for i in range(1,n0):
        if st0[i,1]<=2 and st0[i,4]>30000: sky[lab0==i]=1
    sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(3,15)))
    sky=cv2.erode(sky,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    region&=sky>0
    bh=cv2.morphologyEx(gray,cv2.MORPH_BLACKHAT,K)
    pad=np.pad(gray,((12,12),(0,0)),mode='edge'); up=pad[:-24]; dn=pad[24:]
    up=up.copy(); up[:26]=dn[:26]                      # at the top edge only the sky below can be checked
    cand=(bh>7)&region&(up>135)&(dn>135)
    m=cand.astype(np.uint8)*255
    # keep only long thin structures (cables), drop specks
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8)))
    keep=np.zeros_like(m); short_=[]
    for i in range(1,n):
        x,y,w,h,a=st[i]
        side=(x<=2 or x+w>=W-2)
        if side and w<400 and y>420: continue          # short pieces at the side edges lower down = walls / caps, not cables
        if w>120 or (w>40 and (side or y<=2)): keep[lab==i]=255
        elif w>=18 and w>=2.5*h: short_.append(i)
    near0=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(151,151)))
    for i in short_:                                    # short pieces only when they continue a long cable
        if near0[lab==i].any(): keep[lab==i]=255
    # small compact dark fittings on the cables (clamps/insulators): bright sky all round
    pad2=np.pad(gray,((26,26),(26,26)),mode='edge')
    ring=np.minimum(pad2[:-52,26:-26],pad2[52:,26:-26])
    bl=(img[:,:,0].astype(np.int16)-img[:,:,2].astype(np.int16)); padb=np.pad(bl,((26,26),(0,0)),mode='edge')
    bluering=np.minimum(padb[:-52],padb[52:])>12              # clear blue sky above and below
    spot=((bh>12)&region&(ring>135)&bluering).astype(np.uint8)*255
    n2,lab2,st2,_=cv2.connectedComponentsWithStats(spot)
    near=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(81,81)))   # fittings sit on a cable
    for i in range(1,n2):
        x,y,w,h,a=st2[i]
        if w<90 and h<50 and a>8 and near[lab2==i].any(): keep[lab2==i]=255
    if keep.sum()==0: return img,0
    # hysteresis: grow into weaker line pixels touching the confirmed cables
    weak=((bh>3)&region&(up>125)&(dn>125)).astype(np.uint8)*255
    grown=keep.copy()
    for _ in range(14):
        grown=cv2.bitwise_and(cv2.dilate(grown,np.ones((5,5),np.uint8)),weak)|keep
    keep=cv2.dilate(grown,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    keep|=cv2.dilate(grown,np.ones((9,61),np.uint8))&(region.astype(np.uint8)*255)   # cover cable ends that fade out
    # fill from the surrounding sky (normalised convolution): smooth gradient, no smudges
    m=(keep>0).astype(np.float32)
    ys,xs=np.where(keep>0); y0,y1=max(0,ys.min()-60),min(H,ys.max()+61)
    sub=img[y0:y1].astype(np.float32); mv=1-m[y0:y1]
    num=cv2.GaussianBlur(sub*mv[...,None],(0,0),14); den=cv2.GaussianBlur(mv,(0,0),14)[...,None]
    fill=num/np.maximum(den,1e-3)
    a=cv2.GaussianBlur(m[y0:y1],(0,0),1.5)[...,None]; a=np.clip(a*1.6,0,1)
    out=img.copy(); out[y0:y1]=np.clip(sub*(1-a)+fill*a,0,255).astype(np.uint8)
    return out,int((keep>0).sum())
def debug_mask(img):
    o,_=remove_cables(img); return (np.abs(o.astype(int)-img.astype(int)).sum(2)>6).astype(np.uint8)*255
