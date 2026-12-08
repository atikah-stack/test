# Output geometry: light stabilisation + fixed 1.06 crop + cinematic opening push-in (1.00 -> 1.06 over the first 3 s).
import numpy as np
ST=np.load('stab.npy'); Z=1.06; C=np.array([540.,960.])
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def params(idx,t_out):
    i0=int(np.floor(idx)); f=idx-i0; i1=min(i0+1,len(ST)-1)
    cx,cy,cr=ST[i0]*(1-f)+ST[i1]*f
    k=ease(t_out/3.0) if t_out<3.0 else 1.0     # opening: correction fades in with the zoom so edges never show
    z=1.0+(Z-1.0)*k
    return z,cx*k,cy*k,cr*k
def matrix(idx,t_out):
    z,cx,cy,cr=params(idx,t_out); a=np.radians(cr); c,s=np.cos(a)*z,np.sin(a)*z
    R=np.array([[c,-s],[s,c]]); t=C-R@(C-np.array([cx,cy]))
    return np.hstack([R,t[:,None]])
def apply_pt(M,p): return M[:,:2]@np.asarray(p)+M[:,2]
