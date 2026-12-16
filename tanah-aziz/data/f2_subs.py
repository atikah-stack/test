# Isyarat sari kata: frasa ditetapkan manual (teks disahkan, ejaan standard, makna kekal); masa = interpolasi aksara pada masa perkataan whisper, dipeta ke output.
import json, sys, numpy as np
sys.path.insert(0,'data'); from edl_v2 import timeline
W=json.load(open('work/f2_words.json')); tl,N=timeline(); cues=[]
KEY=['Tok Bali','Semerak','RM388,000','6,081 kaki persegi','1,400 kaki persegi','Pantai Bisikan Bayu','500 meter','Masjid Kuala Semerak','Petron Semerak','PM Abe','pakej bina rumah']
for d in tl:
    a,b=d['src'][0]/25,d['src'][1]/25; o0=d['out'][0]/25
    ww=[w for w in W if a-0.05<=(w[1]+w[2])/2<b+0.05] or [['x',a,b]]
    cw=np.cumsum([0]+[len(w[0])+1 for w in ww]); pos=cw/cw[-1]; tt=np.array([w[1] for w in ww]+[min(b,ww[-1][2])])
    txt=d['txt']; c=0
    for ph in d['cues']:
        s=max(a,float(np.interp(c/len(txt),pos,tt))); cues.append(dict(s=round(o0+s-a,3),e=round(d['out'][1]/25,3),t=ph)); c+=len(ph)+1
for i in range(len(cues)-1): cues[i]['e']=min(cues[i]['e'],cues[i+1]['s']) if cues[i+1]['s']-cues[i]['e']<0.3 or cues[i+1]['s']<cues[i]['e'] else cues[i]['e']
for c in cues: c['k']=[k for k in KEY if k.lower() in c['t'].lower()]
json.dump(cues,open('work/f2/cues.json','w'),ensure_ascii=False,indent=0)
open('design/f2_cues.js','w').write('window.CUES='+json.dumps(cues,ensure_ascii=False)+';\n')
for c in cues: print(f"{c['s']:6.2f}-{c['e']:6.2f} ({c['e']-c['s']:.2f}) {c['t']}")
