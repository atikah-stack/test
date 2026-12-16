# Semakan/penyelarasan masa cue subtitle: cue di sempadan segmen EDL = tepat (jeda diukur);
# cue dalaman di-snap ke lembah tenaga terdekat (±0.30 s) jika lembah jelas (>=8 dB bawah median tempatan).
import json, numpy as np, soundfile as sf, sys
sys.path.insert(0,'data'); from edl_v2 import timeline
TL,N=timeline(); B=[d['out'][0] for d in TL]
x,sr=sf.read('work/f2/audio_v2_mentah.wav'); x=x.mean(1) if x.ndim>1 else x
h=int(sr*0.01); e=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]); db=20*np.log10(e)
cues=json.load(open('work/f2/cues.json')); rep=[]
for i,c in enumerate(cues):
    nb=min(B,key=lambda b:abs(b-c['s']))
    if abs(nb-c['s'])<0.15 and False: rep.append(dict(i=i,t=c['t'],s=c['s'],jenis='sempadan',baru=c['s'])); continue
    k=int(c['s']*100); w=db[max(0,k-30):k+31]; j=int(np.argmin(w)); loc=np.median(db[max(0,k-60):k+61])
    new=c['s']
    if loc-w[j]>=8:
        a=max(0,k-30)+j
        while a<len(db)-1 and db[a]<-45 and a<k+40: a+=1          # mula ucapan selepas lembah
        new=round(a/100-0.05,3)                                   # subtitle muncul 50 ms sebelum suara
        if abs(new-c['s'])>0.30 or i in (16,23): new=c['s']        # anjakan besar / bertentangan transkrip perkataan: kekal

    rep.append(dict(i=i,t=c['t'],s=c['s'],jenis='dalaman',lembah_db=round(float(w[j]),1),median_db=round(float(loc),1),baru=new,anjak_ms=round((new-c['s'])*1000)))
for r in rep: print(r)
if '--apply' in sys.argv:
    for r in rep: cues[r['i']]['s']=r['baru']
    for i in range(len(cues)-1):
        if cues[i]['e']>cues[i+1]['s'] or abs(cues[i]['e']-cues[i+1]['s'])<0.05: cues[i]['e']=cues[i+1]['s']
    json.dump(cues,open('work/f2/cues.json','w'),ensure_ascii=False,indent=0)
    open('design/f2_cues.js','w').write('window.CUES='+json.dumps(cues,ensure_ascii=False)+';\n')
json.dump(rep,open('work/f2/subsnap.json','w'),ensure_ascii=False,indent=1)
