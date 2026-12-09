# v3 = v2 + room pop-ups delayed where the camera is still at the doorway / finishing a turn (measured motion + visual check)
import json, numpy as np
P=json.load(open('plan_m2.json')); sel=np.load('sel_m.npy'); pn=np.loadtxt('../pts.txt')
SHIFT={'RUANG TAMU':(0.25,0),'BILIK AIR 2':(0.30,0),'RUANG DOBI':(0.40,0.16),'WALK-IN CLOSET':(0.40,0.18)}
mt=lambda t: round(float(pn[int(sel[min(len(sel)-1,int(round(t*25)))])]),2)
for g in P['graphics']:
    if g['kind']=='room' and g['t1'] in SHIFT:
        a,b=SHIFT[g['t1']]; g['out']=[round(g['out'][0]+a,2),round(g['out'][1]+b,2)]; g['master']=[mt(g['out'][0]),mt(g['out'][1])]
        print(g['t1'],g['out'],g['master'],'dur',round(g['out'][1]-g['out'][0],2))
o=sorted((g['out'][0],g['out'][1],g['t1'] or g['t2']) for g in P['graphics'])
assert all(o[i][1]<=o[i+1][0] for i in range(len(o)-1)),'overlap'
# timestamp mapping check: master time of the output frame at each graphic start/end vs stored master
print('max |mapping err| s',max(abs(mt(t)-m) for g in P['graphics'] for t,m in zip(g['out'],g['master'])))
json.dump(P,open('plan_m3.json','w'),ensure_ascii=False,indent=1)
