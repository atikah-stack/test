import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=4)
import wave, numpy as np
w=wave.open(sys.argv[1]); A=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
segs, info = m.transcribe(A, language="ms", word_timestamps=True, beam_size=5, vad_filter=False,
    condition_on_previous_text=False, initial_prompt="Assalamualaikum. Mahligai Idaman. Rumah banglo, bilik tidur, ruang tamu, dapur. Aa, umm, err.")
out=[]
for s in segs:
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"s":w.start,"e":w.end,"w":w.word,"p":w.probability} for w in s.words]})
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
json.dump(out, open(sys.argv[3],"w"), ensure_ascii=False, indent=1)
