import json, cv2, numpy as np, os
from concurrent.futures import ProcessPoolExecutor
from procframe import frame_at, guides
p=json.load(open('plan.json')); os.makedirs('sb2',exist_ok=True)
jobs=[]
for k,s in enumerate(p['segments']):
    a,b=s['out']; g=[g for g in p['graphics'] if a-0.2<=g['out'][0]<b]
    t=(g[0]['out'][0]+min(1.3,(g[0]['out'][1]-g[0]['out'][0])*0.55)) if g else (a+b)/2
    if g and g[0]['kind']=='hook': t=1.6
    jobs.append((f'seg_{k:02d}',t,s['label'],s['speed'],s['raw'],s['out'],' '.join(x for x in (g[0]['t1'],g[0]['t2'],g[0].get('t3','')) if x and x not in ('imprint','landskap','split')) if g else ''))
for k,g in enumerate(p['graphics']):
    a,b=g['out']; t=a+1.5 if g['kind']=='hook' else min(a+1.2,(a+b)/2+0.3)
    if g['kind']=='info2': t=a+1.6
    jobs.append((f'gfx_{k:02d}',t,g['kind'],0,g['raw'],g['out'],' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x and x not in ('imprint','landskap','split'))))
for t in [0.04,0.6,1.2,1.8,2.4,2.9]: jobs.append((f'hook_{t}',t,'hook',0,0,0,''))
def run(j):
    name,t=j[0],j[1]; img,r=frame_at(t)
    cv2.imwrite(f'sb2/{name}.jpg',cv2.resize(img,(432,768),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,82])
    if name.startswith('gfx_') or name=='hook_1.8':
        cv2.imwrite(f'sb2/{name}_g.jpg',cv2.resize(guides(img),(432,768),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,82])
    return name,float(r)
with ProcessPoolExecutor(2) as ex: res=dict(ex.map(run,jobs))
json.dump([dict(name=j[0],t=j[1],label=j[2],speed=j[3],raw=j[4],out=j[5],gfx=j[6],r=res[j[0]]) for j in jobs],open('sb2/index.json','w'),ensure_ascii=False)
# cover (full res) clean + guides
img,_=frame_at(1.8); cv2.imwrite('sb2/cover_1080x1920.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('sb2/cover_guides.jpg',cv2.resize(guides(img),(540,960)),[cv2.IMWRITE_JPEG_QUALITY,85])
print('done',len(jobs))
