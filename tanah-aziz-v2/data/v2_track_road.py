# Jejak satah tanah (jalan + padang) untuk syot jalan panjang, sumber 51.6–65.8 s. Rujukan: bingkai sumber 58.5 s.
# KLT bingkai-ke-bingkai pada kawasan tanah (y > ufuk+25), presenter dikecualikan dengan matte; homografi RANSAC dirantai ke rujukan.
import cv2, numpy as np, json
F0,F1,REF=int(51.6*25),int(65.8*25),int(58.5*25); YH=945
cap=cv2.VideoCapture('work/proxy_1080_sdr.mp4'); mat=cv2.VideoCapture('work/matte/m_50.60_65.80.mkv'); MA0=int(round(50.6*25))
fr={}; al={}
cap.set(1,F0); mat.set(1,F0-MA0)
for i in range(F0,F1):
    ok,f=cap.read(); ok2,a=mat.read(); fr[i]=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); al[i]=a[:,:,0]
def mask(i):
    m=np.zeros((1920,1080),np.uint8); m[YH+25:1900]=255
    m[cv2.dilate((al[i]>40).astype(np.uint8),np.ones((41,41),np.uint8))>0]=0; return m
def h_pair(a,b):   # homografi a->b
    p=cv2.goodFeaturesToTrack(fr[a],1500,0.01,9,mask=mask(a))
    q,st,_=cv2.calcOpticalFlowPyrLK(fr[a],fr[b],p,None,winSize=(25,25),maxLevel=3)
    r,st2,_=cv2.calcOpticalFlowPyrLK(fr[b],fr[a],q,None,winSize=(25,25),maxLevel=3)
    ok=(st[:,0]==1)&(st2[:,0]==1)&(np.linalg.norm(r-p,axis=2)[:,0]<0.7)
    H,inl=cv2.findHomography(p[ok],q[ok],cv2.RANSAC,1.5); return H,int(inl.sum())
H={REF:np.eye(3)}; stats={}
for d in (1,-1):
    i=REF
    while F0<=i+d<F1:
        h,n=h_pair(i,i+d); H[i+d]=h@H[i]; stats[i+d]=n; i+=d
# penghalusan hanyut: padankan terus ke rujukan setiap bingkai dengan H anggaran sebagai permulaan
ref_pts=cv2.goodFeaturesToTrack(fr[REF],2000,0.01,9,mask=mask(REF))
out={}
for i in range(F0,F1):
    g=cv2.perspectiveTransform(ref_pts,H[i])
    q,st,_=cv2.calcOpticalFlowPyrLK(fr[REF],fr[i],ref_pts,g.astype(np.float32),winSize=(31,31),maxLevel=2,flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
    m=mask(i); okm=(st[:,0]==1)
    qi=np.round(q[:,0]).astype(int); inside=(qi[:,0]>=0)&(qi[:,0]<1080)&(qi[:,1]>=0)&(qi[:,1]<1920)
    okm&=inside; okm[inside]&=m[qi[inside,1],qi[inside,0]]>0
    Hd,inl=cv2.findHomography(ref_pts[okm],q[okm],cv2.RANSAC,1.5)
    if Hd is not None and inl.sum()>80: H[i]=Hd; stats[i]=int(inl.sum())
    out[i]=H[i].tolist()
json.dump(dict(ref=REF,yh=YH,H=out,inl=stats),open('work/track_road.json','w'))
# jitter: kedudukan titik tanah tetap (600,1300) merentas bingkai, beza kedua
P=np.float32([[[600,1300]],[[300,1500]],[[900,1150]]])
tr=np.array([cv2.perspectiveTransform(P,np.array(out[i]))[:,0] for i in range(F0,F1)])
acc=np.abs(tr[2:]-2*tr[1:-1]+tr[:-2]).max(axis=(1,2))
print('bingkai',len(out),'inlier min',min(stats.values()),'jitter(beza-2) median',round(float(np.median(acc)),2),'p95',round(float(np.percentile(acc,95)),2))
