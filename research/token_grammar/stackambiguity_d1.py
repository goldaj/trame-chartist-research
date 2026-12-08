"""D1-596: exact bounds over unknown within-bar symbol order."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read
from research.token_grammar.typedstack_d1 import word,parse
PROTOCOL="7c35a3a9f5f3b422c87f76dd6ebf00fb67ce95c4"
def bounds(b,w):
    states={(): (0,0)};peak=1
    for x,y in zip(b,w):
        after={}
        for stack,(lo,hi) in states.items():
            first=bool(y and stack and stack[-1]==y)
            z=stack[:-1] if first else stack
            z=z+(x,) if x else z
            other=stack+(x,) if x else stack
            second=bool(y and other and other[-1]==y)
            other=other[:-1] if second else other
            for key,hit in ((z,first),(other,second)):
                if key in after:
                    a,b=after[key];after[key]=(min(a,lo+hit),max(b,hi+hit))
                else:after[key]=(lo+hit,hi+hit)
        states=after;peak=max(peak,len(states))
    return min(a for a,b in states.values()),max(b for a,b in states.values()),peak
def brute(b,w):
    count=[]
    for rule in product((False,True),repeat=len(b)):
        seq=[]
        for x,y,r in zip(b,w,rule):
            s=[("push",x),("pop",y)]
            seq.extend(s if r else s[::-1])
        stack=[];n=0
        for op,x in seq:
            if x:
                if op=="push":stack.append(x)
                elif stack and stack[-1]==x:stack.pop();n+=1
        count.append(n)
    return min(count),max(count)
def check():
    n=0
    for a in product((-1,0,1),repeat=8):
        assert bounds(a[:4],a[4:])[:2]==brute(a[:4],a[4:])
        n+=1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
    return n
def run():
    n=check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    with np.load(Path("daily595/a/private_predictions.npz"),allow_pickle=False) as archive:t=archive["t"]
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x).transpose(1,0,2)
    a=np.array([bounds(u,v) for u,v in zip(b[ok],z[ok])])
    q=np.array([[len(parse(u,v)[0]),len(parse(u,v,opfirst=True)[0])] for u,v in zip(b[ok],z[ok])])
    lo,hi,peak=a.T
    assert np.all(q.min(1)>=lo) and np.all(q.max(1)<=hi)
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,n=int(ok.sum()),timing_sha256=sha256(t.astype("<i8").tobytes()).hexdigest(),synthetic=n,
      uncertain=int((lo<hi).sum()),uniform_miss_min=int((q.min(1)>lo).sum()),uniform_miss_max=int((q.max(1)<hi).sum()),
      uniform_miss_either=int(((q.min(1)>lo)|(q.max(1)<hi)).sum()),uniform_same_but_uncertain=int(((q.min(1)==q.max(1))&(lo<hi)).sum()),
      peak_states=int(peak.max()),median_states=float(np.median(peak)),width_hist=np.bincount(hi-lo).tolist(),predictive_fit=False)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
