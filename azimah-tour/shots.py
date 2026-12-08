import json, numpy as np
p=json.load(open('plan.json')); ts,out=np.load('curve.npy')
o=lambda t: float(np.interp(t,ts,out))
shots=[]
for i,s in enumerate(p['segments']):
    a,b=s['raw']
    # moment shown: for reveals the middle of the graphic, else middle of segment
    g=[g for g in p['graphics'] if a-0.5<=g['raw'][0]<b]
    if g:
        ga,gb=g[0]['raw']; t=ga+min(1.2,(gb-ga)*0.5) if g[0]['kind']!='hook' else 1.6
    else: t=(a+b)/2
    shots.append(dict(i=i,raw=round(t,2),out=round(o(t),2),label=s['label'],speed=s['speed'],kind=s['kind'],seg_raw=s['raw'],seg_out=s['out'],gfx=(g[0]['t1']+' '+g[0]['t2']).strip() if g else ''))
json.dump(shots,open('shots.json','w'),ensure_ascii=False,indent=1)
print(len(shots))
