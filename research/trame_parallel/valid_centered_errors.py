"""Diagnostic attribution for D1-930, without refit."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.centered_d1_930 import make

def audit():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38)
    ht,h=read("H1",f,tr.H1)
    with np.load("experiments-local/centered_d1_930/a/private_predictions.npz",allow_pickle=False) as x:
        t,y,p,q=[x[v] for v in ("t","y","prior","base")]
        for k,v in (("t",t),("y",y),("prior",p),("additive",q)):np.testing.assert_equal(dt[k],v)
        assert t.max()<tr.END
        arms,ok,close=make(ht,h,t-2*tr.DAY)
        status=arms["front"][:,-3]
        assert ok.all() and close.sum()==234 and (status!=0).all()
        w=np.where(y,.5/y.sum(),.5/(~y).sum())
        result={}
        for fit,key in (("long","cross"),("short","front_short")):
            out={}
            for arm,base in (("TWIN",q),("margins",x["simple_"+fit])):
                for s in (-1,1):
                    change=((x[key]>p)!=(base>p))&(s==status)
                    plus=change&((x[key]>p)==y);minus=change&((base>p)==y)
                    row=dict(n=int((s==status).sum()),wins=int(plus.sum()),losses=int(minus.sum()),
                         delta_balanced=float(w[plus].sum()-w[minus].sum()))
                    out.setdefault(arm,{})["valid" if s==1 else "fallback"]=row
            result[fit]=out
    return result

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
