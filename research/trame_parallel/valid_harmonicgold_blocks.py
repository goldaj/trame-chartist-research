"""Sensitivity of the gold-path contrast to pre-fixed calendar blocks."""
from pathlib import Path
import numpy as np
import sys,json

def ba(pred,y):
    return float((pred[y==0].mean()+pred[y==1].mean())/2)

def run(path):
    ref=json.loads(path.with_name("metrics.json").read_text())["matched"]["scores"]
    with np.load(path) as a:
        t,y,prior=(a[k] for k in ("t","y","prior"))
        assert len(t)==358 and len(set(t.tolist()))==358 and t.min()>=1609459200 and t.max()<1640995200
        correct={k:(a[k]>prior)==y for k in ("base","cross","flip","line","shape","usd")}
        assert all(abs(ba(v,y)-ref[k]["ba"])<1e-12 for k,v in correct.items())
        subsets=(("cross","base"),("cross","flip"),("flip","base"))
        out={}
        for width in (7,14,30):
            clock=((t-1609459200)//86400)//width
            labels,ix=np.unique(clock,return_inverse=True)
            m=len(labels)
            draw=np.random.default_rng(20261210+width).integers(m,size=(2000,m))
            freq=np.stack([(draw==j).sum(1) for j in range(m)],axis=1)
            w=freq[:,ix]
            def score(v):
                s=[]
                for c in (0,1):
                    a=w[:,y==c]
                    dd=a.sum(1)
                    assert (dd>0).all()
                    s.append((a @ v[y==c].astype(int))/dd)
                return (s[0]+s[1])/2
            res={k:score(v) for k,v in correct.items()}
            out[width]=dict(blocks=m,paired={f"{k}-{b}":np.quantile(res[k]-res[b],[.025,.975]).tolist()
                for k,b in subsets})
        return out
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
