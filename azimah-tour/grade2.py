# Stronger neutral grade: removes exterior blue cast and interior yellow cast measured on near-neutral (white wall / ceiling) pixels.
import json, numpy as np
wb=[x for x in json.load(open('wb.json')) if x]
t=np.array([x['t'] for x in wb]); R=np.array([x['r'] for x in wb]); G=np.array([x['g'] for x in wb]); B=np.array([x['b'] for x in wb]); L=np.array([x['luma'] for x in wb])
def smooth(v,sig=4):
    k=np.exp(-0.5*(np.arange(-3*sig,3*sig+1)/sig)**2); k/=k.sum()
    return np.convolve(np.pad(v,3*sig,mode='edge'),k,'valid')
rg=smooth(R/G); bg=smooth(B/G); Ls=smooth(L)
S=0.9; TR,TB=1.0,0.985          # neutral white with the faintest warmth (premium, not clinical)
gr=np.clip((TR/rg)**S,0.86,1.16); gb=np.clip((TB/bg)**S,0.86,1.16); gg=np.ones_like(gr)
n=0.299*gr+0.587*gg+0.114*gb; gr/=n; gg/=n; gb/=n
gam=np.clip((np.log(np.clip(Ls,60,220)/255)/np.log(162/255))**0.55,0.93,1.10)
json.dump([dict(t=float(a),r=float(b),g=float(c),b=float(d),gamma=float(e)) for a,b,c,d,e in zip(t,gr,gg,gb,gam)],open('grade2.json','w'))
for s in range(0,317,20):
    i=np.searchsorted(t,s); print(f"{s:3d}s R{gr[i]:.3f} G{gg[i]:.3f} B{gb[i]:.3f} gamma{gam[i]:.3f}  (was r/g {rg[i]:.3f} b/g {bg[i]:.3f})")
