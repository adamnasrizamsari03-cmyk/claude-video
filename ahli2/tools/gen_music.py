import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.manual_seed(int(sys.argv[2]))
p = AutoProcessor.from_pretrained("facebook/musicgen-small")
m = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
prompt = ("calm reflective ambient instrumental, warm soft oud melody, gentle airy string pad, "
          "very soft frame drum, slow 72 bpm, peaceful, hopeful, meditative, no vocals")
inp = p(text=[prompt], padding=True, return_tensors="pt")
tokens = int(28 * 50)
with torch.no_grad():
    a = m.generate(**inp, do_sample=True, guidance_scale=3.0, max_new_tokens=tokens)
sr = m.config.audio_encoder.sampling_rate
sf.write(sys.argv[1], a[0, 0].numpy(), sr)
print("ok", sr, a.shape)
