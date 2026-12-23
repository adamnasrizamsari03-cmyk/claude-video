import numpy as np, cv2, onnxruntime as ort
import os
K=float(os.environ.get('K','1'))
W,H=round(1080*K),round(1920*K)
ST=os.environ.get('STYLE','B')
RIM={'A':[.42,.44,.48],'B':[.30,.31,.33],'C':[.62,.38,.14]}[ST]
TINT={'A':[1.,.98,.96],'B':[1.,.98,.96],'C':[1.,.82,.58]}[ST]
FL={'A':[.30,.30,.32],'B':[.28,.28,.28],'C':[.42,.26,.10]}[ST]
T0={'A':[.17,.18,.20],'C':[.30,.165,.055]}.get(ST);T1={'A':[.16,.165,.175],'C':[.24,.15,.06]}.get(ST);T2={'A':[.012,.013,.016],'C':[.020,.012,.007]}.get(ST)
def session(th=4):
    o=ort.SessionOptions();o.intra_op_num_threads=th;o.log_severity_level=3
    return ort.InferenceSession("dl/rvm_720x1280.onnx",o,providers=["CPUExecutionProvider"])
class Matte:
    def __init__(s,th=4): s.s=session(th);s.reset()
    def reset(s): s.r=[np.zeros(d,np.float32) for d in((1,16,320,180),(1,20,160,90),(1,40,80,45),(1,64,40,23))]
    def __call__(s,rgb):
        x=(rgb.astype(np.float32)/255).transpose(2,0,1)[None]
        o=s.s.run(["pha","r1o","r2o","r3o","r4o"],{"src":x,**{f"r{i+1}i":s.r[i] for i in range(4)}})
        s.r=o[1:];return o[0][0,0]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K
def wall(cx,cy,scale=1.):
    """crimson bloom gradient (linear 0..1 rgb) centred behind the head"""
    d=np.sqrt(((xx-cx)/(620*scale))**2+((yy-cy)/(760*scale))**2)
    g=np.exp(-(d*1.25)**2); g2=np.exp(-(d*2.4)**2)
    if ST=='B': return (.10+.42*g+.16*g2)[...,None]
    return np.stack([T2[i]+T0[i]*g+T1[i]*g2 for i in range(3)],-1).astype(np.float32)
def grade(rgb,a,cx,cy,pulse=1.,seed=0,scale=1.):
    """rgb uint8 HxWx3 at output size, a float matte. returns float 0..1 (bg, subject premult separate)"""
    f=rgb.astype(np.float32)/255
    a=np.clip((a-.06)/.88,0,1)
    L=f@np.array([.3,.59,.11],np.float32)
    # background: relight, keep faint wall texture
    base=cv2.GaussianBlur(L,(0,0),18*K)
    tex=np.clip(L/np.maximum(base,.05),.55,1.25)
    tex=1+(cv2.GaussianBlur(tex,(0,0),2*K)-1)*.35
    bg=wall(cx,cy,scale)*min(pulse,1.35)*(cv2.GaussianBlur(f,(0,0),5*K)*np.array([1.0,.97,.93],np.float32) if ST=='B' else tex[...,None])
    # subject: lower exposure of whites, contrast, warm skin, cool-neutral shadows
    s=np.clip(f*1.04,0,1)
    s=s*s*(3-2*s)*.45+s*.55
    lum=(s@np.array([.3,.59,.11],np.float32))[...,None]
    s=lum+(s-lum)*1.06
    s=s*np.array([1.03,.965,.93],np.float32)
    # directional key: falloff to frame bottom
    key=1.04-.42*np.clip((yy-(cy+330))/900,0,1); s*=key[...,None]
    # rim light: matte edge, inside subject
    soft=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4)),(0,0),6*K),(W,H))
    rim=np.clip((1-soft)*a*1.5,0,1)**1.3
    s=1-(1-np.clip(s,0,1))*(1-rim[...,None]*np.array(RIM,np.float32)*min(pulse,1.4))
    return bg,s,a
def finish(c,seed=0,bloom=1.):
    c=np.clip(c,0,1.4)
    sm=cv2.resize(c,(W//8,H//8),interpolation=cv2.INTER_AREA)
    hi=np.clip(sm-.42,0,1)
    b=cv2.GaussianBlur(hi,(0,0),5*K)*.5+cv2.GaussianBlur(hi,(0,0),18*K)*.6
    b=cv2.resize(b,(W,H))*np.array(TINT,np.float32)*bloom
    c=1-(1-np.clip(c,0,1))*(1-np.clip(b,0,.6))
    v=1-.5*np.clip(np.hypot((xx-540)/842,(yy-883)/1267)-.45,0,1)**1.4
    c*=v[...,None]
    r=np.random.default_rng(seed); n=r.normal(0,.016,(H//2,W//2)).astype(np.float32)
    c+=cv2.resize(n,(W,H))[...,None]*(1.1-c)
    return (np.clip(c,0,1)*255+.5).astype(np.uint8)
if __name__=="__main__":
    import time
    m=Matte(); outs=[]
    for f in("f5.png","f40.png"):
        m.reset(); im=cv2.imread(f)[...,::-1]
        for _ in range(4): t=time.time();a=m(im);dt=time.time()-t
        up=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4); al=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
        t=time.time();bg,s,al=grade(up,al,470,850); c=finish(bg*(1-al[...,None])+s*al[...,None]);print(dt,time.time()-t)
        outs+=[up,c]
    cv2.imwrite("look.png",cv2.resize(np.hstack(outs)[...,::-1],(2160,960),interpolation=cv2.INTER_AREA))
