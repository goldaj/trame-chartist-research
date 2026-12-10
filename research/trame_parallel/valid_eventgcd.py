"""Audit where matched H1-1027 predictions disagree, without refitting."""
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.eventgcd_h1_1027 import words,frontiers

def audit():
    root=Path(".")
    ref,_=tr.hourly(root,54)
    t0,h=read("H1",root/"input",tr.H1)
    with np.load("experiments-local/eventgcd_h1_1027/a/private_predictions.npz",allow_pickle=False) as x:
        t,y,p,q=[x[v] for v in ("t","y","prior","base")]
        for k,v in (("t",t),("y",y),("prior",p),("cut",q)):np.testing.assert_equal(ref[k],v)
        assert t.max()<tr.END
        w,ok=words(t0,h,t-3*tr.H1)
        assert ok.all()
        g,f=frontiers(w)
        assert (g>0).sum()==39304
        assert (g[g>0]>=f[g>0]).all()
        group={"delayed":g>f,"same":(g==f)&(g>0),"open":g==0}
        result={}
        for fit,key in (("long","cross"),("short","front_short")):
            gdec=x[key]>p
            fdec=x["matched_"+fit]>p
            wrong=q>p
            weights=np.where(y,.5/y.sum(),.5/(~y).sum())
            rows={}
            for name,m in group.items():
                changed=(gdec!=fdec)&m
                wins=changed&(gdec==y)
                losses=changed&(fdec==y)
                rows[name]={"n":int(m.sum()),"wins":int(wins.sum()),"losses":int(losses.sum()),
                    "relative_balanced_delta":float(weights[wins].sum()-weights[losses].sum()),
                    "reference_errors":int(((wrong!=y)&m).sum())}
            result[fit]=rows
        return result

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
