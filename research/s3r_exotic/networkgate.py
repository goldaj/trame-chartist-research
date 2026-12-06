"""NETWORKGATE: use delayed network activity as fixed H1 confidence context."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.binance_full import time_month
from research.s3r_d1.compass_d1 import DAY
from research.s3r_d1.blockclock import native,market,signature
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="990dcabaeb6df63c2f5d5f9b3f7c9f2ae9b50de3"
ARMS=("cut","gate","network_lag","market","always")

def masks(t,network,spot):
    d=t//DAY*DAY-3*DAY
    a,b,c=signature(d,network),signature(d-7*DAY,network),signature(d,spot)
    if any(v is None for v in (a,b,c)):
        return False,False,False,False
    return True,a[0]<0 and a[2]>0,b[0]<0 and b[2]>0,c[0]<0 and c[1]>0


def check():
    t=200*DAY
    b={t-j*DAY:np.array([2.,3.,5.]) for j in range(40)}
    a={k:v.copy() for k,v in b.items()}
    a[t-3*DAY]=np.array([1.,3.,6.])
    assert masks(t+H1,a,b)==(True,True,False,False)
    a[t-2*DAY]=np.array([1e10,1e20,1e8])
    assert masks(t+H1,a,b)==(True,True,False,False)
    a[t-3*DAY]=np.array([2.,3.,6.])
    assert masks(t+H1,a,b)==(True,False,False,False)
    del a[t-10*DAY]
    assert masks(t+H1,a,b)==(False,False,False,False)


def measurement(y,prior,q):
    bars={k:confusion(y,p,prior) for k,p in q.items()}
    return {k:dict(ba=float(ba(bars[k].sum(0))),
        brier=float(np.mean((p-y)**2))) for k,p in q.items()},bars

def run(root,data,private,out):
    check()
    assert sha256(files(data,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",data)
    bs=market(ts,p,v)
    src,network=native(private,False)
    x,h=record(root,54); z,hz=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(x[k],z[k])
    t,y,prior=(x[k] for k in ("t","y","prior"))
    assert len(t)==43800 and t.max()<time_month("2022-01")
    days=(t-H1)//DAY
    memo={a:masks(a*DAY,network,bs) for a in np.unique(days)}
    avail,g,lg,sg=np.array([memo[a] for a in days],dtype=bool).T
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
    trigger_days={k:int(len(np.unique(days[u]))) for k,u in zip(ARMS,gates)}
    proof=dict(t=t,y=y,prior=prior,eligibility=avail,**q)
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,upstream_content_sha256=[h,hz],source_sha256=SOURCE,
        network_snapshot=src,trigger_days=trigger_days,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        n=len(t),eligible=int(avail.sum()),trigger={k:int(u.sum()) for k,u in zip(ARMS,gates)},
        flip={k:int(np.count_nonzero((v>prior)!=(q0>prior))) for k,v in q.items()},
        pooled=full,eligible_only=sub,annual=folds,paired=paired,numpy=np.__version__,
        passes=all(v["wins"]>=4 and v["lower_corrected"]>0 for v in paired.values()),
        predictions_content_sha256=dig.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps({k:v for k,v in metrics.items() if k not in ("annual")}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--private",type=Path,default=Path("network_sources"))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.data,a.private,a.out)
