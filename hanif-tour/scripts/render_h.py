# usage: render_h.py OUT.mp4 CRF PRESET  -> video (30 fps CFR, overlays) + presenter audio (loudness-normalised)
import sys,os,subprocess,numpy as np,cv2,json
out,crf,preset=sys.argv[1:4]; W,H=1080,1920; FS=W*H*3; P=json.load(open('plan_h.json')); FPS=P['fps']
sel=np.load('sel_h.npy'); N=len(sel); tmp=out+'.v.mp4'
dec=subprocess.Popen(['ffmpeg','-v','quiet','-i','../dl/raw.bin','-map','0:v:0','-fps_mode','passthrough','-vf','scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
  '-c:v','libx264','-preset',preset,'-crf',crf,'-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',tmp],stdin=subprocess.PIPE)
i=0;n=0
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    while n<N and sel[n]==i:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3); p=f'ovf/o_{n:05d}.png'
        if os.path.exists(p): o=cv2.imread(p,cv2.IMREAD_UNCHANGED); g=o[...,:3].copy() if o.ndim==3 and o.shape[2]==3 else (g*(1-o[...,3:4].astype(np.float32)/255)+o[...,:3]*(o[...,3:4].astype(np.float32)/255)+0.5).astype(np.uint8)
        enc.stdin.write(g.tobytes()); n+=1
    i+=1
enc.stdin.close(); dec.kill(); rc=enc.wait(); print('video frames',n,'of',N,'rc',rc)
T=N/FPS; e2=20.45-7.971
af=(f"[1:a]atrim=0.32:3.64,asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={3.64-0.32-0.012:.3f}:d=0.012[a1];"
    f"[1:a]atrim=7.971:20.45,asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={20.12-7.971:.3f}:d=0.30[a2];"
    f"[a1][a2]concat=n=2:v=0:a=1,highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000,apad=whole_dur={T:.3f}[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i','../dl/raw.bin','-filter_complex',af,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ac','2',
  '-t',f'{T:.3f}','-movflags','+faststart',out],check=True); os.remove(tmp); print('done',out)
