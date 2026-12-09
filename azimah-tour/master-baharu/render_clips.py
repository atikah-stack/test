# One decode pass of the client master -> full v2 preview + 13 short motion-preview clips (same retiming + v2 overlays).
# Preview-only extras: HUD speed readout on the speed-ramp clips; crop+0.5x slow-mo on the count-up inspection clip.
import os, subprocess, numpy as np, cv2, json
W,H=1080,1920; FS=W*H*3; FPS=25
sel=np.load('sel_m.npy'); N=len(sel); OUT='../clips'; os.makedirs(OUT,exist_ok=True)
CL=[('01_opening_hook',0,3.4,None),('02_lokasi',14.2,18.9,None),('03_count_up_slowmo_crop',14.3,16.4,'crop'),
    ('04_landskap_point_tracking',2.8,5.4,None),('05_split_level_callout',5.6,8.1,None),('06_imprint_planar_tracking',12.1,14.6,None),
    ('07_porch_dimension',7.8,12.4,None),('08_ikon_spesifikasi',22.6,29.0,None),('09_room_popup',29.2,32.6,None),
    ('10_tangga_arah',108.8,114.9,None),('11_penutup_branding',159.8,164.92,None),
    ('12a_speed_ramp_ruang_tamu_makan',28.8,40.4,'hud'),('12b_speed_ramp_laluan_3x',51.0,66.0,'hud')]
sp=np.gradient(sel.astype(float)); sp=np.convolve(np.pad(sp,6,mode='edge'),np.ones(13)/13,'same')[6:-6]
def enc(path,w,h,crf='18',preset='medium'):
    return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-framerate",str(FPS),"-i","-","-an",
      "-vf","scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p","-c:v","libx264","-preset",preset,"-crf",crf,
      "-profile:v","high","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","-movflags","+faststart",path],stdin=subprocess.PIPE)
E={c[0]:None for c in CL}
full=enc('../PREVIEW_v2_Azimah_1080x1920.mp4',W,H,'20','medium')
dec=subprocess.Popen(["ffmpeg","-v","quiet","-i","../dl/master.bin","-map","0:v:0","-fps_mode","passthrough",
  "-vf","scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
i=0;n=0
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    while n<N and sel[n]==i:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3); p=f"ovf2/o_{n:05d}.png"
        if os.path.exists(p):
            o=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=o[...,3:4].astype(np.float32)/255; g=(g*(1-a)+o[...,:3]*a+0.5).astype(np.uint8)
        full.stdin.write(g.tobytes()); t=n/FPS
        for name,a0,a1,mode in CL:
            if not (a0<=t<a1): continue
            if mode=='crop':
                if E[name] is None: E[name]=enc(f'{OUT}/{name}.mp4',1080,560)
                fr=np.ascontiguousarray(g[240:800]); E[name].stdin.write(fr.tobytes()); E[name].stdin.write(fr.tobytes())
            elif mode=='hud':
                if E[name] is None: E[name]=enc(f'{OUT}/{name}.mp4',W,H)
                h=g.copy(); cv2.rectangle(h,(40,60),(470,200),(0,0,0),-1); h=cv2.addWeighted(h,0.55,g,0.45,0)
                cv2.putText(h,'PREVIEW SAHAJA',(62,105),cv2.FONT_HERSHEY_SIMPLEX,1.0,(255,255,255),2,cv2.LINE_AA)
                cv2.putText(h,f'Kelajuan {sp[n]:.1f}x',(62,175),cv2.FONT_HERSHEY_SIMPLEX,1.6,(63,210,255),3,cv2.LINE_AA)
                E[name].stdin.write(h.tobytes())
            else:
                if E[name] is None: E[name]=enc(f'{OUT}/{name}.mp4',W,H)
                E[name].stdin.write(g.tobytes())
        n+=1
    i+=1
full.stdin.close(); dec.kill()
for e in E.values(): e.stdin.close(); e.wait()
print('written',n,'of',N,'last master frame',i-1,'full rc',full.wait())
