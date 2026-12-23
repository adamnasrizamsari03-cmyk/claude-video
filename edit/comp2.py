"""comp.py <k> <n> [frame,frame..]  render contiguous chunk k of n (or stills) from tl_pv.json"""
import sys,json,subprocess,os,cv2,numpy as np
cv2.setNumThreads(1)
import look2 as look
from look2 import W,H,Matte,grade,finish
D=json.load(open("tl_pv.json"));N=D["frames"];k,n=int(sys.argv[1]),int(sys.argv[2])
still=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else None
fr=still or list(range(N*k//n,N*(k+1)//n))
w={x["i"]:round(x["s"]*30) for x in D["words"]}
Z=[1.0,1.13,1.05,1.18]
seg=[next(i for i,g in enumerate(D["segs"]) if g["f0"]<=f<g["f0"]+g["k"]) for f in range(N)]
# flashes: hook slam, section changes; value = frame, strength
FL=[(w[262],1.),(w[262]+20,1.6),(w[9],.5),(w[24],.7),(w[30],.6),(w[39],.4),(w[68],.8),(w[88],.5),(w[94],1.),(w[125],.8),(w[134],1.2),(w[139],.6),(w[144],1.)]
PUNCH=[(w[262],.07),(w[9],.04),(w[30],.05),(w[94],.07),(w[134],.09),(w[144],.07)]
def flash(f): return sum(s*np.exp(-(f-t)/4.) for t,s in FL if f>=t)+sum(s*.35 for t,s in FL if f==t-1)
def zoom(f):
    i=seg[f];g=D["segs"][i];z=Z[i%4]
    if g["n"]=="BARU": z=1.0
    z+=.035*(f-g["f0"])/max(60,g["k"])
    return z+sum(s*np.exp(-(f-t)/5.) for t,s in PUNCH if f>=t)
class Src:
    def __init__(s): s.p=None
    def get(s,i):
        if s.p is None or not 0<=i-s.pos<40:
            if s.p: s.p.kill();s.p.wait()
            s.p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,i/60-.004):.4f}","-i","../source.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE);s.pos=i
        while True:
            b=s.p.stdout.read(720*1280*3);s.pos+=1
            if s.pos>i: return np.frombuffer(b,np.uint8).reshape(1280,720,3)
def lay(l,f):
    p=cv2.imread(f"gfx/f{look.ST}/{l}_{f}.png",-1).astype(np.float32)/255
    if p.shape[2]==3: return None
    a=p[...,3:]
    return p[...,2::-1]*a,a
src=Src();m=Matte(1);last=-1;cy=850.;cx=470.
enc=None if still else subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"part{k}.mp4"],stdin=subprocess.PIPE)
for f in fr:
    g=D["segs"][seg[f]];sf=g["fs"]+2*(f-g["f0"]);im=src.get(sf)
    if seg[f]!=last: m.reset();[m(im) for _ in range(2)];last=seg[f]
    a=m(im).copy()
    nc,lb,st,_=cv2.connectedComponentsWithStats((a>.35).astype(np.uint8))
    keep=np.isin(lb,[q for q in range(1,nc) if st[q,4]>2500]).astype(np.uint8)
    a*=cv2.dilate(keep,np.ones((9,9),np.uint8))
    # bright wall slivers trapped between arm and torso
    r=im[1000:,430:].astype(np.int16);mx=r.max(2);mn=r.min(2);a[1000:,430:]*=1-np.clip((mn-140)/30,0,1)*((mx-mn)<34)
    z=zoom(f);sc=W/720*z;M=np.float32([[sc,0,490-(490/1.5)*sc],[0,sc,1000-(1000/1.5)*sc]])
    if f<16*0: pass
    up=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    up=np.clip(up.astype(np.float32)*1.35-cv2.GaussianBlur(up,(0,0),1.6).astype(np.float32)*.35,0,255)
    al=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    fl=flash(f);pulse=1+.05*np.sin(f/30*2*np.pi*.5)+.55*fl
    bg,s,al=grade(up,al,cx,cy,pulse=min(pulse,2.1),scale=1+.18*min(fl,1.5))
    p=lay("back",f)
    if p: bg=bg*(1-p[1])+p[0]
    al=al[...,None];c=bg*(1-al)+s*al
    if fl>.05: c=c+np.array(look.FL,np.float32)*min(fl,1.6)*.33
    o=finish(c,seed=f,bloom=1+fl*.6)
    p=lay("front",f)
    if p: o=np.clip(o*(1-p[1])+p[0]*255,0,255).astype(np.uint8)
    if N-f<=8: o=(o*((N-1-f)/8)).astype(np.uint8)
    if still: cv2.imwrite(f"still{look.ST}_{f}.png",o[...,::-1])
    else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close();enc.wait()
