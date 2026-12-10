"""Audit predictions already frozen: no training or score recalibration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from research.trame_parallel.valid_affine_blocks import parts,ba
PINS={
 "H1-938":(43800,"6509d1a91ed4281ce6bfd7e3d3f3e172f338dc0eeffd0d618a5fea04b9652a96"),
 "H1-939":(43800,"77bdab40ad8a2737958f82dd8b9a8a724b1b2678a98c70ce806275bf9df686bb"),
 "D1-853":(1826,"803c7e79cfccbe935d66b1d0ad4c96ace10f44abc581e1aa06e88bec7e7cf146"),
 "D1-854":(1826,"ba55e91ff6ed5a1bd3b3e9edd342d168548c019b6207fd4df6e358b9c4f769d6"),
}
def auc(y,v):
    n=y.sum()
    return float((rankdata(v)[y].sum()-n*(n+1)/2)/(n*(len(y)-n)))

def proper(y,p):
    return (p-y)**2,-np.log2(np.clip(np.where(y,p,1-p),1e-6,1-1e-6))

def dev(t,y,prior,p,q):
    month,ix=np.unique(t.astype("datetime64[M]"),return_inverse=True)
    ct=np.bincount(ix);n=len(month)
    draw=np.random.default_rng(20261210).integers(n,size=(4096,n))
    a,b=proper(y,p);a0,b0=proper(y,q)
    def paired(d):
        sums=np.bincount(ix,d)
        means=sums[draw].sum(1)/ct[draw].sum(1)
        return dict(delta=float(d.mean()),ci95=np.quantile(means,[.025,.975]).tolist())
    k=(p>prior)!=(q>prior)
    return dict(BA=[float(ba(parts(y,v>prior).sum(0))) for v in (p,q)],AUC=[auc(y,v) for v in (p,q)],
                brier=paired(a-a0),logbits=paired(b-b0),changed=int(k.sum()),
                brier_contrib_changed=float(((a-a0)*k).mean()),brier_contrib_unchanged=float(((a-a0)*~k).mean()))

def main(files):
    y=np.array([0,1,1,0],bool);t=np.arange(4).astype("datetime64[s]")
    u=np.full(4,.25)
    z=dev(t,y,u,u,u)
    assert z["brier"]["ci95"]==z["logbits"]["ci95"]==[0.,0.] and z["AUC"]==[.5,.5]
    out={}
    for (name,(n,pin)),f in zip(PINS.items(),files,strict=True):
        assert sha256(f.read_bytes()).hexdigest()==pin
        with np.load(f,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.min()>=np.datetime64("2017-01-01") and t.max()<np.datetime64("2022-01-01")
            out[name]=dev(t,d["y"].astype(bool),d["prior"],d["cross"],d["base"])
            out[name]["pin"]=pin
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main(list(map(Path,sys.argv[1:])))
