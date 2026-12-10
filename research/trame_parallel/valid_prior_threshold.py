"""Different decision thresholds, same frozen probabilities."""
import json
import sys
import numpy as np

def audit(path,n):
    z=np.load(path)
    t,y,p,q,a=(z[k] for k in ("t","y","prior","base","cross"))
    assert len(t)==len(np.unique(t))==n and str(t[-1].astype("datetime64[s]"))<"2022"
    assert y.dtype==bool
    ref=q>p
    def score(v,h):
        c=v>h
        sens=c[y].mean();spec=(~c[~y]).mean()
        return dict(ba=float((sens+spec)/2),accuracy=float((c==y).mean()),
                    predicted_up=float(c.mean()),against_protocol_ref=int((c!=ref).sum()),
                    against_own_threshold=int((c!=(v>p)).sum()))
    return dict(n=n,prior_quantiles=np.quantile(p,[0,.5,1.]).tolist(),proper=score(q,p),
                fixed=score(q,.5),candidate_proper=score(a,p),candidate_fixed=score(a,.5))

if __name__=="__main__":
    a,b=sys.argv[1:]
    print(json.dumps({"H1":audit(a,43800),"D1":audit(b,1826)},sort_keys=True,indent=2))
