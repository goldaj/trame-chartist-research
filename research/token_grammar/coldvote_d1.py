"""One fixed causal voting-cell selector, with a stale-vote negative control."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.commonmiss_d1 import ARMS,CANDIDATES
PROTOCOL="664c6eb0ff472754d5ae2f60f363d9442b7bde3c"
DAY=tr.DAY

def decision(y,b,allfit,eligible,ev,cells):
    p=b.copy()
    if allfit.sum()<90 or not ev.any(): return p
    f=y[allfit].mean()
    assert 0<f<1
    w=np.where(y,1/f,1/(1-f))
    for k in range(12):
        use=allfit&eligible&(cells==k)
        if use.sum()<20: continue
        rate=w[use&(y!=b)].sum()/w[use].sum()
        if rate>.55:
            f0=ev&eligible&(cells==k)
            p[f0]=~b[f0]
    return p

def read_all():
    refs={}
    pins={}
    obs=[]
    for i,ks in tuple(ARMS.items())+tuple((j,("cross",)) for j in CANDIDATES):
        p=Path(f"daily{i}/private_predictions.npz")
        pins[str(i)]=sha256(p.read_bytes()).hexdigest()
        with np.load(p,allow_pickle=False) as f:
            if not refs: refs.update({k:f[k] for k in ("t","y","prior","base")})
            for k,v in refs.items(): np.testing.assert_array_equal(v,f[k])
            obs.extend(f[k]>refs["prior"] for k in ks)
    return refs,np.array(obs),pins

def run(out):
    refs,x,pins=read_all()
    t,y,p,q=(refs[k] for k in ("t","y","prior","base"))
    assert len(t)==1826 and len(x)==12 and t.max()<tr.END
    b=q>p
    count=(x!=b[None,:]).sum(0)
    lag_t=t-14*DAY
    j=np.minimum(np.searchsorted(t,lag_t),len(t)-1)
    common=t[j]==lag_t
    lag=count[j]
    d=(np.abs(q-p)>.02).astype(int)*2+b.astype(int)
    cell=lambda z:np.select([z<=3,z<=6],[0,1],default=2)*4+d
    m=tr.month(t)
    pred=dict(base=b.copy(),majority=b^((count>=7)&common),cross=b.copy(),shift=b.copy())
    flip=count>0
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        tf=common&(t<now-20*DAY)
        ev=common&(m==k)
        for key,z in (("cross",count),("shift",lag)):
            e=flip&(z>0)
            a=decision(y,b,tf,e,ev,cell(z))
            alt=decision(np.where(ev,~y,y),b,tf,e,ev,cell(z))
            np.testing.assert_array_equal(a,alt)
            pred[key][ev]=a[ev]
    assert all(np.array_equal(v[~common],b[~common]) for v in pred.values())
    assert all(np.array_equal(v[~flip],b[~flip]) for v in pred.values())
    # For binary outputs, summary's Brier equals overall classification error; not calibrated probabilities.
    stats=summary(t,y,np.full(len(t),.5),{k:v.astype(float) for k,v in pred.items()})
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           inputs_sha256=pins,n_common=int(common.sum()),pooled=stats,
           changes={k:dict(fixed=int(((v==y)&(b!=y)).sum()),hurt=int(((v!=y)&(b==y)).sum())) for k,v in pred.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(dict(scores=stats["scores"],changes=r["changes"],contrasts=stats["paired_month"])))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.out)
