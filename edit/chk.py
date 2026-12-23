import sys
from faster_whisper import WhisperModel
import subprocess,numpy as np
f,s,d=sys.argv[1:]
b=subprocess.run(["ffmpeg","-v","error","-ss",s,"-t",d,"-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=2,local_files_only=True)
g,_=m.transcribe(np.frombuffer(b,np.int16).astype(np.float32)/32768,language="ms",beam_size=2,condition_on_previous_text=False)
print("\n".join(f"{x.start+float(s):.1f} {x.text}" for x in g))
