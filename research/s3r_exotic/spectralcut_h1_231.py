"""SPECTRALCUT: random nonlinear features compared to matched capacity."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record

from research.s3r_exotic.parallax_h1_207 import encode

PROTOCOL="867528b5f2d6396add3ccb05bccf7d2e134de243"
BUDGET=(16,128)


def project(a,b):
    mu=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    x,z=(a-mu)/scale,(b-mu)/scale
    rng=np.random.default_rng(20261206)
    w=rng.normal(0,1/np.sqrt(17),(17,128))
    phase=rng.uniform(0,2*np.pi,128)
    return (x,z),(x@w,z@w),phase


def lift(base,projected,phase,n,w):
    p=projected[:,:w]
    q=np.cos(p+phase[:w]) if n=="with" else np.tanh(p) if n=="tanh" else p
    return np.c_[base,q]


def fit(a,b,y):
    mu=a.mean(0)
    sd=np.maximum(1.,a.std(0))
    x,z=(a-mu)/sd,(b-mu)/sd
    w=np.linalg.solve(x.T@x/len(x)+.1*np.eye(x.shape[1]),x.T@y/len(x))
    return z@w


def check():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    orig=t[70:71]
    q,ok=encode(orig,t,p)
    assert ok.all()
    p[71:]*=30.
    k,n=encode(orig,t,p*17)
    assert n.all()
    np.testing.assert_array_equal(q,k)
    x=np.arange(170).reshape(10,17)*.01
    (a,b),(m,z),s=project(x[:8],x[8:])
    for name in ("with","linear","tanh"):
        xx=lift(a,m,s,name,16)
        np.testing.assert_array_equal(xx,lift(a,m,s,name,128)[:,:33])
    y=np.arange(10)*.02
    u=fit(a,b,y[:8]); y[8:]*=100
    np.testing.assert_array_equal(u,fit(a,b,y[:8]))


def run(folder,root,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder); closed=ts+H1
    f,pin=record(root,54)
    t,y,prior,q=(f[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<END
    x,ok=encode(t-H1,closed,p)
    x=np.c_[x,q-prior]
    outputs={"cut":q.copy()}
    names=("with","linear","tanh")
    for w in BUDGET:
        outputs.update({f"{name}_{w}":q.copy() for name in names})
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    for year in range(2017,2022):
        a=int(np.datetime64(str(year),"s").astype(int))
        train=ok&(t<a-20*H1)
        test=ok&(years==year)
        folds[str(year)]={"train_n":int(train.sum()),"test_n":int(test.sum()) if train.sum()>=720 else 0}
        if train.sum()<720:
            continue
        (a,b),(c,d),phase=project(x[train],x[test])
        for w in BUDGET:
            for n in names:
                r=fit(lift(a,c,phase,n,w),lift(b,d,phase,n,w),y[train]-q[train])
                outputs[f"{n}_{w}"][test]=np.clip(q[test]+.5*r,0,1)
    assert folds["2017"]["test_n"]==0 and folds["2018"]["test_n"]>0
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    boot={}; pooled={}; annual={}
    for n,v in outputs.items():
        co=confusion(y,v,prior)
        blocks=np.array([co[inv==i].sum(0) for i in range(len(months))])
        boot[n]=ba(blocks[draws].sum(1))
        ch=(v>prior)!=(q>prior)
        pooled[n]=dict(ba=float(ba(co.sum(0))),brier=float(np.mean((v-y)**2)),
            changes=int(ch.sum()),mass=float(.5*(ch[y].mean()+ch[~y].mean())))
        annual[n]=[float(ba(co[years==year].sum(0))) for year in range(2017,2022)]
    paired={}
    for w in BUDGET:
        v=f"with_{w}"
        for n in ("cut",f"linear_{w}",f"tanh_{w}"):
            d=boot[v]-boot[n]
            paired[f"{v}-{n}"]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),
              lower=float(np.quantile(d,.05/6)),years_won=int((np.array(annual[v])>annual[n]).sum()))
    proof={"t":t,"y":y,"prior":prior,**outputs}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=pin,numpy=np.__version__,
        folds=folds,annual=annual,pooled=pooled,paired=paired,
        budget={k:dict(parameters=17+k,frozen_coefficients=18*k,closed_form=True) for k in BUDGET},
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps({"pooled":pooled,"paired":paired,"folds":folds},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
