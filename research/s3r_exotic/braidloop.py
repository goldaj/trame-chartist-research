"""BRAIDLOOP: matched synthetic world for causal nested closures."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic.dr8 import ba,confusion

PROTOCOL="0d7f2c0999cae74f3ca3c0f2e2c5a49cd224a4e0"
PAIR=np.array([[-2,2,-2,1,1,-1,-1,2],[-2,2,-1,-1,1,1,-2,2]])
SEEDS=range(20261206,20261211)


def tokens(values):
    out=[]
    stack=[]
    nested=0
    peak=0.
    for i,x in enumerate(values,1):
        peak=max(peak,abs(x))
        if x!=0.:
            if stack and stack[-1]*x<0. and abs(stack[-1]+x)<=1e-10*peak:
                nested+=len(stack)>=2
                stack.pop()
            else:
                stack.append(x)
        out.append(nested/i)
    return np.array(out)


def baseline(x):
    scale=np.abs(x).max(1)
    r=x/np.where(scale>0,scale,1.)[:,None]
    p=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    return np.round(np.c_[r.sum(1),np.abs(r).sum(1),p.min(1),p.max(1),p.sum(1),
                          r[:,0],r[:,-1],(r[:,1:]*r[:,:-1]<0.).sum(1),
                          (r[:,1:]*r[:,:-1]).sum(1)],12)


def check():
    np.testing.assert_array_equal(baseline(PAIR)[0],baseline(PAIR)[1])
    a,b=map(tokens,PAIR)
    np.testing.assert_array_equal([a[-1],b[-1]],[.25,.125])
    np.testing.assert_array_equal(a,tokens(-47*PAIR[0]))
    future=PAIR[0].copy()
    future[5:]=[1000,-100,2000]
    np.testing.assert_array_equal(a[:5],tokens(future)[:5])
    np.testing.assert_array_equal(a[:5],tokens(PAIR[0][:5]))


def worlds(seed):
    rng=np.random.default_rng(seed)
    scale=rng.lognormal(0.,.5,2000)*rng.choice([-1.,1.],2000)
    x=(scale[:,None,None]*PAIR[None,:,:]).reshape(4000,8)
    noise=rng.random(2000)<.15
    null=rng.random(2000)<.5
    return x,{"structured":np.c_[~noise,noise].ravel(),"null":np.c_[~null,null].ravel()}


def run(out):
    check()
    scores={}
    for seed in SEEDS:
        x,world=worlds(seed)
        a=baseline(x)
        np.testing.assert_array_equal(a[::2],a[1::2])
        inputs={"summary":a,"braidloop":np.c_[a,[tokens(z)[-1] for z in x]]}
        train=np.arange(len(x))<3000
        score=~train
        scores[str(seed)]={}
        for name,y in world.items():
            prior=float(y[train].mean())
            values={}
            for method,f in inputs.items():
                p=ridge(f[train],f[score],y[train])
                values[method]=dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),
                                    brier=float(np.mean((p-y[score])**2)))
            scores[str(seed)][name]=values
    success=all(v["structured"]["braidloop"]["ba"]>=.80 and .45<=v["null"]["braidloop"]["ba"]<=.55
                and all(.49<=v[w]["summary"]["ba"]<=.51 for w in v) for v in scores.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                numpy=np.__version__,matches_fixture_gate=success,scores=scores,
                cases_per_seed=dict(train=3000,score=1000),source="synthetic_only")
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
