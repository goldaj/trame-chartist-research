"""Measure D1-920 attribution against the same-clock duration witness."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.mednon_d1_920 import words,cuts,check
from research.token_grammar.wickchoir import read
def run(path):
    check(); f=Path("input")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    x=np.load(path); t,y,p=(x[k] for k in ("t","y","prior"))
    d,_=tr.daily_record(Path("."),38)
    assert len(t)==1826 and t.max()<tr.END
    np.testing.assert_equal(t,d["t"]);np.testing.assert_equal(y,d["y"])
    np.testing.assert_equal(p,d["prior"]);np.testing.assert_equal(x["base"],d["additive"])
    ht,hh=read("H1",f,tr.H1);w,ok=words(ht,hh,t-2*tr.DAY)
    assert ok.all(); m=cuts(w)[:,0]>0
    assert m.sum()==45
    def tab(mask,a,b):
        aa=a>p;bb=b>p
        return dict(n=int(mask.sum()),changes=int((mask&(aa!=bb)).sum()),
                    gain=int((mask&(aa==y)&(bb!=y)).sum()),loss=int((mask&(aa!=y)&(bb==y)).sum()),
                    ba=[float(tr.ba(tr.confusion(y[mask],z[mask],p[mask]).sum(0))) for z in (a,b)])
    return dict(predictions_sha256=sha256(Path(path).read_bytes()).hexdigest(),arms={
        k:{name:tab(s,x[q],x[f"duration_{k}"]) for name,s in (("cut",m),("open",~m),("all",ok))}
        for k,q in (("long","cross"),("short","front_short"))})
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
