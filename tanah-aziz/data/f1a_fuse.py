# Gabung: KLT berantai (licin, frekuensi tinggi) + homografi terus (tanpa hanyut, frekuensi rendah).
import cv2, numpy as np, json, sys
from scipy.ndimage import gaussian_filter1d
sys.path.insert(0,'data'); from f1a_track import P
key=sys.argv[1]; sig=float(sys.argv[2]) if len(sys.argv)>2 else 12
T=json.load(open(f'work/f1a/track_{key}.json')); D=np.load(f'work/f1a/V_{key}.npy'); T2=json.load(open(f'work/f1a/track2_{key}.json'))
i0,i1=T2['i0'],T2['i1']
C=np.array([cv2.perspectiveTransform(P[None],np.array(T['track'][str(j)]['H']))[0] if str(j) in T['track'] else np.full((5,2),np.nan) for j in range(i0,i1+1)])
ok=~np.isnan(C[:,0,0])
corr=D-C
for a in range(5):
    for b in range(2):
        x=corr[:,a,b]; idx=np.where(ok)[0]; x=np.interp(np.arange(len(x)),idx,x[idx]); corr[:,a,b]=gaussian_filter1d(x,sig,mode='nearest')
Cf=C.copy()
# isi bingkai tanpa KLT dengan terus
Cf[~ok]=D[~ok]; corr[~ok]=0
V=Cf+corr
acc=np.linalg.norm(V[2:]-2*V[1:-1]+V[:-2],axis=2); res=np.linalg.norm(V-D,axis=2)
print('goncangan median %.2f p95 %.2f max %.2f | beza vs terus median %.2f p95 %.2f max %.2f'%(np.median(acc),np.percentile(acc,95),acc.max(),np.median(res),np.percentile(res,95),res.max()))
np.save(f'work/f1a/VF_{key}.npy',V)
