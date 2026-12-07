"""PARALLAX: auxiliary horizon versus no or dummy auxiliary supervision."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record

PROTOCOL="94af4f1039cbec4217e07628041ff6d2feeda060"
BUDGET={24:60,96:180}

def encode(origin,t,p):
    ticks=origin[:,None]-np.arange(16,-1,-1)*H1
    i=np.minimum(np.searchsorted(t,ticks),len(t)-1)
    available=(t[i]==ticks).all(1)&(p[i]>0.).all(1)
    l=np.log(p[i])
    return np.clip(100*np.round(np.diff(l,axis=1),12),-3.,3.),available

def future(origin,t,p):
    want=origin+3*H1
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    j=np.minimum(np.searchsorted(t,origin),len(t)-1)
    ok=(t[i]==want)&(t[j]==origin)&(want<END)
    return (p[i]>p[j]).astype(float)-.5,ok

def model(a,b,main,aux,width,steps,weight):
    rng=np.random.default_rng(20261206)
    mean=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    x=(a-mean)/scale; z=(b-mean)/scale
    w0=rng.normal(0,1/np.sqrt(a.shape[1]),size=(a.shape[1],width))
    w1=rng.normal(0,.1/np.sqrt(width),size=(width,2))
    b0=np.zeros(width); b1=np.zeros(2)
    y=np.c_[main,aux]
    loss=np.array([1.,weight])
    for _ in range(steps):
        j=rng.integers(len(a),size=128)
        u=x[j]
        h=np.tanh(u@w0+b0)
        e=(h@w1+b1-y[j])*loss/len(j)
        d=(e@w1.T)*(1-h*h)
        w0-=.04*(u.T@d)
        w1-=.04*(h.T@e)
        b0-=.04*d.sum(0)
        b1-=.04*e.sum(0)
    return (np.tanh(z@w0+b0)@w1+b1)[:,0]

def check():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    orig=t[70:71]
    q,ok=encode(orig,t,p)
    assert ok.all() and q.shape==(1,16) and future(orig,t,p)[1].all()
    p[71:]*=30.
    k,n=encode(orig,t,p*17)
    assert n.all()
    np.testing.assert_array_equal(q,k)
    keep=t!=t[54]
    assert not encode(orig,t[keep],p[keep])[1].any()
    x=np.arange(40).reshape(10,4)*.1
    y=np.arange(10)*.02
    a=model(x[:8],x[8:],y[:8],y[:8],6,3,0.)
    b=model(x[:8],x[8:],y[:8],-y[:8],6,3,0.)
    np.testing.assert_array_equal(a,b)

def run(folder,root,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder); closed=ts+H1
    f,pin=record(root,54)
    t,y,prior,q=(f[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<END
    origin=t-H1
    x,ok=encode(origin,closed,p)
    x=np.c_[x,q-prior]
    aux,known=future(origin,closed,p)
    outputs={"cut":q.copy()}
    names=("with","independent","rotated")
    for w in BUDGET:
        outputs.update({f"{name}_{w}":q.copy() for name in names})
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    for year in range(2017,2022):
        a=int(np.datetime64(str(year),"s").astype(int))
        train=ok&known&(origin+3*H1<a-20*H1)
        test=ok&(years==year)
        folds[str(year)]={"train_n":int(train.sum()),"test_n":int(test.sum()) if train.sum()>=720 else 0}
        if train.sum()<720:
            continue
        for w,steps in BUDGET.items():
            for n in names:
                b=aux[train]
                if n=="rotated":
                    b=np.roll(b,137)
                r=model(x[train],x[test],y[train]-q[train],b,w,steps,0. if n=="independent" else .25)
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
        for n in ("cut",f"independent_{w}",f"rotated_{w}"):
            d=boot[v]-boot[n]
            paired[f"{v}-{n}"]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),
              lower=float(np.quantile(d,.05/6)),years_won=int((np.array(annual[v])>annual[n]).sum()))
    proof={"t":t,"y":y,"prior":prior,**outputs}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=pin,numpy=np.__version__,
        folds=folds,annual=annual,pooled=pooled,paired=paired,
        budget={k:dict(parameters=20*k+2,steps=v) for k,v in BUDGET.items()},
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
