"""Balanced-accuracy ceiling for a correction model tied to word closures."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.twoparse_d1_865 import make_days
from research.token_grammar.rankveto_h1_952 import make

def ceiling(y,baseline,s):
    bad=(y!=baseline)
    cls=(y,~y)
    n=np.array([i.sum() for i in cls])
    gain=.5*sum((bad&s&i).sum()/m for i,m in zip(cls,n))
    ba=.5*sum((~bad&i).sum()/m for i,m in zip(cls,n))
    allowed=float(ba+gain)
    return dict(coverage=int(s.sum()),baseline=float(ba),ceiling=allowed,
                repairs_ceiling=int((bad&s).sum()),
                oracle_fraction_to_goal=(.6-ba)/gain if gain else None)
def main():
    np.testing.assert_equal(ceiling(np.array([1,1,0,0],bool),np.array([0,1,1,0],bool),
                            np.array([1,0,0,0],bool))["ceiling"],.75)
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);out={}
    for h,ds in (("H1",tr.hourly(root,54)[0]),("D1",tr.daily_record(root,38)[0])):
        t,y,p,q=(ds[k] for k in ("t","y","prior","cut" if h=="H1" else "additive"))
        assert len(t)==(43800 if h=="H1" else 1826) and t.max()<tr.END
        if h=="H1":
            rows,ok=make(ht,hx,t-3*tr.H1); keys=("veto","simple")
        else:
            rows,ok=make_days(ht,hx,t-2*tr.DAY);keys=("dual","one")
        out[h]={k:ceiling(y,q>p,ok&(rows[k][:,0]>0)) for k in keys}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
