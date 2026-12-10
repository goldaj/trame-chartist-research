"""Historical dispersion as a scenario for planning an independent experiment."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.valid_affine_blocks import parts,ba

PINS=("77bdab40ad8a2737958f82dd8b9a8a724b1b2678a98c70ce806275bf9df686bb","ba55e91ff6ed5a1bd3b3e9edd342d168548c019b6207fd4df6e358b9c4f769d6")

def draws(a,m,L,k=4096):
    n=len(a)
    s=np.random.default_rng(202612100+m*10+L).integers(n,size=(k,m//L))
    w=((s[:,:,None]+np.arange(L))%n).reshape(k,m)
    return ba(a[w].sum(1))

def calc(a,m,L):
    z=draws(a,m,L);z-=z.mean()
    q05,q20=np.quantile(z,[.05,.20])
    return {"lower_margin_pp":float(-100*q05),"observed_min_if_transports":float(.6-q05),
            "true_target_at_80pct_if_transports":float(.6-q05-q20)}

def evaluate(p,no,pin):
    assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p,allow_pickle=False) as d:
        t=d["t"].astype("datetime64[s]")
        assert len(t)==no and (t[1:]>t[:-1]).all() and t.min()>=np.datetime64("2017-01-01") and t.max()<np.datetime64("2022-01-01")
        a=parts(d["y"].astype(bool),d["base"]>d["prior"])
    m,keys=np.unique(t.astype("datetime64[M]"),return_inverse=True)
    assert len(m)==60 and (np.diff(m).astype(int)==1).all()
    g=np.stack([a[keys==k].sum(0) for k in range(60)])
    return {"archive_sha256":pin,"baseline":float(ba(g.sum(0))),"rows":no,
            "grid":{m:{L:calc(g,m,L) for L in (1,3,6)} for m in (6,12,24,60)}}

def run(a,b):
    g=np.repeat([[3,5,8,7]],60,axis=0)
    for m in (6,12,24,60):
        for l in (1,3,6):assert abs(calc(g,m,l)["lower_margin_pp"])<1e-12
    print(json.dumps({"H1":evaluate(a,43800,PINS[0]),"D1":evaluate(b,1826,PINS[1]),
                      "code_sha256":sha256(Path(__file__).read_bytes()).hexdigest()},sort_keys=True,indent=2))
if __name__=="__main__":run(*map(Path,sys.argv[1:]))
