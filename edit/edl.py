import json,wave,numpy as np
W=json.load(open("transcripts/words.json"))
w=wave.open("d.wav");a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
h=160;r=np.array([np.sqrt((a[max(0,i-160):i+240]**2).mean()) for i in range(0,len(a),h)]);db=20*np.log10(np.convolve(r,np.ones(5)/5,'same')+1e-6)
sp=np.percentile(db,75);th=sp-11
q=db<th
for u,v in zip(W,W[1:]):   # untranscribed sound between words (fillers) counts as a gap
    if v["s"]-u["e"]>.35: q[int(u["e"]*100)+3:int(v["s"]*100)-3]=True
def runs(mn):
    o=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)>=mn*100:o.append((i/100,j/100))
            i=j
        else:i+=1
    return o
P=[("HOOK",254,262),("MAAF",0,22),("UPDATE",23,33),("BARU",36,66),("BANGI",68,96),("PICKUP",97,106),
("FRESH",120,145),("SPINE",154,167),("LALA",180,186),("KV",188,195),("RISAU",198,200),("DOA",202,214),("GRAB",215,234),
("TEMBAK",263,267),("DM",271,272),("WS",275,293),("JANGAN",294,309),("RENO",326,354),("END",392,407)]
def snap(t,side):
    """move edge to the quietest point within +-0.12s"""
    k=int(t*100);lo=max(0,k-(3 if side else 12));hi=min(len(db),k+(22 if side else 5));x=db[lo:hi]+np.abs(np.arange(lo,hi)-k-(6 if side else 0))*.3
    return (lo+int(x.argmin()))/100
OE={'JANGAN':120.48}
OV={'HOOK':100.94,'SPINE':63.57,'FRESH':50.24}
def build(names=None):
    out=[]
    for n,i,j in P:
        if names and n not in names: continue
        s=OV.get(n) or snap(W[i]["s"],0);e=OE.get(n) or snap(W[j]["e"],1);cur=s
        for x,y in runs(.20):
            if y<=s+.02 or x>=e-.02: continue
            x1=max(x,s);y1=min(y,e)
            if x<=s+.03: cur=max(s,y-.06);continue
            if y>=e-.03: e=min(e,x+.16);continue
            if y1-x1>.30: out.append([n,round(cur,2),round(x1+(.12 if db[int(x1*100)+6]<th+4 else .04),2)]);cur=y1-.06
        out.append([n,round(cur,2),round(e,2)])
    return out
if __name__=="__main__":
    pass
    print(np.percentile(db,[1,5,10,20,50,75,95]).round(1),th.round(1))
    print(" ".join(f"{x:.2f}-{y:.2f}" for x,y in runs(.2)))
    S=build();tot=0
    for n,s,e in S:
        print(n,s,e,"@%.2f"%tot," ".join(w["t"] for w in W if s-.05<=(w["s"]+w["e"])/2<=e+.05));tot+=e-s
    print(len(S),tot)
