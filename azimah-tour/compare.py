import cv2, numpy as np, subprocess, os
from procframe import frame_at
os.makedirs('sb2',exist_ok=True)
def lab(im,txt):
    im=im.copy(); cv2.rectangle(im,(0,0),(im.shape[1],34),(0,0,0),-1); cv2.putText(im,txt,(10,24),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2,cv2.LINE_AA); return im
S=(405,720)
# cable removal: before (raw tone-mapped) | after (final pipeline, no graphics)
for k,t in enumerate([1.0,4.6,7.2]):
    a,_=frame_at(t,fx=False); b,_=frame_at(t,gfx=False)
    cv2.imwrite(f'sb2/cab_{k}.jpg',np.hstack([lab(cv2.resize(a,S),'SEBELUM'),lab(cv2.resize(b,S),'SELEPAS')]),[cv2.IMWRITE_JPEG_QUALITY,84])
# grade before/after (+ stabilised crop)
for k,t in enumerate([20.0,38.5,51.5,92.0,118.0,156.0]):
    a,_=frame_at(t,fx=False); b,_=frame_at(t,gfx=False)
    cv2.imwrite(f'sb2/grd_{k}.jpg',np.hstack([lab(cv2.resize(a,S),'SEBELUM'),lab(cv2.resize(b,S),'SELEPAS')]),[cv2.IMWRITE_JPEG_QUALITY,84])
# mirror: from the side-by-side test clip (original | clean plate)
for k,t in enumerate([1.2,3.0,4.8,6.6]):
    b=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i","../t2/mir/mirror_test.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    f=np.frombuffer(b,np.uint8).reshape(960,1080,3)
    cv2.imwrite(f'sb2/mir_{k}.jpg',np.hstack([lab(cv2.resize(f[:,:540],S),'SEBELUM'),lab(cv2.resize(f[:,540:],S),'SELEPAS')]),[cv2.IMWRITE_JPEG_QUALITY,84])
# ending: last frames
for k,t in enumerate([163.5,167.0,168.5]):
    a,_=frame_at(t); cv2.imwrite(f'sb2/end_{k}.jpg',cv2.resize(a,(432,768)),[cv2.IMWRITE_JPEG_QUALITY,84])
print('ok')
