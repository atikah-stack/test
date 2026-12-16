# V4.1 audit filler akustik: cari bunyi bersuara mantap (vokal/nasal berpanjangan, fluks spektrum rendah) >= 160 ms
# dalam julat sumber yang dikekalkan EDL. Calon kemudian disemak dengan whisper (prompt verbatim) + konteks.
import numpy as np, soundfile as sf, json, sys
sys.path.insert(0,'data'); from edl_v2 import KEEP
x,sr=sf.read('work/f2/src16.wav'); H=160; W=400
fr=np.lib.stride_tricks.sliding_window_view(x,W)[::H]*np.hanning(W)
S=np.abs(np.fft.rfft(fr,axis=1))+1e-9; L=np.log(S)
db=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
mel=np.array([L[:,a:b].mean(1) for a,b in zip(np.r_[2:120:6],np.r_[8:126:6])]).T   # jalur kasar
flux=np.r_[0,np.linalg.norm(np.diff(mel,axis=0),axis=1)]
# zcr: bunyi bersuara mempunyai zcr rendah
zc=(np.abs(np.diff(np.sign(fr),axis=1))>0).mean(1)
steady=(db>db.max()-38)&(flux<np.percentile(flux,35))&(zc<0.12)
out=[]
for a,b,_ in KEEP:
    i0,i1=int(a*100),min(int(b*100),len(steady)-3); i=i0
    while i<i1:
        if steady[i]:
            j=i
            while j<i1 and steady[j:j+3].any(): j+=1
            if (j-i)>=16: out.append(dict(s=round(i/100,2),e=round(j/100,2),dur=round((j-i)/100,2),db=round(float(db[i:j].mean()),1),flux=round(float(flux[i:j].mean()),2)))
            i=j
        i+=1
json.dump(out,open('work/f2/filler_calon.json','w'),indent=1)
for o in out: print(o)
