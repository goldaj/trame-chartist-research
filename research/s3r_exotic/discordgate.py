"""Inter-venue disagreements as a switch between two frozen H1 predictors."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.binance_full import MONTHS,load_month,time_month
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="2c2f0673f26f7870a9fe21d8a7d7726729217338"
ARMS=("cut","gate","venue_lag","self_lag","always")

def masks(t,bs,bn):
    idx=[t-i*H1 for i in range(1,5)]
    if not all(j in bs and j in bn for j in idx):
        return False,False,False,False
    a=np.array([bs[j] for j in idx]); b=np.array([bn[j] for j in idx])
    if not (np.isfinite(a).all() and np.isfinite(b).all() and (a>0).all() and (b>0).all()):
        return False,False,False,False
    sa=np.sign(a[:-1]-a[1:]); sb=np.sign(b[:-1]-b[1:])
    return True,sa[0]*sb[0]<0,sa[1]*sb[1]<0,sa[0]*sa[1]<0

def check():
    t=20*H1
    k=[t-i*H1 for i in range(1,5)]
    a=dict(zip(k,[11,10,9,8])); b=dict(zip(k,[8,9,8,7]))
    assert masks(t,a,b)==(True,True,False,False)
    b[t]=2e7
    a[t+H1]=1e8
    assert masks(t,a,b)==(True,True,False,False)
    b[k[0]]=b[k[1]]
    assert masks(t,a,b)==(True,False,False,False)
    del b[k[3]]
    assert masks(t,a,b)==(False,False,False,False)

def measurement(y,prior,q):
    bars={k:confusion(y,p,prior) for k,p in q.items()}
    return {k:dict(ba=float(ba(bars[k].sum(0))),
        brier=float(np.mean((p-y)**2))) for k,p in q.items()},bars

def run(root,data,private,out):
    check()
    assert sha256(files(data,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,price,_=read("H1",data)
    bs=dict(zip(ts+H1,price)); bn={}; src={}
    for m in MONTHS:
        tag,px=load_month(private,m,False)
        assert not bn.keys()&px.keys()
        src[m]=tag["sha256"]
        bn.update(px)
    x,h=record(root,54); z,hz=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(x[k],z[k])
    t,y,prior=(x[k] for k in ("t","y","prior"))
    assert len(t)==43800 and t.max()<time_month("2022-01")
    avail,g,lg,sg=np.array([masks(a-H1,bs,bn) for a in t],dtype=bool).T
    q0=x["cut"]
    both=(q0+z["min5"])*.5
    gates=(np.zeros(len(t),dtype=bool),g,lg,sg,avail)
    q={k:np.where(u,both,q0) for k,u in zip(ARMS,gates)}
    full,cs=measurement(y,prior,q)
    sub,_=measurement(y[avail],prior[avail],{k:v[avail] for k,v in q.items()})
    folds={}
    for yr in range(2017,2022):
        ix=(t>=time_month(f"{yr}-01"))&(t<time_month(f"{yr+1}-01"))
        folds[str(yr)]=measurement(y[ix],prior[ix],{k:v[ix] for k,v in q.items()})[0]
    m,mi=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(m),size=(2000,len(m)))
    boot={}
    for k,v in cs.items():
        b=np.array([v[mi==i].sum(0) for i in range(len(m))])
        boot[k]=ba(b[draws].sum(1))
    paired={}
    for k in set(ARMS)-{"gate"}:
        d=boot["gate"]-boot[k]
        paired[k]=dict(delta=full["gate"]["ba"]-full[k]["ba"],
            ci95=np.quantile(d,[.025,.975]).tolist(),lower_corrected=float(np.quantile(d,.05/4)),
            wins=sum(yv["gate"]["ba"]>yv[k]["ba"] for yv in folds.values()))
    proof=dict(t=t,y=y,prior=prior,eligibility=avail,**q)
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,upstream_content_sha256=[h,hz],source_sha256=SOURCE,
        binance_hashes=src,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        n=len(t),eligible=int(avail.sum()),trigger={k:int(u.sum()) for k,u in zip(ARMS,gates)},
        flip={k:int(np.count_nonzero((v>prior)!=(q0>prior))) for k,v in q.items()},
        pooled=full,eligible_only=sub,annual=folds,paired=paired,numpy=np.__version__,
        passes=all(v["wins"]>=4 and v["lower_corrected"]>0 for v in paired.values()),
        predictions_content_sha256=dig.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps({k:v for k,v in metrics.items() if k not in ("binance_hashes","annual")}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--private",type=Path,default=Path("crossvenue02"))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.data,a.private,a.out)
