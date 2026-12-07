"""Descriptive error-rescue bound, not a forecasting rule."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.weekhedge_h1 import PIN,F
from research.token_grammar import triscope as tr

PROTOCOL="ec1f0da34fc777de91853f594bea3ab7af42b6d6"

def audit(y,base,d):
    y=y.astype(bool); assert y.any() and (~y).any()
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    wrong=base!=y
    b=float(w[~wrong].sum())
    def diag(m):
        fix=m&wrong; harm=m&~wrong
        return dict(n=int(m.sum()),recoverable=int(fix.sum()),harm_if_always_flip=int(harm.sum()),
                    oracle_balanced_accuracy=b+float(w[fix].sum()),
                    flip_all_balanced_accuracy=b+float(w[fix].sum()-w[harm].sum()))
    cnt=(d!=base[:,None]).sum(1)
    out={k:diag(cnt>=k) for k in (1,2,3,4,7)}
    assert all(out[a]["oracle_balanced_accuracy"]>=out[b]["oracle_balanced_accuracy"]
               for a,b in zip(out,list(out)[1:]))
    return dict(base=b,by_threshold=out,by_family={name:diag(d[:,i]!=base) for i,name in enumerate(F)})

def check():
    y=np.array([1,0,0,0],bool)
    base=np.array([0,1,0,0],bool)
    x=np.broadcast_to(base[:,None],(4,7)).copy()
    x[0,0]=True
    x[1,2:4]=False
    x[2,:]=True
    a=audit(y,base,x)
    assert np.isclose(a["base"],1/3)
    assert np.isclose(a["by_threshold"][1]["oracle_balanced_accuracy"],1.)
    assert np.isclose(a["by_threshold"][2]["oracle_balanced_accuracy"],.5)
    assert a["by_threshold"][7]["oracle_balanced_accuracy"]==a["base"]
    assert np.isclose(a["by_threshold"][1]["flip_all_balanced_accuracy"],5/6)

def main(path):
    check(); assert sha256(path.read_bytes()).hexdigest()==PIN
    with np.load(path,allow_pickle=False) as dat:
        t,y,p,q=(dat[k] for k in ("t","y","prior","base"))
        d=np.column_stack([dat[k]>p for k in F])
    assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<tr.END
    print(json.dumps(dict(protocol=PROTOCOL,source_sha256=PIN,n=len(y),btc_fit=False,
                          **audit(y,q>p,d)),indent=2,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    main(p.parse_args().source)
