import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
from faster_whisper import WhisperModel
import wave, numpy as np
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
w=wave.open(sys.argv[1]); A=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
for a,b,pr in [(9.2,11.2,"Tulis semua nombor dengan perkataan, contoh: seribu lima ratus enam puluh tujuh kaki persegi."),(9.2,10.35,"Tulis nombor dengan perkataan: tiga ribu empat ratus."),(10.2,11.2,"Tulis nombor dengan perkataan: enam puluh satu."),(0,4.9,"Loghat Kelantan. Hok mana-mana hok suka bela kucing."),(0,4.9,None),(6.3,12.1,"Sebab rumah belakang saya ni berkeluasan")]:
    seg=A[int(a*16000):int(b*16000)]
    for temp in (0.0,):
        s,_=m.transcribe(seg,language="ms",beam_size=5,initial_prompt=pr,word_timestamps=False,condition_on_previous_text=False)
        print(f"{a}-{b} prompt={pr!r:.30} ->"," ".join(x.text for x in s),flush=True)
