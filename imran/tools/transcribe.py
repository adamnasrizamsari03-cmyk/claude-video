# Word-level Arabic transcript of the voice clips (Whisper small via transformers).
# Usage: python tools/transcribe.py assets/voice/*.mp3   -> writes transcript-raw.json
# Needs: pip install torch transformers soundfile numpy ; set HF_HUB_DISABLE_XET=1 if the Xet CDN is blocked.
import sys, json, subprocess, numpy as np
from transformers import pipeline
asr = pipeline("automatic-speech-recognition", model="openai/whisper-small", chunk_length_s=30)
out = {}
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, dtype=np.float32)
    r = asr({"raw": a, "sampling_rate": 16000}, return_timestamps="word",
            generate_kwargs={"language": "arabic", "task": "transcribe"})
    out[f] = {"text": r["text"], "words": [[c["text"], c["timestamp"][0], c["timestamp"][1]] for c in r["chunks"]]}
    print(f, "|", r["text"], flush=True)
json.dump(out, open("transcript-raw.json", "w"), ensure_ascii=False, indent=1)
