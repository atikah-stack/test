import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from src import *; import cv2,numpy as np
from rooms import ROOMS
H0={1:33.92,2:54.84,3:61.16,4:68.52,5:78.88,6:90.68,7:121.12,8:134.64,9:151.88,10:170.0,11:178.16,12:187.2,13:201.48,14:212.96,15:225.32,16:234.68,17:244.6,18:249.04,19:266.24,20:289.0,21:361.56}
if len(sys.argv)>1: H0.update(json.load(open(sys.argv[1])))
s=Source(w=180,h=320); tiles=[]
for r in ROOMS:
    no=r[0]; R=H0[no]
    row=[]
    for d in (0,1.2,2.4):
        i=int(round((R+d)*25)); f=s.get(i).copy() if i>=0 else None
        f=np.ascontiguousarray(f[...,::-1]); cv2.putText(f,f"{no} R{R+d:.1f}",(4,16),0,0.45,(0,255,255),1); row.append(f)
    tiles.append(np.hstack(row))
rows=[np.hstack(tiles[i:i+3]) for i in range(0,21,3)]
sheet=np.vstack(rows); cv2.imwrite(sys.argv[2] if len(sys.argv)>2 else "../hero.jpg",sheet,[cv2.IMWRITE_JPEG_QUALITY,80]); print(sheet.shape)
