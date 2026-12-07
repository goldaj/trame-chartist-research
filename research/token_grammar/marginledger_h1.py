"""Decompose Brier changes into threshold flips and confidence-only changes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="28518c7102c943b37bf9a507da85d9fb94bb9cf6"
CANDIDATES=(437,438,440,442,443)
BANDS=(0.01,0.03)

def ledger(base,z,y,p):
    m=np.searchsorted(BANDS,abs(base-p),side="right")
    orig=base>p; new=z>p; flip=orig!=new; same=z==base
    assert not (flip&same).any()
    db=(z-y)**2-(base-y)**2
    total=0.; records={}
    weight=np.where(y,.5/max(y.sum(),1),.5/max((~y).sum(),1))
    for lab,use in (("flip",flip),("confidence",~flip&~same),("same",same)):
        records[lab]=[]
        for band in range(3):
            mask=use&(m==band); val=float(db[mask].sum()/len(y)); total+=val
            records[lab].append(dict(n=int(mask.sum()),brier_contribution=val,
                   repairs=int((mask&~(orig==y)&(new==y)).sum()),
                   harms=int((mask&(orig==y)&~(new==y)).sum()),
                   ba_contribution=float((weight[mask]*((new[mask]==y[mask]).astype(int)-(orig[mask]==y[mask]).astype(int))).sum())))
    np.testing.assert_allclose(total,db.mean(),atol=1e-14)
    conf=np.where(flip,base,z); decision=np.where(flip,z,base)
    np.testing.assert_equal(conf>p,orig);np.testing.assert_equal(decision>p,new)
    return records,conf,decision

def fitless(t,y,p,base,z):
    rec,conf,decision=ledger(base,z,y,p)
    _,idx=np.unique(tr.month(t),return_inverse=True)
    b=np.bincount(idx)
    draws=np.random.default_rng(20261207).integers(len(b),size=(2000,len(b)))
    def score(x):
        losses=(x-y)**2; diff=losses-(base-y)**2
        d=np.bincount(idx,weights=diff)
        ci=np.quantile(d[draws].sum(1)/b[draws].sum(1),[.025,.975])
        return dict(ba=float(tr.ba(tr.confusion(y,x,p).sum(0))),brier=float(losses.mean()),delta_brier=float(diff.mean()),
                    delta_brier_ci95=ci.tolist())
    return dict(records=rec,base=score(base),candidate=score(z),confidence_only=score(conf),flip_only=score(decision))

def check():
    y=np.array([True,False,True,False]);p=np.repeat(.5,4)
    a=np.array([.50,.6,.51,.5]);b=np.array([.51,.5,.56,.5])
    g,x,j=ledger(a,b,y,p)
    assert sum(i["repairs"] for i in g["flip"])==2 and sum(i["n"] for i in g["same"])==1
    assert x[0]==.5 and x[2]==.56 and j[2]==.51

def run(root):
    check();dt,ref=tr.hourly(root,54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    rows={}
    for i in CANDIDATES:
        f=root/f"exotic{i}/a/private_predictions.npz"
        with np.load(f) as a:
            for n,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_equal(a[n],v)
            rows[str(i)]=dict(source_sha256=sha256(f.read_bytes()).hexdigest(),
                               **fitless(t,y,p,q,a["cross"]))
    return dict(cycle="H1-444",analysis_only=True,protocol=PROTOCOL,reference_sha256=ref,
                implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),bands=BANDS,candidates=rows)

if __name__=="__main__":
    print(json.dumps(run(Path(".")),indent=2,sort_keys=True))
