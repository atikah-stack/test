import json, numpy as np
wb=[x for x in json.load(open('wb.json')) if x]
t=np.array([x['t'] for x in wb]); R=np.array([x['r'] for x in wb]); G=np.array([x['g'] for x in wb]); B=np.array([x['b'] for x in wb]); L=np.array([x['luma'] for x in wb])
def smooth(v,sig=3):  # 4 Hz samples, sigma 3 = 0.75 s
    k=np.exp(-0.5*(np.arange(-3*sig,3*sig+1)/sig)**2); k/=k.sum()
    return np.convolve(np.pad(v,3*sig,mode='edge'),k,'valid')
rg=smooth(R/G); bg=smooth(B/G); Ls=smooth(L)
S=0.7                        # partial: keep the warm cove-LED character of the interior
TR,TB=1.00,0.975             # neutral white, hint of warmth
gr=np.clip((TR/rg)**S,0.90,1.14); gb=np.clip((TB/bg)**S,0.90,1.14); gg=np.ones_like(gr)
# normalise so overall brightness unchanged by WB (luma-weighted)
n=0.299*gr+0.587*gg+0.114*gb; gr/=n; gg/=n; gb/=n
# exposure: gentle gamma toward luma 145
gam=np.clip((np.log(np.clip(Ls,60,220)/255)/np.log(160/255))**0.5,0.94,1.08)  # >1 brightens via eq gamma
out=[dict(t=float(a),r=float(b),g=float(c),b=float(d),gamma=float(e)) for a,b,c,d,e in zip(t,gr,gg,gb,gam)]
json.dump(out,open('grade.json','w'))
for s in range(0,317,16):
    i=np.searchsorted(t,s); print(f"{s:3d}s gains R{gr[i]:.3f} G{gg[i]:.3f} B{gb[i]:.3f} gamma{gam[i]:.3f}")
