# Bandingkan masa perkataan pertama setiap cue subtitle dengan transkripsi whisper audio MP4 akhir.
import json, re, numpy as np
W=json.load(open('work/f2/av_sync.json')); cues=json.load(open('work/f2/cues.json'))
tok=[]
for s in W['transcription']:
    for t in s['tokens']:
        x=t['text'].strip()
        if x and not x.startswith('['): tok.append((x.lower(),t['offsets']['from']/1000,t['offsets']['to']/1000))
# gabung token menjadi perkataan (token bermula dengan ruang = perkataan baru)
words=[]
for s in W['transcription']:
    for t in s['tokens']:
        tx=t['text']
        if tx.startswith('[') or not tx.strip(): continue
        if tx.startswith(' ') or not words: words.append([tx.strip().lower(),t['offsets']['from']/1000,t['offsets']['to']/1000])
        else: words[-1][0]+=tx.lower(); words[-1][2]=t['offsets']['to']/1000
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
rows=[]; used=0
for c in cues:
    fw=norm(c['t'].split()[0]); best=None
    for i,w in enumerate(words):
        if norm(w[0])==fw and abs(w[1]-c['s'])<1.5:
            d=w[1]-c['s']
            if best is None or abs(d)<abs(best[1]): best=(w[1],d)
    rows.append(dict(cue=c['t'],cue_mula=c['s'],whisper=best[0] if best else None,beza_ms=round(best[1]*1000) if best else None))
json.dump(rows,open('renders/fasa2/qc/av_sync.json','w'),indent=1,ensure_ascii=False)
d=np.array([r['beza_ms'] for r in rows if r['beza_ms'] is not None])
print(f'dipadankan {len(d)}/{len(rows)}  min {d.min()} maks {d.max()} median {np.median(d):.0f} |beza|<=200ms: {(abs(d)<=200).sum()}')
for r in rows:
    if r['beza_ms'] is None or abs(r['beza_ms'])>200: print(r)
txt=' '.join(w[0] for w in words); print('900' in txt, 'sembilan ratus' in txt); print(txt[:2000])
