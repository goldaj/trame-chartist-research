from pathlib import Path
from hashlib import sha256
import sys,json,math
import numpy as np
DAY=86400
def stamp(y):return int(np.datetime64(f"{y}-01-01","s").astype(int))
def read(p,pin):
    p=Path(p);assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as q:return dict(q)
def score(v):
    assert np.all(v[...,-2:]>0)
    return (v[...,:2]/v[...,-2:]).mean(-1)
def var(c,n):
    r=c/n
    return float((r*(1-r)/n).sum()/4)
assert abs(var(np.array([1.,2.]),np.array([2.,4.]))-(.25/2+.25/4)/4)<1e-14
def subsample(c,by_year,seed):
    rng=np.random.default_rng(seed)
    B=c.shape[1];N=c.shape[0]
    R=[]
    for _ in range(32):
        if by_year:
            v=sum(z[rng.integers(B,size=(128,B))].sum(1) for z in c)
        else:
            c0=c.reshape(-1,4)
            v=c0[rng.integers(N*B,size=(128,N*B))].sum(1)
        R.append(score(v))
    return np.concatenate(R)
def run(a,h,key):
    t=a["t"];o=t-h;y=a["y"];u=a[key]>a["prior"];hit=u==y
    assert np.all(t%h==0) and np.all(np.diff(t)>0) and max(t)<stamp(2022)
    ys=[(o>=stamp(k))&(o<stamp(k)+364*DAY) for k in range(2017,2022)]
    pool=np.logical_or.reduce(ys)
    n=int(pool.sum())
    counts=np.array([sum(pool&(y==k)) for k in [False,True]])
    correct=np.array([sum(pool&(y==k)&hit) for k in [False,True]])
    base=score(np.r_[correct,counts])
    i_var=var(correct,counts)
    for k in [False,True]:
        assert abs(np.var(hit[pool&(y==k)])-np.mean(hit[pool&(y==k)])*(1-np.mean(hit[pool&(y==k)])))<1e-14
    out=dict(n=n,ba=float(base),iid_se_pp=100*math.sqrt(i_var),block={})
    for d in (1,7,28):
        z=[]
        for k,m in zip(range(2017,2022),ys):
            b=(o[m]-stamp(k))//(d*DAY)
            Y=y[m];q=hit[m]
            f=[np.bincount(b,weights=w,minlength=364//d) for w in (q&~Y,q&Y,~Y,Y)]
            z.append(np.stack(f,axis=1))
        C=np.stack(z)
        assert np.all(C[:,:,2:].sum(2)>0)
        np.testing.assert_equal(C.sum((0,1)),np.r_[correct,counts])
        stats={}
        for nm, flag in [('year_strata',True),('pool',False)]:
            s=subsample(C,flag,20261215)
            vv=float(np.var(s,ddof=1))
            R=vv/i_var
            candidates=math.ceil(3687*max(1,R))
            stats[nm]=dict(se_pp=100*math.sqrt(vv),inflation=R,n_eff=n/R,
                    illustrative_n62=candidates,illustrative_days62=candidates*h/DAY)
        out['block'][d]=stats
    return out
a=read(sys.argv[1],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[2],"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
print(json.dumps(dict(H1=run(a,3600,"cut"),D1=run(b,DAY,"additive")),indent=2))
