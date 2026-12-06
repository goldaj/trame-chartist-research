"""RESOLUTION: design sensitivity conditional on paired historical discordance."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import SOURCE,month,confusion,ba
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="2d90184200f33fce4b526b8c8eeaf4e9dbe36b04"
ARMS={91:"bifurcate",92:"rankharp",93:"jigsaw"}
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
    r,h=record(root,38)
    t,y,prior,base=(r[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<int(np.datetime64("2022","s").astype(int))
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
    for cycle,key in ARMS.items():
        v,src=record(root,cycle)
        for k in ("t","y","prior","additive"):
            np.testing.assert_array_equal(v[k],r[k])
        p=v[key]
        b=block(p)
        meta[key]=dict(cycle=cycle,input_sha256=src,
                      flips=int(np.count_nonzero((p>prior)!=(base>prior))),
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
