import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
import json,numpy as np
from src import idx_of_E,PTS
from rooms import ROOMS
M=json.load(open("/tmp/claude-0/s/472480194831/scratchpad/motion.json"))
Mi={round(m[0],4):m for m in M}
arr=np.array(M); E=arr[:,0]; mag=np.hypot(arr[:,1],arr[:,2])+np.abs(arr[:,3])*300; sharp=arr[:,6]
print(len(M), 'motion rows; E->', E[:2], 'rows per frame?')
for r in ROOMS:
    no,name,dim,e0,e1,c=r; i0=idx_of_E(e0); i1=idx_of_E(e1)
    # motion.json indexed by frame order (row k = frame k+1)
    win=60  # 2.4 s real
    best=None
    for i in range(i0,max(i0+1,i1-win)):
        mm=mag[i-1:i-1+win]; sh=sharp[i-1:i-1+win]
        jitter=np.abs(np.diff(arr[i-1:i-1+win,1:3],axis=0)).mean()
        sc=mm.mean()+2*jitter-0.002*np.median(sh)
        if best is None or sc<best[0]: best=(sc,i,mm.mean(),jitter,np.median(sh))
    sc,i,mm,j,sh=best
    print(f"{no:2d} {name:18s} E {e0:6.1f}-{e1:6.1f} R {i0/25:6.2f}-{i1/25:6.2f} realdur {(i1-i0)/25:5.1f}s | best R {i/25:6.2f} (E {PTS[i]:6.2f}) motion {mm:5.2f}px/f jitter {j:4.2f} sharp {sh:6.0f}")
