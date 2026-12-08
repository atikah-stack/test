import json, subprocess, numpy as np, sys
N=2579; FPS=30; W,H=1080,1920; FS=W*H*3
ts,out=np.load('curve.npy')
pts=np.array([float(l.strip().rstrip(',')) for l in open('pts.txt') if l.strip()])
src_t=np.interp(np.arange(N)/FPS,out,ts)
sel=np.array([int(np.argmin(np.abs(pts-t))) for t in src_t])
d=np.diff(sel)
info=dict(frames=N,first_src=int(sel[0]),last_src=int(sel[-1]),src_total=len(pts),monotonic=bool((d>=0).all()),duplicates=int((d==0).sum()),max_step=int(d.max()),last_src_time=float(pts[sel[-1]]))
print(info); json.dump(dict(info,sel=sel.tolist()),open('render_map.json','w'))
gr=json.load(open('grade.json')); T=np.array([x['t'] for x in gr])
iv=lambda k,t: float(np.interp(t,T,[x[k] for x in gr]))
with open('cmds.txt','w') as f:
    for n,t in enumerate(pts[sel]):
        f.write(f"{n/FPS:.5f} colorchannelmixer@g rr {iv('r',t):.4f}, colorchannelmixer@g gg {iv('g',t):.4f}, colorchannelmixer@g bb {iv('b',t):.4f}, eq@e gamma {iv('gamma',t):.4f};\n")
t0=pts[sel[0]]
fc=(f"[0:v]sendcmd=f=cmds.txt,colorchannelmixer@g=rr={iv('r',t0):.4f}:gg={iv('g',t0):.4f}:bb={iv('b',t0):.4f},"
    f"eq@e=gamma={iv('gamma',t0):.4f}:contrast=1.05:saturation=1.03,curves=all='0/0 0.5/0.5 0.9/0.89 1/0.975'[g];"
    "[g][1:v]overlay=shortest=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]")
dec=subprocess.Popen(["ffmpeg","-v","error","-i","../drive/raw.bin","-fps_mode","passthrough","-vf","scale=in_color_matrix=bt709:in_range=tv","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-framerate","30","-i","-",
  "-framerate","30","-i","ovf/o_%05d.png","-filter_complex",fc,"-map","[v]","-an","-frames:v",str(N),
  "-c:v","libx264","-preset","slow","-crf","16","-profile:v","high","-level","4.2","-pix_fmt","yuv420p",
  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","-r","30","-movflags","+faststart",
  "-metadata","title=One-Take House Tour - Encik Zudi","../zudi_final.mp4"],stdin=subprocess.PIPE)
want=0; i=0
while want<N:
    buf=dec.stdout.read(FS)
    if len(buf)<FS: break
    while want<N and sel[want]==i:
        enc.stdin.write(buf); want+=1
    i+=1
enc.stdin.close(); dec.kill(); r=enc.wait(); print('written',want,'enc rc',r)
