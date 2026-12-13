# composite overlay PNGs (dir) on full-res source frames for given output frames -> jpgs; usage: comp.py ovdir outdir n1 n2 ...
import sys,subprocess,numpy as np,cv2,os
ov,od=sys.argv[1],sys.argv[2]; N=[int(x) for x in sys.argv[3:]]; sel=np.load('sel_h.npy'); os.makedirs(od,exist_ok=True)
want=sorted(set(int(sel[n]) for n in N)); expr='+'.join(f'eq(n\\,{i})' for i in want)
raw=subprocess.run(['ffmpeg','-v','quiet','-i','../dl/raw.bin','-map','0:v:0','-fps_mode','passthrough','-vf',f"select='{expr}',scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int",
  '-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout
fr={i:np.frombuffer(raw[k*1080*1920*3:(k+1)*1080*1920*3],np.uint8).reshape(1920,1080,3) for k,i in enumerate(want)}
for n in N:
    g=fr[int(sel[n])].astype(float); p=f'{ov}/o_{n:05d}.png'
    if os.path.exists(p): o=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(float); a=o[...,3:]/255; g=g*(1-a)+o[...,:3]*a
    cv2.imwrite(f'{od}/c_{n:05d}.jpg',g.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
