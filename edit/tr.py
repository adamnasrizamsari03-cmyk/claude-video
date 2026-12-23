import json,sys,wave,numpy as np
from faster_whisper import WhisperModel
w=wave.open("a.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
k=int(sys.argv[1]); sr=16000
r=np.array([np.sqrt((a[i:i+4800]**2).mean()) for i in range(75*sr,85*sr,800)]); mid=75*sr+int(r.argmin())*800+2400
o=0 if k==0 else mid; b=a[:mid] if k==0 else a[mid:]
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=2,local_files_only=True)
s,i=m.transcribe(b,language="ms",word_timestamps=True,beam_size=2,condition_on_previous_text=False,
 initial_prompt="Okay, so, err, aku nak cerita, korang, umm, macam ni lah, kan, video, content, TikTok.")
W=[]
for x in s:
    print(f"[{x.start+o/sr:.2f}-{x.end+o/sr:.2f}] {x.text}",flush=True)
    W+=[dict(t=w.word.strip(),s=round(w.start+o/sr,3),e=round(w.end+o/sr,3),p=round(w.probability,2)) for w in x.words]
json.dump(W,open(f"transcripts/w{k}.json","w"),ensure_ascii=False); print("DONE")
