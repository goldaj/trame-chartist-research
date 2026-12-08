"""Route fixed D1 forecasts from causal concentration of hourly movement."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.wickchoir import read,summary
P="b1d7222c7daa95ba5d8c155b68827e8eafea787d"
def concentration(r):
    a=abs(r);return a.max(1)/np.maximum(a.sum(1),1e-14)
def check():
    check_source()
    a=np.array([[0,1,-1,2],[0,0,0,-1.]])
    np.testing.assert_equal(concentration(a),[.5,1.]);np.testing.assert_equal(concentration(a*7),[.5,1.])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"));assert len(t)==1826 and t.max()<tr.END
    f=Path("daily380/a/private_predictions.npz")
    with np.load(f) as old:
        for kn,x in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(old[kn],x)
        u=old["uniform"];good=old["adjustable"]
    ht,hx=read("H1",folder,tr.H1)
    r,_,v=source(ht,hx,t-tr.DAY);rr,_,vv=source(ht,hx,t-2*tr.DAY)
    ok=v&vv&good
    a,b=concentration(r),concentration(rr)
    gate={k:np.zeros(len(t),bool) for k in ("cross","stale","uniform")}
    mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        gate["uniform"]|=ev
        for kn,x in (("cross",a),("stale",b)):gate[kn]|=ev&(x>np.quantile(x[train],.75))
    pred=dict(base=q,**{kn:np.where(m,u,q) for kn,m in gate.items()})
    assert all(v.any() for v in gate.values())
    correctly=(q>p)==y
    effects={}
    for kn,x in pred.items():
        new=(x>p)==y
        effects[kn]=dict(corrected=int((new&~correctly).sum()),harmed=int((~new&correctly).sum()))
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=sha256(f.read_bytes()).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,
      routed={kn:int(x.sum()) for kn,x in gate.items()},effects=effects,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
