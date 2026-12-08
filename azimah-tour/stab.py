# Light stabilisation: remove high-frequency shake only (gaussian sigma 8 frames), soft-clamped so the fixed 1.06 crop never shows edges.
import numpy as np
from scipy.ndimage import gaussian_filter1d, median_filter
m=np.load('motion.npy'); dx,dy,r=m[:,0].copy(),m[:,1].copy(),m[:,2].copy()
bad=m[:,4]<20
for v in (dx,dy,r):
    med=median_filter(v,9); v[bad]=med[bad]
X,Y,R=np.cumsum(dx),np.cumsum(dy),np.cumsum(r)
SIG=8
cx=gaussian_filter1d(X,SIG)-X; cy=gaussian_filter1d(Y,SIG)-Y; cr=gaussian_filter1d(R,SIG)-R
soft=lambda v,L: L*np.tanh(v/L)
cx=soft(cx,26); cy=soft(cy,40); cr=soft(np.degrees(cr),0.6)
np.save('stab.npy',np.stack([cx,cy,cr],1)); print('saved',abs(cx).max(),abs(cy).max(),abs(cr).max())
