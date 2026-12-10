"""Quantify silence ambiguities after adding causal sub-hour counts and end-age."""
import json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
from research.trame_parallel.world_halving_clock import confirmed,H

def audit(t,seen):
    c={label:defaultdict(Counter) for label in ('count','count_age','half_split','half_split_age','quarters_age')}
    for origin in t:
        j=np.searchsorted(seen,origin,side="right")
        k=np.searchsorted(seen,origin-H,side="right")
        v=seen[k:j];seq=np.r_[origin-H,v,origin]
        p=np.diff(seq);gap=int(p.max())
        assert (p>=0).all() and p.sum()==H
        word=int(gap>=H/2)-int(gap<H/4)
        end=int(p[-1]>=H/2)-int(p[-1]<H/4)
        q=tuple(map(int,np.diff(np.searchsorted(v,origin-H+np.arange(5)*(H//4),side='right'))))
        assert sum(q)==j-k
        hh=(q[0]+q[1],q[2]+q[3])
        for label,key in zip(c,((j-k,),(j-k,end),hh,hh+(end,),q+(end,))):c[label][key][word]+=1
    d={label:dict(keys=len(b),impossible=sum(v.total()-max(v.values()) for v in b.values()),ambiguous=sum(len(v)>1 for v in b.values())) for label,b in c.items()}
    for fa,fr in (("count","count_age"),("count","half_split"),("count_age","half_split_age"),("half_split","half_split_age"),("half_split_age","quarters_age")):
        assert d[fa]['impossible']>=d[fr]['impossible']
    return dict(n=len(t),partitions=d)
def run():
    x=audit(np.array([H]),np.array([H//4,H//2,3*H//4],dtype=int))
    assert x["partitions"]["count"]["impossible"]==0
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
