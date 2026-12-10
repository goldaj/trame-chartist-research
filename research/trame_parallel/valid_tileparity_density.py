"""Audit support, redundancy and actual shifts of H1-1019 boundaries."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.tileparity_h1_1019 import words,cuts,check
from research.token_grammar.wickchoir import read
def run():
    check(); f=Path("input")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.hourly(Path("."),54);t=dt["t"]
    assert len(t)==43800 and t.max()<tr.END
    ht,h=read("H1",f,tr.H1);w,ok=words(ht,h,t-3*tr.H1)
    assert ok.all();a,b=cuts(w).T
    assert (a>0).sum()==363 and (b>0).sum()==1192
    assert np.all((b>0)&(b<=a)| (a==0))
    def row(mask,v):
        h=t[mask]
        words={tuple(word[:n]) for word,n in zip(w[mask],v[mask])}
        return dict(n=len(h),days=len(np.unique(h//tr.DAY)),months=len(np.unique(tr.month(h))),
                 clusters=int(bool(len(h))+np.sum(np.diff(h)>9*tr.H1)),
                 prefix_types=len(words),sign_invariant_types=len({min(s,tuple(-v for v in s)) for s in words}),
                 ternary_prefixes=sum(len(set(s))==3 for s in words),
                 endings={int(k):int((v[mask]==k).sum()) for k in np.unique(v[mask])})
    return dict(primary=row(a>0,a),all_ambiguous=row(b>0,b),same=row((a>0)&(a==b),a),
                delayed=row((a>0)&(a>b),a),ambiguity_only=row((a==0)&(b>0),b))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
