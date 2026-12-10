"""Prove coarse end-age redundant given quarter counts, and test exact age."""
import json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
from research.trame_parallel.world_halving_clock import confirmed,H

def features(origin,v):
    p=np.diff(np.r_[origin-H,v,origin])
    word=int(p.max()>=H/2)-int(p.max()<H/4)
    age=int(p[-1]>=H/2)-int(p[-1]<H/4)
    q=tuple(map(int,np.diff(np.searchsorted(v,origin-H+np.arange(5)*(H//4),side='right'))))
    via_quarters=-1 if q[3] else 0 if q[2] else 1
    assert via_quarters==age
    return q,age,int(p[-1]),word

def audit(t,seen):
    c=defaultdict(Counter);d=defaultdict(Counter)
    for origin in t:
        j=np.searchsorted(seen,origin,side="right")
        k=np.searchsorted(seen,origin-H,side="right")
        q,age,age_exact,word=features(origin,seen[k:j])
        c[q][word]+=1;d[q+(age_exact,)][word]+=1
    metrics=lambda v:dict(keys=len(v),unrecoverable=sum(x.total()-max(x.values()) for x in v.values()))
    return dict(n=len(t),only_quarters=metrics(c),quarters_plus_exact_end_age=metrics(d))
def run():
    x=audit(np.array([H]),np.array([H//4,H//2,3*H//4],dtype=int))
    assert x["only_quarters"]["unrecoverable"]==0
    q=lambda x:features(H,np.array(x)*60000)
    for a,b in (([15,31,50],[1,44,50]),([14,28,42,56],[1,26,31,56])):
        x,y=q(a),q(b)
        assert x[:3]==y[:3] and x[3]!=y[3]
    assert [q([m])[1] for m in (30,31,45,46)]==[1,0,0,-1]
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert not amb and len(book)==72693
    h=np.array(sorted(book));times=np.array([book[i] for i in h])
    assert (np.diff(times)>=0).all()
    # Recency and confirmations remain historical observations from this tape.
    ok=(h[6:]-h[:-6])==6;seen=times[6:][ok]+H
    utc=lambda s:int(np.datetime64(s,"ms").astype(int))
    t=np.arange(max(utc("2020-01-01"),((seen[0]+24*H)//H+1)*H),min(utc("2021-01-01"),seen[-1]-24*H),H)
    for i in np.flatnonzero(np.diff(h)!=1):t=t[(t<times[i]-24*H)|(t>times[i+1]+24*H)]
    p=audit(t,seen)
    j=t[len(t)//2];assert audit([j],seen[seen<=j])==audit([j],seen)
    return dict(pin=PIN,results=p)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
