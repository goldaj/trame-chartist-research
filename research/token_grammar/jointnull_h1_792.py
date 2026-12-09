"""H1-792: joint centered block sign-flip reference for a fixed archive window."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="f5b4b3197244dbedc4dd813e5e7531373c9c4324"
REQUIRED=("t","y","prior","base","cross")
N=10000
def blocks(t,m,g,full):
    _,ix=np.unique(t,return_inverse=True)
    b=np.array([g[ix==i].sum(0) for i in range(ix.max()+1)])
    w=np.bincount(ix,weights=m)
    centered=b-w[:,None]*full
    np.testing.assert_allclose(centered.sum(0),0,atol=1e-12)
    return centered
def simulate(x,obs,indep=False):
    rng=np.random.default_rng(20261209)
    a=rng.integers(0,2,size=(N,x.shape[0],x.shape[1] if indep else 1),dtype=np.int8)*2-1
    v=(a*x).sum(1)
    z=v.max(1)
    return z, dict(max_q95=float(np.quantile(z,.95)),simulated_p=float((1+np.sum(z>=obs))/(N+1)),
        expected_positive=float((v>0).sum(1).mean()),count_blocks=x.shape[0])
def check():
    x=np.arange(4).reshape(-1,1)*.0001
    a,_=simulate(x,0.)
    b,_=simulate(np.repeat(x,5,axis=1),0.)
    np.testing.assert_equal(a,b)
def run(out):
    check();keys={}; excluded={};ids=[];s=[]
    ref=Path("exotic791/a/private_predictions.npz")
    with np.load(ref) as f:t,y,p,q=[f[k] for k in REQUIRED[:-1]]
    assert len(t)==43800 and t.max()<tr.END and len(np.unique(t))==len(t)
    y=y.astype(bool);b=(q>p)==y
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())
    for i in range(773,792):
        f=Path(f"exotic{i}/a/private_predictions.npz")
        if not f.exists():excluded[i]="no_local_archive";continue
        with np.load(f) as z:
            if not all(k in z.files for k in REQUIRED):excluded[i]="missing_fields";continue
            if not np.array_equal(z["t"],t):excluded[i]="different_origins";continue
            if not all(np.array_equal(z[k],v) for k,v in zip(REQUIRED[1:-1],(y,p,q))):
                excluded[i]="different_target_threshold_or_reference";continue
            w=z["cross"]
            if w.shape!=t.shape or not np.isfinite(w).all() or w.min()<0 or w.max()>1:
                excluded[i]="unusable_probability_shape";continue
        keys[i]=sha256(f.read_bytes()).hexdigest();ids.append(i)
        a=(w>p)==y
        s.append((a.astype(float)-b)*weights)
    assert len(s)>1
    g=np.array(s).T
    full=g.sum(0)
    base=float(weights@b)
    month=tr.month(t);quarter=(month.astype(int)//3)
    mb=blocks(month,weights,g,full); qb=blocks(quarter,weights,g,full)
    z,stats=simulate(mb,full.max());_,stress=simulate(qb,full.max());_,indep=simulate(mb,full.max(),True)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      base_ba=base,best_gain=float(full.max()),positive=int((full>0).sum()),cohort=len(t),
      deltas=dict(zip(ids,full.tolist())),eligible_archives=keys,excluded=excluded,
      monthly_joint=stats,quarterly_joint=stress,monthly_independent=indep)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
