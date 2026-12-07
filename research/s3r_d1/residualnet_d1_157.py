"""RESIDUALNET: TWIN residuals with paired neural width x duration."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_d1.anchormark_d1 import record

from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_d1 import twin as base_twin

PROTOCOL="96b9574b01188225c05396ebb6289ca22e33adae"
PATTERN=((8,60),(8,240),(64,60),(64,240))
SEEDS=(20261206,20261207,20261208)


def normalize(a,b):
    mu=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    return (a-mu)/scale,(b-mu)/scale


def fit_linear(a,b,y):
    return b@np.linalg.solve(a.T@a/len(a)+.1*np.eye(a.shape[1]),a.T@y/len(a))


def model(a,b,y,w,steps,seed):
    rng=np.random.default_rng(seed)
    w0=rng.normal(0,1/np.sqrt(a.shape[1]),(a.shape[1],w))
    w1=rng.normal(0,.1/np.sqrt(w),w)
    b0=np.zeros(w); b1=0.
    for _ in range(steps):
        j=rng.integers(len(a),size=128)
        u=a[j]
        h=np.tanh(u@w0+b0)
        e=(h@w1+b1-y[j])/len(j)
        d=e[:,None]*w1*(1-h*h)
        w0-=.04*(u.T@d)
        w1-=.04*(h.T@e)
        b0-=.04*d.sum(0)
        b1-=.04*e.sum()
    return np.tanh(b@w0+b0)@w1+b1


def check():
    base_twin.check()
    u=np.random.default_rng(42).normal(size=(20,15))
    a,b=normalize(u[:16],u[16:])
    y=np.arange(20)*.02
    x=model(a,b,y[:16],8,5,SEEDS[0])
    y[16:]*=30
    np.testing.assert_array_equal(x,model(a,b,y[:16],8,5,SEEDS[0]))
    assert not np.array_equal(x,model(a,b,y[:16],8,20,SEEDS[0]))


def run(folder,root,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    ds,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(ds,vt)
    ix=cohort(ds)
    dates=ds[ix+1]
    bank=base_twin.encode(ds,paths,ix,volume)["additive"]
    f,pin=record(root,38)
    t,y,prior,q=(f[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<END
    m=(dates>=t[0])&(dates<=t[-1])
    np.testing.assert_array_equal(dates[m],t)
    np.testing.assert_array_equal(paths[ix[m]+1,-1]>paths[ix[m],-1],y)
    x=np.c_[bank[m],q-prior]
    outputs={"twin":q.copy(),"linear":q.copy()}
    names=[f"net_{w}_{steps}" for w,steps in PATTERN]
    for name in names:
        outputs[name]=q.copy()
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    for year in range(2017,2022):
        a=int(np.datetime64(str(year),"s").astype(int))
        train=t<a-20*DAY
        test=years==year
        folds[str(year)]={"train_n":int(train.sum()),"test_n":int(test.sum()) if train.sum()>=180 else 0}
        if train.sum()<180:
            continue
        a,b=normalize(x[train],x[test]); err=y[train]-q[train]
        outputs["linear"][test]=np.clip(q[test]+.5*fit_linear(a,b,err),0,1)
        for (w,steps),name in zip(PATTERN,names):
            r=np.mean([model(a,b,err,w,steps,s) for s in SEEDS],axis=0)
            outputs[name][test]=np.clip(q[test]+.5*r,0,1)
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
    v="net_64_240"
    for n in (k for k in outputs if k!=v):
        d=boot[v]-boot[n]
        paired[f"{v}-{n}"]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),
              lower=float(np.quantile(d,.05/5)),years_won=int((np.array(annual[v])>annual[n]).sum()))
    proof={"t":t,"y":y,"prior":prior,**outputs}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=pin,numpy=np.__version__,
        folds=folds,annual=annual,pooled=pooled,paired=paired,
        budget={name:dict(parameters=17*w+1,steps=steps,seeds=list(SEEDS),total_applied_updates=4*3*steps) for (w,steps),name in zip(PATTERN,names)},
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
