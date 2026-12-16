# V4.1: petakan semua masa output V4 -> V4.1 (selepas buang filler/jeda) melalui masa sumber. Sekali jalan sahaja.
import json, re, numpy as np
P=np.array(json.load(open('work/f2/peta_v4_v41.json'))['pts'])
def M(t): return float(np.interp(t,P[:,0],P[:,1]))
f2=lambda t:f'{M(t):.2f}'
# 1 subtitle
c=json.load(open('work/f2/cues_v4_arkib.json'))
for k in c: k['s']=round(M(k['s']),3); k['e']=round(M(k['e']),3)
c=[k for k in c if k['e']-k['s']>0.05]
json.dump(c,open('work/f2/cues.json','w'),ensure_ascii=False,indent=0)
open('design/f2_cues.js','w').write('window.CUES='+json.dumps(c,ensure_ascii=False)+';\n')
# 2 garis masa overlay
p='design/f2_overlay.html'; s=open(p).read(); a=s.index('  const TL = {'); b=s.index('  };',a)
s=s[:a]+re.sub(r'\d+\.\d\d',lambda m:f2(float(m.group(0))),s[a:b])+s[b:]; open(p,'w').write(s)
# 3 syot render
p='data/f2_render.py'; s=open(p).read(); a=s.index('SHOTS=['); b=s.index('\nTL,N',a)
blk=re.sub(r"(\('[pd]',)(\d+\.\d\d),(\d+\.\d\d)",lambda m:m.group(1)+f2(float(m.group(2)))+','+f2(float(m.group(3))),s[a:b])
blk=re.sub(r"pend=(\d+\.\d\d)",lambda m:'pend='+f2(float(m.group(1))),blk)
s=s[:a]+blk+s[b:]
s=s.replace('t>=26.29',f't>={f2(26.29)}').replace('(t-26.29)',f'(t-{f2(26.29)})')
open(p,'w').write(s); print(len(c),'cue')
