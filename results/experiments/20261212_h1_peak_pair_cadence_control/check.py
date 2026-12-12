from pathlib import Path
from collections import Counter
import json
from hashlib import sha256
import numpy as np
from parent import parse,START,END,H,read

def group(t,s):
    return s,(t//(6*H))%4

def rates(real,witness):
    a=Counter(group(t,s) for t,s in real.items())
    b=Counter(group(t,s) for t,s in witness.items())
    return {(s,h):min(1.0,(a[s,h]+1)/(b[s,h]+1)) for s in (1,2) for h in range(4)}

def thin(d,p):
    return {t:s for t,s in d.items()
        if int.from_bytes(sha256(f"peakpair-v1:{t}".encode()).digest()[:8],"big") < p[group(t,s)]*2**64}

def dh(t,d):
    spans={v:j for v,j in zip(t,np.cumsum(np.r_[False,np.diff(t)!=H]))}
    n=np.zeros(5)
    for a,b in zip(k:=sorted(d),k[1:]):
        if spans[a]==spans[b]:
            n[np.searchsorted([3,6,12,24],(b-a)//H)]+=1
    return n/n.sum()

def side(d):
    return sum(s==1 for s in d.values())/len(d)

def summarize(t,d,r):
    return dict(count=len(r),upper=side(r),gaps=dh(t,r).tolist(),
        rel=len(r)/len(d)-1,side_pp=100*(side(r)-side(d)),
        tv=float(np.abs(dh(t,r)-dh(t,d)).sum()/2),
        jaccard=len(d.keys()&r.keys())/len(d.keys()|r.keys()))

if __name__=="__main__":
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    o,hi,lo,cl=a[:,:4].T
    w=np.column_stack(((hi-np.maximum(o,cl)), (np.minimum(o,cl)-lo)))
    w=np.divide(w,(hi-lo)[:,None],out=np.zeros_like(w),where=(hi>lo)[:,None])
    tr=t<START
    p=rates(parse(t[tr],w[tr]),parse(t[tr],w[tr],True))
    t,w=t[~tr],w[~tr]
    d,r=parse(t,w),parse(t,w,True)
    c=thin(r,p)
    m=t[len(t)//2]
    assert thin({k:v for k,v in r.items() if k<m},p)=={k:v for k,v in c.items() if k<m}
    assert c.items()<=r.items()
    m0,m1,m2=(summarize(t,d,row) for row in (d,r,c))
    passed=dict(count=abs(m2["rel"])<=.10,side=abs(m2["side_pp"])<=3,
                gaps=m2["tv"]<=.10,jaccard=m2["jaccard"]<.4)
    print(json.dumps(dict(candidate=m0,permuted=m1,thinned=m2,passed=passed,rates=list(p.values()),source=pin),sort_keys=True))
