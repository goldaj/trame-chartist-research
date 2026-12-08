from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
IDS=[560,561,562,563,564,565,567,569,570,571]
PROTOCOL="0586b2a003303029467d7102fe0e104064443b02"
def bits(p,y):
    p=np.clip(p,1e-6,1-1e-6)
    return -np.log2(np.where(y,p,1-p))
def scores(p,q,y,prior,m,draw):
    lc=bits(q,y)-bits(p,y)
    delta=(q-y)**2-(p-y)**2
    flip=(p>prior)!=(q>prior)
    def interval(x):
        a=np.bincount(m,weights=x)
        n=np.bincount(m)
        z=a[draw].sum(1)/n[draw].sum(1)
        return np.quantile(z,[.025,.975]).tolist()
    return dict(bits_gain=float(lc.mean()),bits_ci95=interval(lc),brier_gain=float(delta.mean()),brier_ci95=interval(delta),
                flips=int(flip.sum()),repairs=int((flip&((p>prior)==y)).sum()),
                bit_gain_changed=float((lc*flip).mean()),bit_gain_unchanged=float((lc*~flip).mean()))
def run(out):
    x=bits(np.array([.6]),np.array([1]))-bits(np.array([.7]),np.array([1]))
    assert x[0]>0
    base=None;result={}
    for n in IDS:
        path=Path(f"exotic{n}/a/private_predictions.npz")
        with np.load(path) as a:
            key=tuple(a[k] for k in ("t","y","prior","base"))
            t,y,prior,q=key
            assert len(t)==43800 and int(t.max())<tr.END
            if base is None:
                base=key
                _,m=np.unique(tr.month(t),return_inverse=True)
                rng=np.random.default_rng(20261208)
                draw=rng.integers(0,m.max()+1,(2000,m.max()+1))
            else: np.testing.assert_equal(key,base)
            p=a["cross"]; w=a["rotate"]
            assert np.isfinite(p).all() and np.isfinite(w).all()
            assert np.array_equal(p[~a["adjustable"]],q[~a["adjustable"]])
            result[str(n)]=dict(npz_sha256=sha256(path.read_bytes()).hexdigest(),
                                vs_cut=scores(p,q,y,prior,m,draw),vs_rotate=scores(p,w,y,prior,m,draw))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),arms=result),sort_keys=True,indent=2)+"\n")
    for n,row in result.items():
        print(n,{k:row[k] for k in ("vs_cut","vs_rotate")})
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
