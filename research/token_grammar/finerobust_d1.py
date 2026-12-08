"""Audit the fixed fine-scale arm of D1-453 without fitting."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="a5bf54e02ccf717071933dc474b1c725f845eeab"
PATH=Path("daily453/a/private_predictions.npz")

def ba(s,y,g):
    return float(np.mean([s[g&(y==c)].mean() for c in range(2)]))
def run(out):
    v=np.load(PATH,allow_pickle=False)
    t,y,p,b,f=(v[k] for k in ("t","y","prior","base","fine"))
    dt,ref=tr.daily_record(Path("."),38)
    for k,x in (("t",t),("y",y),("prior",p),("additive",b)):np.testing.assert_equal(dt[k],x)
    assert len(t)==1826 and t.max()<tr.END
    yr=tr.month(t).astype("datetime64[Y]")
    good=(f>p)==y;old=(b>p)==y
    repair=good&~old;harm=old&~good
    whole=summary(t,y,p,{"cross":f,"base":b})
    full=whole["paired_month"]["cross-base"]["delta"]
    classes={str(c):dict(n=int((y==c).sum()),repairs=int((repair&(y==c)).sum()),harms=int((harm&(y==c)).sum())) for c in range(2)}
    net=sum((x["repairs"]-x["harms"])/(2*x["n"]) for x in classes.values())
    np.testing.assert_allclose(full,net,rtol=0,atol=1e-14)
    groups={}
    for i in np.unique(yr):
        g=yr==i
        groups[str(i)]=dict(n=int(g.sum()),repairs=int((repair&g).sum()),harms=int((harm&g).sum()),
                            delta=ba(good,y,g)-ba(old,y,g),delta_without=ba(good,y,~g)-ba(old,y,~g))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=sha256(PATH.read_bytes()).hexdigest(),reference_sha256=ref,classes=classes,years=groups,pooled=whole),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
