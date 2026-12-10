import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng"); from src import *
ref=Source(w=108,h=192)
seq={}
for i in range(700,1500): seq[i]=ref.get(i).astype(int)
for t in [705,770,771,772,900,1234,1499]:
    s=Source(w=108,h=192); f=s.get(t).astype(int)
    d=[abs(f-seq[j]).mean() for j in range(t-2,t+3)]
    print(t,['%.2f'%x for x in d])
# far frame test across 120fps boundary
import numpy as np
i=idx_of_E(197.6); print('idx at 197.6',i, PTS[i])
