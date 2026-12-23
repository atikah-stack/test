import sys, json, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
a=np.frombuffer(open(sys.argv[1],"rb").read()[44:],dtype=np.int16).astype(np.float32)/32768
segs, info = m.transcribe(a, language="ms", word_timestamps=True, vad_filter=False, beam_size=5, temperature=0.0, condition_on_previous_text=False,
  initial_prompt="Aa, ee, emm, ha. Tuan puan, abang nak, aa, tunjuk rumah ni. Ee, jom.")
out=[]
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
    for w in s.words: print(f"    {w.start:6.2f}-{w.end:6.2f} {w.word} ({w.probability:.2f})", flush=True)
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end,"p":w.probability} for w in s.words]})
json.dump(out, open(sys.argv[2],"w"), ensure_ascii=False, indent=1)
