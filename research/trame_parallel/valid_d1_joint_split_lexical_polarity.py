"""Audit paired direction by the two lexical closure types."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
from research.token_grammar.h1_phrase_cardinality_swap_d1_1222 import decide,tr,read
def run(path):
    d=np.load(path);t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);f=Path("input")
    assert len(t)==1826 and t.max()<tr.END and sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("H1",f,tr.H1);want=(t-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
    ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    assert (mt[ix]==want).all() and (mx[ix,3]>0).all() and d["valid"].all()
    r=np.diff(np.log(mx[ix,3]),axis=1).reshape(-1,24,3).sum(2)
    v=mx[ix[:,1:],4].reshape(-1,24,3).sum(2)
    s=(r>0).astype(int);v=np.c_[np.zeros(len(s),int),v[:,1:]>v[:,:-1]].astype(int)
    lag=np.c_[np.zeros(len(s),int),v[:,:-1]]
    real=np.array([decide(a,b) for a,b in zip(s,v)])
    late=np.array([decide(a,b) for a,b in zip(s,lag)])
    close=real[:,0]>0;c=late[:,0]>0
    assert (close.sum()==1500)
    b=d["base"]>p; a=d["cross"]>p
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    diff=(a==y).astype(int)-(b==y).astype(int); vals={}
    for k,j in (("open",0),("joint",1),("split",-1)):
        m=real[:,2]==j
        vals[k]=dict(n=int(m.sum()),better=int((m&(diff==1)).sum()),worse=int((m&(diff==-1)).sum()),
            contribution_pp=float(100*(w[m]*diff[m]).sum()))
    assert int((diff!=0).sum())==198 and sum(z["n"] for z in vals.values())==1826
    return dict(n=len(t),source=tr.SOURCE,groups=vals,delayed_closed=int(c.sum()),closed_overlap=int((c&close).sum()),
            when_overlap=int((close&c&(real[:,1]==late[:,1])).sum()),exact_overlap=int((close&c&(real==late).all(1)).sum()))
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
