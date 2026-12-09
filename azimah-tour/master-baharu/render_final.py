# Puan Azimah – render from the CLIENT MASTER only: retiming (speed ramp) + approved graphics. Nothing else:
# no cut/trim, no colour change, no crop, no transition, no object removal, NO AUDIO.
# usage: render_m.py OUT.mp4 CRF PRESET
import sys, os, subprocess, numpy as np, cv2
out_path,crf,preset=sys.argv[1],sys.argv[2],sys.argv[3]
W,H=1080,1920; FS=W*H*3; FPS=25
sel=np.load('sel_m.npy'); N=len(sel)
dec=subprocess.Popen(["ffmpeg","-v","quiet","-i","../dl/master.bin","-map","0:v:0","-fps_mode","passthrough",
  "-vf","scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-framerate",str(FPS),"-i","-","-an",
  "-vf","scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
  "-c:v","libx264","-preset",preset,"-crf",crf,"-profile:v","high","-level","4.2","-colorspace","bt709","-color_primaries","bt709",
  "-color_trc","bt709","-color_range","tv","-r",str(FPS),"-movflags","+faststart","-metadata","title=Banglo Split-Level – Puan Azimah",out_path],stdin=subprocess.PIPE)
i=0; n=0
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    while n<N and sel[n]==i:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3)
        p=f"ovf3/o_{n:05d}.png"
        if os.path.exists(p):
            o=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=o[...,3:4].astype(np.float32)/255
            g=(g*(1-a)+o[...,:3]*a+0.5).astype(np.uint8)
        enc.stdin.write(g.tobytes()); n+=1
    i+=1
enc.stdin.close(); dec.kill(); print('written',n,'of',N,'last master frame read',i-1,'rc',enc.wait())
