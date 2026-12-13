# usage: render_h.py OUT.mp4 CRF PRESET  -> video (30 fps CFR, overlays) + presenter audio (loudness-normalised)
import sys,os,subprocess,numpy as np,cv2,json
out,crf,preset=sys.argv[1:4]; W,H=1080,1920; FS=W*H*3; VAR=os.environ.get('VAR','B'); P=json.load(open(f'plan_h{VAR}.json')); FPS=P['fps']
sel=np.load(f'sel_h{VAR}.npy'); OV=f'ovf{VAR}'; N=len(sel); tmp=out+'.v.mp4'
dec=subprocess.Popen(['ffmpeg','-v','quiet','-i','../dl/raw.bin','-map','0:v:0','-fps_mode','passthrough','-vf','scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
  '-c:v','libx264','-preset',preset,'-crf',crf,'-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',tmp],stdin=subprocess.PIPE)
i=0;n=0
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    while n<N and sel[n]==i:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3); p=f'{OV}/o_{n:05d}.png'
        if os.path.exists(p): o=cv2.imread(p,cv2.IMREAD_UNCHANGED); g=o[...,:3].copy() if o.ndim==3 and o.shape[2]==3 else (g*(1-o[...,3:4].astype(np.float32)/255)+o[...,:3]*(o[...,3:4].astype(np.float32)/255)+0.5).astype(np.uint8)
        enc.stdin.write(g.tobytes()); n+=1
    i+=1
enc.stdin.close(); dec.kill(); rc=enc.wait(); print('video frames',n,'of',N,'rc',rc)
T=N/FPS; A=P['audio']; parts=[];lab=[]
if A['A'][0] is not None:
    a0,a1=A['A']; parts.append(f"[1:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={a1-a0-0.03:.3f}:d=0.03[a1]"); lab.append('[a1]')
b0,b1=A['B']; parts.append(f"[1:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={b1-b0-0.30:.3f}:d=0.30[a2]"); lab.append('[a2]')
af=';'.join(parts)+f";{''.join(lab)}concat=n={len(lab)}:v=0:a=1,highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000,apad=whole_dur={T:.3f}[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i','../dl/raw.bin','-filter_complex',af,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ac','2',
  '-t',f'{T:.3f}','-movflags','+faststart',out],check=True); os.remove(tmp); print('done',out)
