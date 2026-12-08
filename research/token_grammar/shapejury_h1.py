"""Fixed jury of three recent, out-of-fold shape alternatives."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="2b8b82c213ea180def862a935c38bb64502a4566"
CYCLES=(492,493,495)
def jury(t,p,q,x,use):
    d=x>p; b=q>p; allopp=(d!=b).all(0)
    avg=x.mean(0)
    prior=np.searchsorted(t,t-24*tr.H1)
    linked=(t[prior]==t-24*tr.H1)&use[prior]
    maj=d.sum(0)>=2
    delay=linked&allopp[prior]&(d[0,prior]==maj)&(maj!=b)&((avg>p)==maj)
    return dict(base=q,a_mean=np.where(use,avg,q),
        cross=np.where(use&allopp,avg,q),lagged=np.where(use&delay,avg,q)), allopp
def check():
    t=np.arange(100)*tr.H1;p=np.full(100,.5);q=np.full(100,.49)
    x=np.tile(q,(3,1));x[:,25]=.51;x[:2,26]=.55;x[0,50]=.56
    use=np.ones(100,bool);use[50]=False
    v,o=jury(t,p,q,x,use)
    assert v["cross"][25]>.5 and v["cross"][26]<.5 and v["a_mean"][26]>.5
    assert all(z[50]==q[50] for z in v.values())
    x[:,60:]=.78;w,a=jury(t,p,q,x,use)
    for k in v: np.testing.assert_equal(v[k][:60],w[k][:60])
def run(out):
    check();pins={};obs=[];mask=[]
    for n in CYCLES:
        f=Path(f"exotic{n}/a/private_predictions.npz");pins[n]=sha256(f.read_bytes()).hexdigest()
        with np.load(f,allow_pickle=False) as a:
            z=[a[k] for k in ("t","y","prior","base")]
            if n==CYCLES[0]:t,y,p,q=z
            else:
                for u,v in zip(z,(t,y,p,q)):np.testing.assert_equal(u,v)
            obs.append(a["cross"]);mask.append(a["adjustable"])
    assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<tr.END
    x=np.stack(obs);ok=np.logical_and.reduce(mask)
    pred,allopp=jury(t,p,q,x,ok);b=q>p
    counts={}
    for k,v in pred.items():
        d=v>p
        counts[k]=dict(repairs=int((~(b==y)&(d==y)).sum()),harms=int(((b==y)&~(d==y)).sum()))
        np.testing.assert_equal(v[~ok],q[~ok])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=pins,n=len(t),matched=int(ok.sum()),disagreement_any=int((ok&np.any((x>p)!=b,axis=0)).sum()),
      disagreement_unanimous=int((ok&allopp).sum()),counts=counts,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ok,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
