import json,sys,subprocess,wave,numpy as np
from edl import build,W
pv=["HOOK","MAAF","UPDATE","BARU","BANGI","PICKUP","FRESH"]; full="full" in sys.argv; tag="full" if full else "pv"
SR=48000
subprocess.run(["ffmpeg","-v","error","-y","-i","../source.mp4","-vn","-ac","1","-ar",str(SR),"-af","highpass=f=85,afftdn=nr=10:nf=-32:tn=1","v48.wav"],check=True)
w=wave.open("v48.wav");a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
S=[];f=0;out=[]
B=build(None if full else pv)
for q_,(n,s,e) in enumerate(B):
    fs=round(s*60);k=max(1,round((e-s)*30));x=a[fs*SR//60:fs*SR//60+k*SR//30].copy()
    x=np.pad(x,(0,k*SR//30-len(x)));m=int(.012*SR);r=np.linspace(0,1,m);x[:m]*=r;x[-m:]*=r[::-1]
    out.append(x);S.append(dict(n=n,fs=fs,k=k,f0=f,s=fs/60,e=fs/60+k/30));f+=k
    tail=14 if n=='HOOK' else (120 if full else 20) if q_==len(B)-1 else 0
    if tail: S[-1]['k']+=tail;f+=tail;z_=np.zeros(tail*SR//30,np.float32);out.append(z_)
    if tail==120:  # let the final word ring out to the end of the source
        i_=fs*SR//60+k*SR//30;y_=a[i_:i_+int(.31*SR)].copy();y_[-1200:]*=np.linspace(1,0,1200);z_[:len(y_)]=y_;out[-2][-m:]=a[i_-m:i_]
def mp(t,names):
    for g in S:
        if g["n"] in names and t<g["e"]: return (g["f0"]+max(0,(t-g["s"])*30))/30
idx={}
from edl import P
words=[]
for n,i,j in P:
    if not any(g["n"]==n for g in S): continue
    for q in range(i,j+1):
        s=mp(W[q]["s"]+.02,[n]);e=mp(W[q]["e"]-.02,[n])
        last=[g for g in S if g["n"]==n][-1];end=(last["f0"]+last["k"])/30
        s=end-.1 if s is None else s; e=end if e is None else e
        words.append(dict(i=q,n=n,t=W[q]["t"],s=round(s,3),e=round(max(e,s+.05),3)))
json.dump(dict(frames=f,segs=S,words=words),open(f"tl_{tag}.json","w"),ensure_ascii=False,indent=0)
y=(np.concatenate(out)*32767).clip(-32768,32767).astype(np.int16)
o=wave.open(f"voice_{tag}.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(y.tobytes());o.close();print(tag,f/30,len(S))
if not full: print(" ".join(f"{x['i']}:{x['t']}@{x['s']:.2f}" for x in words))
