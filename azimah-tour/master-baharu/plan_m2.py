# v2 plan = plan_m.json (same speed curve, same graphic windows) + planar-tracked imprint ring.
import json, numpy as np
from scipy.ndimage import gaussian_filter1d
P=json.load(open('plan_m.json')); sel=np.load('sel_m.npy'); PL=json.load(open('plane_imprint.json'))['frames']
for g in P['graphics']:
    if g['kind']=='call' and g.get('t3')=='imprint':
        n0=g['track']['n0']; N=len(g['track']['dot'])
        fr=[PL[str(int(sel[n0+k]))] for k in range(N)]
        D=np.array([f['c'] for f in fr]); g['plane']=[f['ell'] for f in fr]
        g['track']['dot']=D.round(1).tolist(); g['track']['lab']=np.stack([gaussian_filter1d(D[:,0],10,mode='nearest'),D[:,1]],1).round(1).tolist()
        E=np.concatenate(g['plane']); print('imprint ring x',E[:,0].min(),E[:,0].max(),'y',E[:,1].min(),E[:,1].max())
json.dump(P,open('plan_m2.json','w'),ensure_ascii=False,indent=1)
