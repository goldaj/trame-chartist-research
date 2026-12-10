"""Audit ceilings for closure-only fixes, with exact class weights."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import tileparity_h1_1019 as tile,letter_h1_1018 as letter
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_sparse_ceiling import evaluate

def run():
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.hourly(Path("."),54); t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,h=read("H1",f,tr.H1);end=t-3*tr.H1
    w,ok=tile.words(ht,h,end);a,b=tile.cuts(w).T
    v,ok2=letter.words(ht,h,end);l,_,_=letter.eligible(v)
    assert ok.all() and ok2.all() and [(a>0).sum(),(b>0).sum(),(l>0).sum()]==[363,1192,10734]
    x=y.astype(bool); pred=q>p
    masks=dict(tile=a>0,delay=(a>0)&(a>b),ambiguous=b>0,letter=l>0,letter_plus_tile=(l>0)|(a>0),
               letter_plus_ambiguous=(l>0)|(b>0))
    assert np.isclose(evaluate(x,pred,np.zeros(len(t),bool))["base"],.5571427244616225)
    return {k:evaluate(x,pred,m) for k,m in masks.items()}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
