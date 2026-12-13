import csv,gzip,sys,json,hashlib
from datetime import datetime
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import brentq
D=86400
def dig(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def decode(x):
    first=0;direction=0
    for i,r in enumerate(x):
        if not direction and abs(r)>=.005: first=i;direction=int(np.sign(r))
        elif direction and abs(r)<=.001:return direction/(1+i-first),direction
    return 0.,direction
assert decode([.007,.002,.001])==(1/3,1)
assert decode([.007,-.002,-.006])==(0,1)
assert decode([0,-.005,0])==(-.5,-1)
def ba(c,y):
    return 50*(c[y].mean(axis=0)+c[~y].mean(axis=0))
def run(src,ref):
    assert dig(src)=='9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8'
    assert dig(ref)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    A={};prev=0
    with gzip.open(src,'rt') as f:
        for r in csv.DictReader(f):
            k=r['datetime_utc']
            if k>='2022':break
            t=int(datetime.fromisoformat(k).timestamp())
            assert t>prev and t%3600==0
            prev=t; A[t]=(float(r['open']),float(r['close']))
    with np.load(ref) as f:t,y,p,base=[f[k] for k in ('t','y','prior','additive')]
    assert t.max()<1640995200 and np.all(t%D==0)
    cases=[]
    for q,Y,P,B in zip(t,y,p,base):
        o=int(q)-D
        xs=[A.get(i) for i in range(o-D,o,3600)]
        assert all(w is not None for w in xs) and q-3600 in A
        close=xs[-1][1]; opening=xs[0][0]
        assert bool(Y)==(A[q-3600][1]>close)
        ret=np.log(np.asarray([x[1] for x in xs])/opening)
        real,first=decode(ret[:-1]);rev,_=decode(ret[-2::-1]); terminal=np.clip(ret[-1]/.005,-1,1)
        cases.append([q,Y,P,B,real,rev,first,terminal])
    A=np.array(cases); y=A[:,1].astype(bool); p=A[:,2]; base=A[:,3]; X=A[:,4:]; B=logit(base)-logit(p)
    train=A[:,0]<1577836800
    coef=[]
    for x in X.T:
        u=x[train];z=y[train].astype(int);b=B[train]
        coef.append(brentq(lambda w:u@(expit(b+w*u)-z)+2*w,-1000,1000))
    prob=np.column_stack([base,expit(logit(base)[:,None]+X*np.asarray(coef))])
    c=(prob>p[:,None])==y[:,None]; names=['twin','real','reverse','no_return','terminal'];out={}
    rng=np.random.default_rng(1213)
    for year in (2020,2021,'all'):
        g=np.array([datetime.utcfromtimestamp(v).year for v in A[:,0]])
        m=~train if year=='all' else g==year
        u=y[m];v=c[m];vv=ba(v,u);a=len(u)
        row=dict(n=a,active=np.count_nonzero(X[m],axis=0).tolist(),ba=dict(zip(names,vv)),brier=dict(zip(names,((prob[m]-u[:,None])**2).mean(axis=0))),
          repairs=np.count_nonzero(v&~v[:,[0]],axis=0).tolist(),harms=np.count_nonzero(~v&v[:,[0]],axis=0).tolist())
        if year!='all':
            vals=[]
            for _ in range(2000):
                ix=(rng.integers(0,a,(int(np.ceil(a/7)),1))+np.arange(7)).ravel()[:a]%a
                z=ba(v[ix],u[ix]);vals.append(z[1]-z[[0,2,3,4]])
            row['ci95']=np.percentile(vals,[2.5,97.5],axis=0).T.tolist()
        out[year]=row
    print(json.dumps(dict(n=len(A),n_train=int(train.sum()),coef=coef,results=out),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
