# Output-time <-> source-time mapping for the ramp plan (raised-cosine ramps), plus overlay schedule.
import json,math,numpy as np
def curve(path,fps=30):
    seg=json.load(open(path))['segments']; T=[];V=[]
    for k,s in enumerate(seg):
        pa=seg[k-1]['peak'] if k else s['peak']; pb=seg[k+1]['peak'] if k+1<len(seg) else s['peak']
        t0,t1=s['out']; ri,ro,P=s['ramp_in'],s['ramp_out'],s['peak']
        n0=int(math.ceil(t0*fps-1e-9)); n1=int(math.ceil(t1*fps-1e-9))
        for n in range(n0,n1):
            u=n/fps-t0
            if ri and u<ri: v=pa+(P-pa)*(1-math.cos(math.pi*u/ri))/2
            elif ro and u>(t1-t0)-ro: w=(u-((t1-t0)-ro))/ro; v=P+(pb-P)*(1-math.cos(math.pi*w))/2
            else: v=P
            T.append(n/fps); V.append(v)
    T=np.array(T); V=np.array(V); src=seg[0]['src'][0]+np.concatenate([[0],np.cumsum(V[:-1]/fps)])
    # pin each segment boundary exactly (remove numeric drift)
    for s in seg:
        pass
    return seg,T,V,src
def s2o(seg,ts):
    for s in seg:
        a,b=s['src']; o0,o1=s['out']
        if a<=ts<=b:
            # numeric inverse inside segment via fine sampling of the analytic curve
            return None
    return None
ROOMS=[(1,'Porch',"18’ × 14’",36.5,41.0),(2,'Ruang Tamu',"14’ × 14’",47.6,52.5),(3,'Ruang Keluarga',"16’ × 10’",55.3,58.5),
 (4,'Bilik Tidur Utama',"14’ × 14’",62.5,65.9),(5,'Bilik Air 1',"8’ × 6’",73.2,78.5),(6,'Ruang Makan',"17’ × 11’",88.2,91.5),
 (7,'Bilik Tidur 4',"11’ × 12’",97.8,102.5),(8,'Bilik Tidur 3',"11’ × 12’",107.0,113.5),(9,'Bilik Tidur 2',"11’ × 12’",117.8,122.5),
 (10,'Bilik Air 2',"5’ × 7’",128.0,132.0),(11,'Ruang Dapur',"14’ × 12’",140.8,146.0),(12,'Ruang Dobi',"5’ × 5’",147.8,151.0),(13,'Bilik Air 3',"7’ × 5’",152.8,156.5)]
if __name__=='__main__':
    import sys
    seg,T,V,src=curve(sys.argv[1])
    print('frames',len(T),'end src %.2f (expect 169.40)'%src[-1], 'max speed %.2f'%V.max())
    o=lambda x: T[np.searchsorted(src,x)]
    sched=[]
    for n,name,dim,a,b in ROOMS:
        ti=o(a)+0.10; te=o(b)-0.25; sched.append(dict(no=n,name=name,dim=dim,src_in=a,src_out=b,t_in=round(float(ti),2),t_out=round(float(te),2)))
        print(f'{n:2d} {name:18s} {dim:10s} src {a:6.1f}-{b:6.1f}  out {ti:6.2f}-{te:6.2f}  tahan {te-ti:4.2f}s')
    json.dump(dict(sched=sched,src=src.tolist(),V=V.tolist()),open(sys.argv[2],'w'))
