# opening-only motion preview for variant A/B: video 1x up to talk end + 2.5 s of the walk, real presenter audio (no AI, no time-stretch)
import sys,os,subprocess,numpy as np,cv2,json
VAR,out=sys.argv[1],sys.argv[2]; P=json.load(open(f'plan_h{VAR}.json')); FPS=P['fps']; sel=np.load(f'sel_h{VAR}.npy')
talk=[s for s in P['segments'] if s['kind']=='talk']; T=round(talk[-1]['out'][1]+2.5,2); N=int(T*FPS); OV=f'ovf{VAR}'
os.makedirs(OV,exist_ok=True); env=dict(os.environ,PLAN=f'plan_h{VAR}.json'); Q=(N+3)//4
ps=[subprocess.Popen(['node','ovr_h.js',OV,str(i*Q),str(min(N,(i+1)*Q))],env=env) for i in range(4)]; [p.wait() for p in ps]
W,H=1080,1920; FS=W*H*3; tmp=out+'.v.mp4'; need=sel[:N]
dec=subprocess.Popen(['ffmpeg','-v','quiet','-i','../dl/raw.bin','-map','0:v:0','-fps_mode','passthrough','-vf','scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
  '-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',tmp],stdin=subprocess.PIPE)
i=0;n=0
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    while n<N and need[n]==i:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3); p=f'{OV}/o_{n:05d}.png'
        if os.path.exists(p): o=cv2.imread(p,cv2.IMREAD_UNCHANGED); g=o[...,:3].copy() if o.ndim==3 and o.shape[2]==3 else (g*(1-o[...,3:4].astype(np.float32)/255)+o[...,:3]*(o[...,3:4].astype(np.float32)/255)+0.5).astype(np.uint8)
        enc.stdin.write(g.tobytes()); n+=1
    i+=1
enc.stdin.close(); dec.kill(); enc.wait()
A=P['audio']; parts=[];lab=[]
if A['A'][0] is not None:
    a0,a1=A['A']; parts.append(f"[1:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={a1-a0-0.03:.3f}:d=0.03[a1]"); lab.append('[a1]')
b0,b1=A['B']; parts.append(f"[1:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={b1-b0-0.30:.3f}:d=0.30[a2]"); lab.append('[a2]')
af=';'.join(parts)+f";{''.join(lab)}concat=n={len(lab)}:v=0:a=1,highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000,apad=whole_dur={N/FPS:.3f}[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i','../dl/raw.bin','-filter_complex',af,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{N/FPS:.3f}','-movflags','+faststart',out],check=True)
os.remove(tmp); print(VAR,'frames',n,'dur',N/FPS,'->',out)
