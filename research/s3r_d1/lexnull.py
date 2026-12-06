"""LEXNULL: discrete vocabulary learning on independent balanced labels."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np

PROTOCOL="abed673f1d3ea9b20f6df96ec8452354ae0336ed"
N=913
REPS=1000
SEED=20261206
SIZES=(4,32,128,512,1826)


def expected_hindsight(n,k):
    p=1./k
    atom=(1-p)**n
    f=atom
    tail=f*(1-f)
    for x in range(1,n):
        atom*=((n-x+1)/x)*(p/(1-p))
        f=min(1.,f+atom)
        tail+=f*(1-f)
    return .5+k*tail/(2*n)


def train(up,down):
    count=up+down
    p=np.divide(up,count,out=np.full(up.shape,.5),where=count>0)
    k=up.shape[1]
    parent=4*np.arange(k)//k
    indicators=parent[:,None]==np.arange(4)[None,:]
    prior=((up@indicators)+1.)/((count@indicators)+2.)
    s=(up+8.*prior[:,parent])/(count+8.)
    return p,s,count


def results(up,down,p):
    q=p>.5
    ba=(q*up+(~q)*down).sum(1)/(2*N)
    brier=((1.-p)**2*up+p**2*down).sum(1)/(2*N)
    return dict(ba_mean=float(ba.mean()),ba_quantiles=np.quantile(ba,[.025,.975]).tolist(),
                brier_mean=float(brier.mean()))


def check():
    np.testing.assert_allclose(expected_hindsight(1,2),.75)
    p,q,c=train(np.array([[2,0,0,0,0,0,0,0]]),np.zeros((1,8),dtype=int))
    np.testing.assert_array_equal(p[0,:3],[1.,.5,.5])
    np.testing.assert_array_equal(q[0,1:3],[.75,.5])
    np.testing.assert_array_equal(c[0,:3],[2,0,0])


def run(out):
    check()
    rng=np.random.default_rng(SEED)
    by={}
    for k in SIZES:
        f=np.full(k,1./k)
        a,b,u,d=(rng.multinomial(N,f,size=REPS) for _ in range(4))
        plain,smooth,c=train(a,b)
        safe,shrunk=results(u,d,plain),results(u,d,smooth)
        hindsight=results(u,d,(u>d).astype(float))["ba_mean"]
        exact=expected_hindsight(N,k)
        slices=(c==0,c==1,(c>=2)&(c<=4),c>=5)
        coverage={key:float((mask*(u+d)).sum()/(REPS*2*N))
                  for key,mask in zip(("0","1","2-4","5+"),slices)}
        by[str(k)]=dict(hindsight=hindsight,hindsight_exact=exact,train_frequency=safe,train_smoothed=shrunk,
                        test_occupancy_by_train_count=coverage,coverage_exact=1.-(1.-1./k)**(2*N),
                        qualified=abs(hindsight-exact)<=.0015 and
                                  all(.495<=v["ba_mean"]<=.505 for v in (safe,shrunk)))
    payload=dict(n_each_sample=2*N,replicates=REPS,seed=SEED,source="synthetic_only",
                 protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 numpy=np.__version__,scores=by,all_qualified=all(v["qualified"] for v in by.values()))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
