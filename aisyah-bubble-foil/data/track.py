import numpy as np, subprocess, json, sys
src, s0, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
W,H=270,480
raw = subprocess.run(['ffmpeg','-v','error','-ss',str(s0),'-i',src,'-frames:v',str(n),'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
fr = np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
win = np.outer(np.hanning(H),np.hanning(W))
def shift(a,b):
    A=np.fft.fft2((a-a.mean())*win); B=np.fft.fft2((b-b.mean())*win)
    R=A*np.conj(B); R/=np.abs(R)+1e-9; r=np.real(np.fft.ifft2(R))
    y,x=np.unravel_index(np.argmax(r),r.shape)
    # subpixel parabola
    def sp(c,m,p): d=(m-2*c+p); return 0 if d==0 else 0.5*(m-p)/d
    dy=sp(r[y,x],r[(y-1)%H,x],r[(y+1)%H,x]); dx=sp(r[y,x],r[y,(x-1)%W],r[y,(x+1)%W])
    y+=dy; x+=dx
    if y>H/2: y-=H
    if x>W/2: x-=W
    return x,y
pos=[(0.0,0.0)]
for i in range(1,len(fr)):
    dx,dy=shift(fr[i],fr[i-1]); pos.append((pos[-1][0]+dx*4,pos[-1][1]+dy*4))
json.dump([[round(x,1),round(y,1)] for x,y in pos],open(sys.argv[4],'w'))
print(len(pos), pos[::25])
