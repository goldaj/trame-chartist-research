"""Joint monthly sign-flip diagnostic for a chronological H1 candidate panel."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="1fffc87e5475d9d05d127738e4d612e8c3f37802"
PANEL=(481,482,483,485,486,489,490,492,493,495,498)
def blocks(t,y,b,d):
    y=y.astype(bool); d=d.astype(bool);b=b.astype(bool)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=np.array([(b==y)[tr.month(t)==m]@w[tr.month(t)==m] for m in np.unique(tr.month(t))])
    z=((d==y).astype(float)-(b==y))*w
    totals=np.stack([z[:,tr.month(t)==m].sum(1) for m in np.unique(tr.month(t))])
    return totals,base
def check():
    t=np.array(["2017-01-01","2017-01-02","2017-02-01","2017-02-02"],dtype="datetime64[s]").astype(int)
    y=np.array([1,0,1,0]);b=np.zeros(4,bool)
    d=np.stack([b,y,y]).astype(bool)
    a,base=blocks(t,y,b,d)
    np.testing.assert_equal(a.sum(0),[0,.5,.5])
    signs=np.array([[1,-1],[-1,-1]])
    np.testing.assert_equal(signs@a,[[0,0,0],[0,-.5,-.5]])
def run(out):
    check();ref=Path("exotic498/a/private_predictions.npz")
    with np.load(ref,allow_pickle=False) as a:
        t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<tr.END
    pins={};arms=[];excluded={}
    for n in PANEL:
        d=Path(f"exotic{n:02}")
        f=next((x for x in (d/"private_predictions.npz",d/"a/private_predictions.npz") if x.is_file()),None)
        if f is None:excluded[n]="no archive";continue
        with np.load(f,allow_pickle=False) as a:
            if not all(k in a for k in ("t","y","prior","base","cross")):
                excluded[n]="noncanonical keys";continue
            if not all(np.array_equal(a[k],z) for k,z in (("t",t),("y",y),("prior",p),("base",q))):
                excluded[n]="different cohort or reference";continue
            v=a["cross"];assert v.shape==t.shape and np.isfinite(v).all()
        pins[n]=sha256(f.read_bytes()).hexdigest();arms.append(v>p)
    assert arms
    x=np.stack(arms);bs,base=blocks(t,y,q>p,x)
    actual=bs.sum(0);count=9999
    signs=np.random.default_rng(20261208).choice([-1.,1.],size=(count,bs.shape[0]))
    null=(signs@bs).max(1)
    peak=actual.max()
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=pins,excluded=excluded,n=len(t),months=bs.shape[0],
      cut=float(base.sum()),metrics={k:dict(delta=float(d),ba=float(base.sum()+d),months_positive=int((bs[:,i]>1e-14).sum()))
        for i,(k,d) in enumerate(zip(pins,actual))},
      observed_max=float(peak),null_max_q90_q95_q99=np.quantile(null,[.9,.95,.99]).tolist(),
      null_at_least_observed=int((null>=peak-1e-14).sum()),null_draws=count,
      unique_decision_vectors=int(np.unique(x,axis=0).shape[0]))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
