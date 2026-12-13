from fractions import Fraction as F
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, sys
import numpy as np

def utc(s):
    return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())

def run(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == "2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(path,allow_pickle=False) as d:
        t,y,p,q=(d[k] for k in ("t","y","additive","prior"))
    assert np.array_equal(t,np.arange(utc("2017-01-01"),utc("2022-01-01"),86400))
    assert y.shape == p.shape == q.shape == t.shape and set(y)=={0,1} and np.isfinite(p).all()
    err=(p>=q)!=y
    n=[int(sum(y==c)) for c in (0,1)]
    e=[int(sum(err & (y==c))) for c in (0,1)]
    w=sorted([F(1,2*k) for k,ne in zip(n,e) for _ in range(ne)],reverse=True)
    ref=1-sum(w)
    assert round(float(ref)*100,3)==54.521 and ref+sum(w)==1
    curve=[ref]
    for v in w: curve.append(curve[-1]+v)
    assert curve==sorted(curve)
    print(json.dumps(dict(n=n,e=e,twin=float(ref),oracle14=float(curve[14]),oracle144=float(curve[144]),min60=next(i for i,v in enumerate(curve) if v>=F(3,5))),sort_keys=True))

if __name__=="__main__": run(Path(sys.argv[1]))
