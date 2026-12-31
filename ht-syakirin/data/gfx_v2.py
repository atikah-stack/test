import sys, json, subprocess, cv2; sys.path.insert(0,'data'); import plan_v2 as V
def run(j): json.dump(j, open('work/jobs_v2.json','w')); subprocess.run(['node','data/gfx_v2.js','work/jobs_v2.json'], check=True)
def ink(n):
    a=cv2.imread(f'work/gfx2/{n}.png',-1); m=(a[...,3]>200)&(a[...,:3].max(2)>200); y,x=m.nonzero(); return (x.max()-x.min()+1)/2,(y.max()-y.min()+1)/2
hk=lambda n,t,c,s:{'name':n,'html':f'<div class=h style="color:{c};font-size:{s}px">{t}</div>'}
L=[('hk1','TERSERGAM INDAH BANGLO','#fff'),('hk2','MODERN TRADITIONAL','#FFC83D')]
run([hk(n,t,c,100) for n,t,c in L]); sz=[100*V.HOOK_H[i]/ink(L[i][0])[1] for i in (0,1)]
jobs=[hk(n,t,c,round(s,2)) for (n,t,c),s in zip(L,sz)]
def plan(act):
    s='<svg width="232" height="290" viewBox="123 223 729 906" style="display:block"><rect x="123" y="223" width="729" height="906" rx="14" fill="#1f3344" fill-opacity=".9"/>'
    for i in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]:
        x0,y0,x1,y1=V.PLAN[i]; s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{"#FFC83D" if i==act else "#8496a6"}" stroke="#1f3344" stroke-width="9"/>'
    return s+'</svg>'
for i,n,d,_,_,g in V.ROOMS:
    jobs.append({'name':f'n{i}','html':f'<div class=l style="font:700 62px P;color:#fff">{n}</div>'})
    jobs.append({'name':f'd{i}','html':f'<div class=l style="font:600 52px P;color:#FFC83D">{d.replace("′","&#39;")}</div>'})
    if g=='C': jobs.append({'name':f'p{i}','html':plan(i)})
run(jobs); print('hook ink',ink('hk1'),ink('hk2'),'saiz',sz)
