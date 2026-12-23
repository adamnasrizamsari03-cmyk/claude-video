import json,subprocess,numpy as np,wave,os
SR=48000;X=os.path.expanduser("~/.claude/plugins/marketplaces/hyperframes/skills/media-use/audio/assets/sfx/")
D=json.load(open("tl_full.json"));N=D["frames"]*SR//30;t={w["i"]:w["s"] for w in D["words"]}
def ld(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
subprocess.run(["ffmpeg","-v","error","-y","-i","voice_full.wav","-af","equalizer=f=220:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-24dB:ratio=3:attack=8:release=140:makeup=2,loudnorm=I=-15:TP=-2:LRA=7","-ar",str(SR),"vp.wav"],check=True)
v=ld("vp.wav");v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N]
for a_,b_ in((47.80,48.19),(53.70,54.09)):  # leftover 'okay' / repeated 'the spine'
    i,j=int(a_*SR),int(b_*SR);r=np.linspace(1,0,720)[:,None];v[i-720:i]*=r;v[i:j]=0;v[j:j+720]*=r[::-1]
fx=np.zeros((N,2),np.float32);cache={}
def put(n,at,db,cut=None,peak=True):
    """place so the loudest transient lands on `at` (peak=True)"""
    s=cache.setdefault(n,ld(X+n+".mp3"));s=s/np.abs(s).max()
    p=int(np.abs(s).max(1).argmax()) if peak else 0
    if cut: s=s[max(0,p-int(cut[0]*SR)):p+int(cut[1]*SR)].copy();p=min(p,int(cut[0]*SR));k=min(len(s)//3,2400);s[-k:]*=np.linspace(1,0,k)[:,None];s[:k]*=np.linspace(0,1,k)[:,None]
    if n.startswith('impact'):
        s=s.copy();j=np.arange(len(s))/SR-p/SR;s*=np.exp(-np.clip(j,0,None)*5.5)[:,None];db-=4
    if n in('pop','whoosh','whoosh-short','chime','sparkle','typing'): db+=4
    i=int(at*SR)-p;a=max(0,-i);i=max(0,i);s=s[a:a+N-i];fx[i:i+len(s)]+=s*10**(db/20)
EV=[("whoosh-short",t[255],-17),("riser",t[262]-.05,-17,(1.6,.05)),("impact-bass-1",t[262],-7),("whoosh-cinematic",t[0]-.15,-15,(.6,.6)),
("impact-bass-2",t[9],-14),("whoosh",t[14],-17),("whoosh-short",t[24],-16),("impact-bass-2",t[30],-13),
*[("pop",t[i],-15) for i in(39,45,50,55,60,65)],("chime",t[66]+.1,-22),("whoosh",t[68],-16),
("impact-bass-2",t[77],-17),("impact-bass-2",t[78],-16),("error",t[89],-24,(.3,.5)),("whoosh-short",t[90],-15),("impact-bass-1",t[94],-10),
("whoosh",t[100],-17),("typing",t[101],-24,(.1,.9)),("whoosh-short",t[125],-16),("sparkle",t[129],-23),("riser",t[134]-.05,-19,(1.1,.05)),("impact-bass-1",t[134],-9),
("whoosh-short",t[139],-16),("impact-bass-1",t[144],-9),
("whoosh",t[154],-16),("impact-bass-1",t[166],-11),("whoosh-cinematic",t[182]+.3,-17,(.6,.9)),("ping",t[194],-22),("impact-bass-2",t[200],-13),("sparkle",t[203],-24),
("whoosh-short",t[211],-16),("impact-bass-1",t[212],-9),("pop",t[222],-15),("pop",t[224],-15),("whoosh",t[228],-17),("impact-bass-1",t[266],-10),
("notification",t[271],-22),("pop",t[278],-15),*[("click",t[i],-18) for i in(288,290,291,293)],("whoosh-short",t[295],-16),("impact-bass-2",t[296],-12),("chime",t[304],-24),
("whoosh",t[326],-17),("impact-bass-2",t[331],-13),("whoosh-short",t[335],-15),("whoosh-short",t[337],-15),("pop",t[342],-15),("pop",t[348],-15),
("whoosh-short",t[400],-16),("impact-bass-1",t[401],-10),("riser",t[407]+.75,-19,(1.0,.05)),("impact-bass-1",t[407]+.8,-9),("sparkle",t[407]+1.3,-22)]
for e in EV: put(*e)
# quiet noir bed: D-minor drone + heartbeat, synthesised (no licensing)
T=np.arange(N)/SR;bed=np.zeros(N)
for f,g in((73.42,.5),(110,.28),(146.83,.2),(174.61,.13),(220.3,.07)): bed+=g*np.sin(2*np.pi*f*T+.6*np.sin(2*np.pi*.11*T+f))*(.75+.25*np.sin(2*np.pi*(.07+f/9000)*T))
b=60/84;ph=T%(2*b)
for o,g in((0,1),(.24,.6)):
    u=np.clip(ph-o,0,None)*(ph>=o);bed+=g*1.5*np.sin(2*np.pi*(46*u+18*(1-np.exp(-u*28))/28*3))*np.exp(-u*11)*(ph>=o)*np.clip(u*400,0,1)
bed/=np.abs(bed).max()
cs=np.cumsum(np.pad((np.abs(v).max(1)>.05).astype(np.float64),(SR//8+1,SR//8)));q=SR//8*2;env=(cs[q:]-cs[:-q])/q;env=env[:N]
bed*=10**(-13/20)*(1-.55*np.clip(env*1.5,0,1))
fo=np.clip((N/SR-T)/.5,0,1)*np.clip(T/.25+.3,0,1)
m=v+(fx+bed[:,None])*fo[:,None]
for n,x in(("voice",v),("fx",fx),("bed",bed)): print(n,"rms dB",round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),"peak",round(20*np.log10(np.abs(x).max()),1))
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000","mix.wav"],input=m.astype(np.float32).tobytes(),check=True)
