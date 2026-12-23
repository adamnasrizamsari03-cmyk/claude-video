"""matte.py k n : cache RVM matte + aligned source frame index per output frame"""
import sys,json,os,cv2,numpy as np,subprocess
cv2.setNumThreads(1)
from look import Matte
D=json.load(open("tl_full.json"));N=D["frames"];k,n=map(int,sys.argv[1:3]);os.makedirs("mt",exist_ok=True)
S=D["segs"];cum=0;m=Matte(1);LAST=9566
# split by whole segments, balanced by frame count
for g in S:
    own=int(cum/N*n);cum+=g["k"]
    if own!=k: continue
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,g['fs']/60-.004):.4f}","-i","../source.mp4","-frames:v",str(2*g["k"]),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    m.reset()
    for j in range(2*g["k"]):
        if g["fs"]+j>LAST: break
        b=p.stdout.read(720*1280*3)
        if len(b)<720*1280*3: break
        if j%2: continue
        im=np.frombuffer(b,np.uint8).reshape(1280,720,3)
        if j==0: m(im);m(im)
        cv2.imwrite(f"mt/{g['f0']+j//2}.png",(m(im)*255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
    p.kill();p.wait()
