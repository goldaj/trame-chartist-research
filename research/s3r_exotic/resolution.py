"""RESOLUTION: design sensitivity conditional on paired historical discordance."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import SOURCE,month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="754adf7376b737da42cf582049042db6a36528cc"
ARMS={167:("accelerando","cut"),168:("thinwick","cut"),169:("inlay","ridge")}
SIZES=(24,60,120,240)
EFFECTS=(0.,.005,.01,.02)


def describe(z):
    z=z-z.mean()
    limits={"single":float(np.quantile(z,.95)),"three":float(np.quantile(z,1-.05/3))}
    def metrics(critical):
        return dict(critical=critical,mde80=max(0.,critical-float(np.quantile(z,.20))),
                    power={str(d):float(np.mean(z+d>critical)) for d in EFFECTS})
    return dict(sd=float(z.std()),**{k:metrics(v) for k,v in limits.items()})


def paired(a,b,idx):
    return ba(b[idx].sum(1))-ba(a[idx].sum(1))


def check():
    z=np.tile([8,15,7,10],(5,1))
    idx=np.array([[0,1],[3,4]])
    d=paired(z,z,idx)
    np.testing.assert_array_equal(d,0.)
    assert describe(d)["single"]["mde80"]==0.
    q=describe(np.linspace(-.2,.2,501))["three"]["power"]
    assert np.all(np.diff(list(q.values()))>=0)


def run(root,out):
    check()
    r,h=record(root,54)
    t,y,prior,base=(r[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<int(np.datetime64("2022","s").astype(int))
    mons,inv=np.unique(month(t),return_inverse=True)
    assert len(mons)==60
    def block(p):
        c=confusion(y,p,prior)
        m=np.array([c[inv==i].sum(0) for i in range(len(mons))])
        assert (m[:,(1,3)]>0).all()
        return m
    rng=np.random.default_rng(20261206)
    draws={n:rng.integers(len(mons),size=(20000,n)) for n in SIZES}
    a=block(base)
    meta={}
    for cycle,(key,base_key) in ARMS.items():
        v,src=record(root,cycle)
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(v[k],r[k])
        np.testing.assert_array_equal(v[base_key],base)
        p=v[key]
        b=block(p)
        changed=(p>prior)!=(base>prior)
        limit=.5*(changed[y].mean()+changed[~y].mean())
        meta[key]=dict(cycle=cycle,input_sha256=src,
                      flips=int(np.count_nonzero(changed)),absolute_delta_bound=float(limit),
                      observed_delta=float(ba(b.sum(0))-ba(a.sum(0))),
                      sizes={str(n):describe(paired(a,b,idx)) for n,idx in draws.items()})
    out.mkdir(parents=True,exist_ok=True)
    doc=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             source_sha256=SOURCE,baseline_sha256=h,months=len(mons),numpy=np.__version__,matches=meta)
    (out/"metrics.json").write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")
    for k,m in meta.items():
        print(k,m["flips"],{n:round(v["three"]["mde80"]*100,3) for n,v in m["sizes"].items()},
              m["sizes"]["60"]["three"]["power"])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.out)
