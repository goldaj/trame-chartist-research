"""H1-725: within-month discrimination of pre-2017 out-of-fold predictions."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
OOF="3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e"
PROTOCOL="9e63bed9a55fd550203a917e01c71d024c7ebbe0"
def auc(y,q):
    _,i=np.unique(q,return_inverse=True)
    pos=np.bincount(i,weights=y);neg=np.bincount(i,weights=~y)
    assert pos.sum()>0 and neg.sum()>0
    return float((pos*(np.cumsum(neg)-neg*.5)).sum()/(pos.sum()*neg.sum()))
def check():
    y=np.array([True,False,True,False]);q=np.array([1.,1.,2.,0.])
    assert auc(y,q)==.875 and auc(y,q+10)==.875
    assert auc(y,-q)==.125 and auc(y,np.zeros(4))==.5
def run(out):
    check();f=Path("exotic719/a/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==OOF
    with np.load(f,allow_pickle=False) as a:
        t,y=(a[k] for k in ("t_train","y_train"))
        s={k:a[k] for k in ("block","equal","prior_only","ranks","typed","volume")}
    assert len(t)==34320 and t.max()<int(np.datetime64("2017-01-01","s").astype("int64"))
    rng=np.random.default_rng(20261209);m=tr.month(t);mo=np.unique(m)
    ix=[np.flatnonzero(m==i) for i in mo];p=[rng.permutation(i) for i in ix]
    d={k:np.array([auc(y[i],v[i]) for i in ix]) for k,v in s.items()}
    w={k:np.array([auc(y[i],v[j]) for i,j in zip(ix,p)]) for k,v in s.items()}
    r=rng.integers(len(mo),size=(2000,len(mo)));diff=d["ranks"]-d["typed"]
    yr=mo.astype("datetime64[Y]")
    score={k:dict(month_mean=float(v.mean()),pooled=auc(y,s[k]),
       shuffled_month_mean=float(w[k].mean()),years={str(a):float(v[yr==a].mean()) for a in np.unique(yr)}) for k,v in d.items()}
    out.mkdir(parents=True,exist_ok=True)
    z=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive=OOF,months=len(mo),n=len(t),score=score,rank_typed_delta=float(diff.mean()),
      rank_typed_ci95=np.quantile(diff[r].mean(1),[.025,.975]).tolist(),rank_typed_wins=int((diff>0).sum()))
    (out/"metrics.json").write_text(json.dumps(z,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
