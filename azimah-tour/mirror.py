# Clean-plate replacement of the mirror interior (bilik air 1) to hide the camera operator's reflection.
import cv2, numpy as np, subprocess, json, sys
TM="zscale=w=1080:h=1920:tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=bgr24"
T0,T1=282.2,289.6
pts=np.loadtxt('../drive/pts.txt'); i0=int(np.argmin(abs(pts-T0))); i1=int(np.argmin(abs(pts-T1)))
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",str(pts[i0]-0.001),"-i","../drive/raw.bin","-frames:v",str(i1-i0+1),"-vf",TM,"-f","rawvideo","-"],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(1920*1080*3)
        if len(b)<1920*1080*3: break
        yield np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
if __name__=="__main__":
    it=frames(); ref=next(it)
    hsv=cv2.cvtColor(ref,cv2.COLOR_BGR2HSV)
    ring=((hsv[:,:,2]>215)&(hsv[:,:,1]>60)&(hsv[:,:,1]<200)&(hsv[:,:,0]<30)).astype(np.uint8)
    ring[:500]=0; ring[1400:]=0; ring[:,700:]=0
    ring=cv2.morphologyEx(ring,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    n,lab,st,_=cv2.connectedComponentsWithStats(ring); k=1+np.argmax(st[1:,2]*st[1:,3]); ring=(lab==k).astype(np.uint8)
    cnts,_=cv2.findContours(ring,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    filled=np.zeros_like(ring); cv2.drawContours(filled,cnts,-1,1,-1)
    inner=cv2.erode(filled,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))   # inside the LED ring
    cv2.imwrite('mirror_ref.png',ref); cv2.imwrite('mirror_mask.png',inner*255)
    # track the wall around the mirror (planar) and chain homographies
    wall=cv2.dilate(filled,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(301,301)))-cv2.dilate(filled,np.ones((15,15),np.uint8))
    S=0.5; prev=cv2.cvtColor(cv2.resize(ref,None,fx=S,fy=S),cv2.COLOR_BGR2GRAY); Hc=np.eye(3); Hs=[np.eye(3).tolist()]
    pmask=cv2.resize(wall,None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST)
    for f in it:
        g=cv2.cvtColor(cv2.resize(f,None,fx=S,fy=S),cv2.COLOR_BGR2GRAY)
        p0=cv2.goodFeaturesToTrack(prev,400,0.01,6,mask=pmask)
        H=None
        if p0 is not None and len(p0)>=12:
            p1,stt,_=cv2.calcOpticalFlowPyrLK(prev,g,p0,None,winSize=(21,21),maxLevel=3)
            a,b=p0[stt==1],p1[stt==1]
            if len(a)>=10: H,_=cv2.findHomography(a,b,cv2.RANSAC,2.0)
        if H is None: H=np.eye(3)
        Hc=H@Hc; Hs.append(Hc.tolist())
        # move the wall mask with the motion for the next frame
        Sm=np.diag([S,S,1]); Hfull=Sm@Hc@np.linalg.inv(Sm)
        pmask=cv2.warpPerspective(cv2.resize(wall,None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST),Hc,(g.shape[1],g.shape[0]),flags=cv2.INTER_NEAREST)
        prev=g
    Sm=np.diag([1/S,1/S,1]); full=[(Sm@np.array(h)@np.linalg.inv(Sm)).tolist() for h in Hs]
    json.dump(dict(i0=i0,i1=i1,H=full),open('mirror_track.json','w')); print('frames',len(full))
