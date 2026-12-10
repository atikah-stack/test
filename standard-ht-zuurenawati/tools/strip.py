import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from src import *; import cv2,numpy as np
a=float(sys.argv[1]); b=float(sys.argv[2]); st=float(sys.argv[3]); out=sys.argv[4]; cols=int(sys.argv[5]) if len(sys.argv)>5 else 10
s=Source(w=162,h=288); tiles=[]
R=a
while R<=b+1e-6:
    f=np.ascontiguousarray(s.get(int(round(R*25)))[...,::-1].copy()); cv2.putText(f,f"R{R:.2f} E{PTS[int(round(R*25))]:.1f}",(3,14),0,0.4,(0,255,255),1); tiles.append(f); R+=st
while len(tiles)%cols: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]),[cv2.IMWRITE_JPEG_QUALITY,80])
