"""Audit of the maximum payoff of corrections restricted to partial voice disagreement."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar import shear_h1_1026 as h1, shear_d1_929 as d1

def audit():
    root=Path(".")
    hx,_=tr.hourly(root,54)
    dx,_=tr.daily_record(root,38)
    ht,ho=read("H1",root/"input",tr.H1)
    result={}
    for name,mod,ref,key,step,lag,run in (
            ("H1",h1,hx,"cut",tr.H1,3,"shear_h1_1026"),
            ("D1",d1,dx,"additive",tr.DAY,2,"shear_d1_929")):
        file=root/"experiments-local"/run/"a"/"private_predictions.npz"
        with np.load(file,allow_pickle=False) as x:
            t,y,p,q=[x[v] for v in ("t","y","prior","base")]
            for k,v in (("t",t),("y",y),("prior",p),(key,q)):
                np.testing.assert_equal(ref[k],v)
            assert t.max()<tr.END
            _,ok,active=mod.make(ht,ho,t-lag*step)
            cut=ok&active
            monitor=json.loads((file.parent/"metrics.json").read_text())
            assert cut.sum()==monitor["closures"]
            yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
            r={}
            for year in ["all",*np.unique(yr)]:
                s=np.ones(len(t),bool) if year=="all" else yr==year
                yy=y[s]
                base=q[s]>p[s]
                errors=base!=yy
                fixes=errors&cut[s]
                ba=lambda c: .5*sum(c[yy==k].mean() for k in (0,1))
                r[year]=dict(total=int(s.sum()),cuts=int(cut[s].sum()),
                    errors_fixable=int(fixes.sum()),base=float(ba(~errors)),
                    oracle_bound=float(ba(~errors|fixes)),
                    actual_front_disagreements_at_cuts=int(((x["cross"][s]>p[s])!=base)[cut[s]].sum()))
        result[name]=r
    return result

if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
