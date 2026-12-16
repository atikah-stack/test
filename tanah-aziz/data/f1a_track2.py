# Jejak v2: homografi TERUS sauh->bingkai k (SIFT, kawasan sekitar lot) untuk setiap bingkai -> tiada hanyut terkumpul.
# Kemudian licin trajektori bucu (Savitzky-Golay ringan) & ukur goncangan sisa vs aliran KLT tempatan.
import cv2, numpy as np, json, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'data'); from f1a_track import frames, region, direct, f2f, P
FN=None; FA=None; MA=None
def init(fn,ai,Ha):
    global FN,FA,MA,HA
    FN=fn; cap=cv2.VideoCapture('assets/src/'+fn); cap.set(cv2.CAP_PROP_POS_FRAMES,ai); _,FA=cap.read()
    HA=np.array(Ha); MA=region(cv2.perspectiveTransform(P[None],HA)[0],FA.shape)
def one(j):
    cap=cv2.VideoCapture('assets/src/'+FN); cap.set(cv2.CAP_PROP_POS_FRAMES,j); ok,f=cap.read()
    if not ok: return j,None,0
    Hd,n=direct(FA,f,MA,s=0.5)
    if Hd is None: return j,None,0
    return j,(Hd@HA).tolist(),n
if __name__=='__main__':
    fn=sys.argv[1]; A=json.load(open(sys.argv[2])); i0,i1=int(sys.argv[3]),int(sys.argv[4])
    out={}
    with ProcessPoolExecutor(4,initializer=init,initargs=(fn,A['idx'],A['H'])) as ex:
        for j,H,n in ex.map(one,range(i0,i1+1)):
            out[j]=dict(H=H,inl=n)
    V=np.array([cv2.perspectiveTransform(P[None],np.array(out[j]['H']))[0] if out[j]['H'] else np.full((5,2),np.nan) for j in range(i0,i1+1)])
    np.save(f'work/f1a/V_{fn[:9]}.npy',V)
    inl=[out[j]['inl'] for j in range(i0,i1+1)]
    print('inlier min/median',min(inl),int(np.median(inl)),'gagal',sum(1 for j in out if out[j]['H'] is None))
    d=np.linalg.norm(np.diff(V,axis=0),axis=2)
    acc=np.linalg.norm(V[2:]-2*V[1:-1]+V[:-2],axis=2)
    print('gerak bucu/bingkai median %.2f max %.2f px; pecutan (goncangan) median %.2f p95 %.2f max %.2f'%(np.nanmedian(d),np.nanmax(d),np.nanmedian(acc),np.nanpercentile(acc,95),np.nanmax(acc)))
    json.dump(dict(fn=fn,i0=i0,i1=i1,inl=inl),open(f'work/f1a/track2_{fn[:9]}.json','w'))
