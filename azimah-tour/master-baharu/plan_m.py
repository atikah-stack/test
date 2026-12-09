# FINAL PLAN on the client's master only. Each master frame is one 25 fps camera frame, so the output (25 fps) advances
# `speed` master frames per output frame (1.0x = real time, 1.7x = the client's own pace). No frame is removed by an edit:
# the curve is monotonic from master frame 0 to the last frame; faster sections simply skip frames as any speed-up does.
import json, numpy as np
from scipy.ndimage import gaussian_filter1d
pn=np.loadtxt('../pts.txt'); NF=len(pn); FPS=25
fi=lambda t: float(np.interp(t,pn,np.arange(NF)))        # master timestamp -> master frame index
src=json.load(open('plan_new.json'))
SEG=[(s['master'][0],s['master'][1],s['speed'],s['label'],s['kind']) for s in src['segments']]
SEG[0]=(0.0,)+SEG[0][1:]; SEG[-1]=(SEG[-1][0],float(pn[-1])+0.03)+SEG[-1][2:]
for i in range(1,len(SEG)): SEG[i]=(SEG[i-1][1],)+SEG[i][1:]     # contiguous, no gaps
SEG=[s for s in SEG if s[3]!="(dissolve klien)"]
for i in range(1,len(SEG)): SEG[i]=(SEG[i-1][1],)+SEG[i][1:]
SEG=[(a,b,sp,l.replace(" (sinki + cermin bersih)",""),k) for a,b,sp,l,k in SEG]
# graphics: approved set (hook, callouts, porch, info, info2, 16 rooms, stairs) + approved closing line from the storyboard
GFX=[]
for g in src['graphics']:
    d=dict(kind=g['kind'],t1=g['t1'],t2=g['t2'],t3=g.get('t3',''),master=g['master'])
    if d['kind']=='hook': d['master']=[0.03,g['master'][1]]
    GFX.append(d)
# speed per master frame, eased (Hann, 0.9 s of camera time = 22 frames) in 1/speed space
f=np.arange(NF+1,dtype=float)
sp=np.array([next(s[2] for s in SEG if s[0]<=pn[min(int(x),NF-1)]<s[1]+1e-6) for x in f])
w=23; k=np.hanning(w); k/=k.sum(); inv=np.convolve(np.pad(1/sp,w,mode='edge'),k,'same')[w:-w]
outt=np.concatenate([[0],np.cumsum(inv[:-1]/FPS)])        # output seconds at each master frame index
total=float(outt[NF-1]); N=int(np.floor(total*FPS))+1
sel=np.interp(np.arange(N)/FPS,outt,f); sel=np.clip(np.round(sel).astype(int),0,NF-1); sel[-1]=NF-1
o=lambda t: float(np.interp(fi(t),f,outt))
P=dict(fps=FPS,frames=N,total_out=round(N/FPS,2),master_total=round(float(pn[-1]),3),master_frames=NF,
  segments=[dict(master=[round(a,2),round(min(b,pn[-1]),2)],speed=s,label=l,kind=k,
                 client_speed=round((fi(min(b,pn[-1]))-fi(a))/25/max(min(b,pn[-1])-a,1e-6),2),out=[round(o(a),2),round(o(min(b,pn[-1])),2)]) for a,b,s,l,k in SEG],
  graphics=[dict(g,out=[round(o(g['master'][0]),2),round(o(g['master'][1]),2)]) for g in GFX])
d=np.diff(sel)
P['check']=dict(first_master_frame=int(sel[0]),last_master_frame=int(sel[-1]),monotonic=bool((d>=0).all()),
  max_step=int(d.max()),max_speed=float(sp.max()),min_speed=float(sp.min()),repeats=int((d==0).sum()))
np.save('sel_m.npy',sel); json.dump(P,open('plan_m.json','w'),ensure_ascii=False,indent=1)
print('TOTAL',P['total_out'],'frames',N,P['check'])
# callout tracks per output frame (no crop/zoom: master coords = output coords)
import os
if os.path.exists('track_m.json'):
    TR=json.load(open('track_m.json')); NAMES={"LANDSKAP HALAMAN":"landskap","SPLIT-LEVEL":"split","IMPRINT CONCRETE":"imprint"}
    for g in P['graphics']:
        if g['kind']!='call': continue
        tr=TR[g['t2']]; xy=np.array(tr['xy']); n0=int(np.ceil(g['out'][0]*FPS)); n1=int(np.floor(g['out'][1]*FPS)); D=[]
        for n in range(n0,n1+1):
            k=float(np.interp(n/FPS,outt,f))-tr['i0']; k=min(max(k,0),len(xy)-1)
            D.append([np.interp(k,np.arange(len(xy)),xy[:,0]),np.interp(k,np.arange(len(xy)),xy[:,1])])
        D=np.array(D); L=np.stack([gaussian_filter1d(D[:,0],10,mode='nearest'),D[:,1]],1)
        g['t3']=NAMES[g['t2']]; g['track']=dict(n0=n0,dot=D.round(1).tolist(),lab=L.round(1).tolist())
        print(g['t2'],'dot x',D[:,0].min().round(),D[:,0].max().round(),'y',D[:,1].min().round(),D[:,1].max().round())
    json.dump(P,open('plan_m.json','w'),ensure_ascii=False,indent=1)
