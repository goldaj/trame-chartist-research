"""Decompose the frozen D1-1209 32-stage predictor by known calendar blocks."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.triscope import END
def run(path):
    d=np.load(path);t,y,p,q,z,s=[d[k] for k in ("t","y","prior","base","front_32_long","front_32_short")]
    assert len(t)==1826 and t.max()<END
    m=t.astype("datetime64[s]").astype("datetime64[M]");year=m.astype("datetime64[Y]")
    Q=q>p;Z=z>p;S=s>p
    def score(p,y):return float((p[y].mean()+1-p[~y].mean())/2.)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    win=(Q!=y)&(Z==y);loss=(Q==y)&(Z!=y)
    effect=w*(win.astype(int)-loss.astype(int))
    def row(k):return dict(n=int(k.sum()),baseline=score(Q[k],y[k]),boost=score(Z[k],y[k]),boost_short=score(S[k],y[k]),fixed_weight_delta=float(effect[k].sum()),repairs=int(win[k].sum()),new_errors=int(loss[k].sum()))
    unique=np.unique(m); mm=np.array([effect[m==k].sum() for k in unique])
    def remove(n):
        best=unique[np.argsort(-mm,kind="stable")[:n]]
        mask=~np.isin(m,best)
        return row(mask)
    y0=dict((str(k),row(year==k)) for k in np.unique(year))
    assert np.isclose(effect.sum(),score(Z,y)-score(Q,y))
    return dict(pooled=row(np.ones(len(t),bool)),by_year=y0,months=dict(pos=int((mm>1e-12).sum()),neg=int((mm< -1e-12).sum()),flat=int((abs(mm)<=1e-12).sum())),
        sensitivity_remove_top_one=remove(1),sensitivity_remove_top_three=remove(3),leave_one_year={str(k):row(year!=k) for k in np.unique(year)},
        model_weights_refit=False,prediction_sha256=sha256(Path(path).read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
