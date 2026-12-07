"""Upper bound for choosing among five already sealed H1 candidates."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

PROTOCOL="1385848714b8874f99a58bdee10ea91e9d0424b4"
ARMS={327:("concat","cross"),330:("cross",),332:("cross",),336:("cross",)}

def metric(y,b,x):
    flip=(x!=b[None,:]).any(0)
    agree=(x!=b[None,:]).all(0)
    fix=flip&(y!=b)
    win=np.where(fix,y,b)
    vote=np.where(agree,~b,b)
    p=lambda q: float(tr.ba(tr.confusion(y,q,.5).sum(0)))
    return dict(n=len(y),any_disagreement=int(flip.sum()),unanimous_disagreement=int(agree.sum()),
                fixable_up=int((fix&y).sum()),fixable_down=int((fix&~y).sum()),
                base=p(b),oracle=p(win),unanimous=p(vote),both_labels=bool(y.any() and (~y).any()))

def check():
    y=np.array([1,1,0,0],bool)
    b=np.array([1,0,1,0],bool)
    x=np.array([[0,1,0,0],[1,1,1,1]],bool)
    m=metric(y,b,x)
    assert m["base"]==.5 and m["oracle"]==1 and m["unanimous"]==.75 and m["any_disagreement"]==4

def run(root,out):
    check()
    seq=[]
    pins={}
    s={}
    for i,ks in ARMS.items():
        p=root/f"exotic{i}/private_predictions.npz"
        pins[f"H1-{i}"]=sha256(p.read_bytes()).hexdigest()
        with np.load(p,allow_pickle=False) as f:
            if not s: s={k:f[k] for k in ("t","y","prior","base")}
            for k,v in s.items(): np.testing.assert_array_equal(v,f[k])
            seq.extend(f[k]>s["prior"] for k in ks)
    x=np.array(seq)
    t,y,p,b=(s[k] for k in ("t","y","prior","base"))
    assert len(t)==43800 and t.max()<tr.END
    b=b>p
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    gl=metric(y,b,x)
    rec=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             prior_files_sha256=pins,arms={str(k):v for k,v in ARMS.items()},overall=gl,
             annual={int(k):metric(y[year==k],b[year==k],x[:,year==k]) for k in np.unique(year)},trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(rec,sort_keys=True,indent=2)+"\n")
    print(json.dumps(rec["overall"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(Path("."),a.out)
