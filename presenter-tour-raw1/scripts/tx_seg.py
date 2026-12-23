# Re-time words: transcribe each energy-detected speech segment separately (short context => tighter word timestamps).
import numpy as np,json,sys
from faster_whisper import WhisperModel
S=sys.argv[1]; a=np.fromfile(S+'/full/w/a16.raw',np.int16).astype(np.float32)/32768
SEG=[(0.22,3.13),(3.34,7.73),(8.16,10.41),(11.48,12.39),(12.77,13.65),(13.90,16.16),(16.46,18.79),(19.09,19.84),(20.13,23.27),(23.57,26.02),(26.17,26.66),(27.00,28.15),(28.58,29.28)]
m=WhisperModel('large-v3',device='cpu',compute_type='int8'); out=[]
prompt='Kelantan, Pasir Puteh, English Style, seribu tujuh ratus sembilan puluh empat kaki persegi, tuan puan.'
for s,e in SEG:
    s0=max(0,s-0.15); x=np.concatenate([np.zeros(8000,np.float32),a[int(s0*16000):int((e+0.15)*16000)],np.zeros(8000,np.float32)])
    segs,_=m.transcribe(x,language='ms',word_timestamps=True,initial_prompt=prompt,beam_size=5,vad_filter=False,condition_on_previous_text=False)
    for sg in segs:
        for w in sg.words:
            out.append(dict(w=w.word.strip(),s=round(s0-0.5+w.start,2),e=round(s0-0.5+w.end,2),p=round(w.probability,2)))
    print(f'{s:5.2f}-{e:5.2f}',' '.join(f"{o['w']}@{o['s']:.2f}" for o in out if s-0.3<=o['s']<=e+0.3))
json.dump(out,open(S+'/full/w/words.json','w'),ensure_ascii=False,indent=0)
