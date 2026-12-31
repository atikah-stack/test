"""V2.4: ganti hook sahaja (bingkai 0–119) dengan MI_HT_HOOK_V2_4.png; baki video + audio disalin terus daripada V2."""
import sys, subprocess, cv2, json, numpy as np; sys.path.insert(0,'data'); import render_v2 as X, render as R
p=cv2.imread(sys.argv[1],-1)  # lampiran PNG daripada PDF
p=p; print('PNG',p.shape); assert p.shape==(1920,1080,4)
al=p[...,3:].astype(np.float32)/255; rgb=p[...,:3].astype(np.float32)
m=(p[...,3]>200)&(p[...,:3].max(2)>170); y,x=m.nonzero(); print('huruf x',x.min(),x.max(),'y',y.min(),y.max())
sh=lambda s:subprocess.run(s,shell=True,check=True)
e=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -x264-params keyint=60:min-keyint=30:open-gop=0 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv work/h22.mp4'.split(),stdin=subprocess.PIPE)
c=cv2.VideoCapture(R.MAIN); ci=-1
for k in range(120):
    i=X.V1MAP[k]
    while ci<i: c.grab(); ci+=1
    F=R.grade(c.retrieve()[1],gain=1.0,sat=1.04)
    F=np.clip(rgb*al+F*(1-al)+.5,0,255).astype(np.uint8); e.stdin.write(F.tobytes())
e.stdin.close(); assert e.wait()==0
V2='deliverables/HT_SYAKIRIN_V2.mp4'; O='deliverables/HT_SYAKIRIN_V2_4.mp4'
# belah bahagian pertama V2 pada keyframe 4.000 s, kemudian cantum (salinan aliran; tiada pengekodan semula)
sh('ffmpeg -v error -y -i work/v2_0.mp4 -map 0:v -c copy -f segment -segment_times 3.8 -reset_timestamps 1 work/seg22_%d.mp4')
open('work/v22.txt','w').write("".join(f"file '{f}'\n" for f in ('h22.mp4','seg22_1.mp4','v2_1.mp4','v2_2.mp4','v2_3.mp4')))
sh(f'ffmpeg -v error -y -f concat -safe 0 -i work/v22.txt -i {V2} -map 0:v -map 1:a -c copy -movflags +faststart {O}')
