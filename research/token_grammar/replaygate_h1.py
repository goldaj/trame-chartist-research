"""Route fixed forecasts using only already resolved recent disagreements."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
P="9d934828683266d76043067f82804f68fb418eee"
def history(t,origin,disagree,advantage,lag=0):
    end=origin-lag*tr.H1
    i=np.searchsorted(t,end-168*tr.H1)
    j=np.searchsorted(t,end)
    count=np.r_[0,np.cumsum(disagree)]
    wins=np.r_[0,np.cumsum(advantage)]
    return count[j]-count[i],wins[j]-wins[i]
def check():
    t=np.arange(360)*tr.H1
    dis=np.ones(len(t),bool);adv=np.ones(len(t),int)
    o=t[[300]]
    c,w=history(t,o,dis,adv)
    np.testing.assert_equal(c,[168]);np.testing.assert_equal(w,[168])
    adv[300:]*=-50;dis[300:]=False
    np.testing.assert_equal(history(t,o,dis,adv),(c,w))
    adv[299]=-1
    np.testing.assert_equal(history(t,o,dis,adv)[1],[166])
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=Path("exotic483/a/private_predictions.npz")
    with np.load(f) as old:
        for kn,x in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(old[kn],x)
        u=old["cross"];eligible=old["adjustable"]
    d0=q>p;d1=u>p
    dis=(d0!=d1)&eligible
    adv=np.where(dis,(d1==y).astype(int)-(d0==y).astype(int),0)
    pred=dict(base=q,unconditional=np.where(eligible,u,q))
    gate={}
    for k,lag in (("cross",0),("stale",168)):
        n,s=history(t,t-tr.H1,dis,adv,lag)
        used=dis&(n>=8)&(s>0)
        gate[k]=dict(covered=int((dis&(n>=8)).sum()),selected=int(used.sum()),median_resolved=float(np.median(n[dis])),max_resolved=int(n[dis].max()))
        pred[k]=np.where(used,u,q)
    effects={}
    for k,v in pred.items():
        new=(v>p)==y;old=d0==y
        effects[k]=dict(corrected=int((new&~old).sum()),harmed=int((~new&old).sum()))
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=sha256(f.read_bytes()).hexdigest(),reference_sha256=ref,
      adjustable=int(eligible.sum()),disagreements=int(dis.sum()),gates=gate,effects=effects,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
