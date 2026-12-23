import wave,numpy as np
from faster_whisper import WhisperModel
w=wave.open("a.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4,local_files_only=True)
for s,e in((51.9,58.6),(65.5,77.6),(82.2,91.9),(130.9,137.2)):
  for p in(None,"Lalamove, Shah Alam, Klang Valley, Bangi, Kajang, kek, donut, biskut."):
    g,_=m.transcribe(a[int(s*16000):int(e*16000)],language="ms",beam_size=5,initial_prompt=p,condition_on_previous_text=False)
    print(s,"|"," ".join(x.text for x in g),flush=True)
