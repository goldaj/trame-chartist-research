"""Audit unchanged H1-1016 forecasts by UTC year and rhythm-mask stratum."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.duomesures_h1_1016 import words,cuts,check
from research.token_grammar.wickchoir import read,summary

def run(pred):
    check()
    f=Path("input")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    x=np.load(pred);t,y,p,q=(x[k] for k in ("t","y","prior","base"))
    assert len(t)==43800 and t.max()<tr.END
    ht,h=read("H1",f,tr.H1);w,ok=words(ht,h,t-3*tr.H1)
    assert ok.all()
    a=cuts(w)[:,0]>0;b=cuts(-w)[:,0]>0
    assert a.sum()==19894
    for target in ("alt_long","alt_short"):
        assert not ((x[target]!=q)&~b&(x["simple_"+target[4:]]==q)).any()
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
    preds={"base":q,"cross":x["alt_long"],"alt_short":x["alt_short"]}
    def row(mask,boots=False):
        vals=summary(t[mask],y[mask],p[mask],{k:v[mask] for k,v in preds.items()})
        return vals if boots else dict(n=vals["n"],scores=vals["scores"])
    return dict(predictions_sha256=sha256(Path(pred).read_bytes()).hexdigest(),pooled=row(np.ones(len(t),bool),True),
                years={j:row(yr==j) for j in np.unique(yr)},
                masks={"neither":row(~a&~b),"original_only":row(a&~b),"complement_only":row(~a&b),"both":row(a&b)})
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("predictions");a=p.parse_args()
    print(json.dumps(run(a.predictions),sort_keys=True,indent=2))
