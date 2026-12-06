import sys,json,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device="cpu",compute_type="int8")
for f in sys.argv[2:]:
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language="ms",word_timestamps=True,vad_filter=False,beam_size=5,initial_prompt="Promosi Pakej Rumah Sejuk. Pakej Silver, Pakej Gold. Bata merah bahagian luar, pemasangan aluminium bubble foil atap. Kurangkan haba. Tuan-puan, orang Kelantan, bina rumah dengan kita.")
    words=[{"w":x.word.strip(),"s":round(x.start,2),"e":round(x.end,2)} for s in segs for x in s.words]
    json.dump(words,open(f+".p.json","w"),ensure_ascii=False)
    print("##",f); print(" ".join(f'[{x["s"]:.2f}-{x["e"]:.2f}]{x["w"]}' for x in words),flush=True)
