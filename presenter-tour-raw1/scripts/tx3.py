import sys,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
import numpy as np
a=np.frombuffer(open(sys.argv[1],'rb').read()[44:],dtype=np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,language='ms',word_timestamps=True,temperature=0,condition_on_previous_text=False,
  initial_prompt='Rumah di belakang abang ni berkeluasan seribu tujuh ratus sembilan puluh empat kaki persegi. Ada empat bilik tidur, tiga bilik air, tuan puan.')
for s in segs:
  print(f'[{s.start+16:.2f}-{s.end+16:.2f}] {s.text}')
  print('  ',' '.join(f'{w.word.strip()}@{w.start+16:.2f}-{w.end+16:.2f}' for w in s.words))
