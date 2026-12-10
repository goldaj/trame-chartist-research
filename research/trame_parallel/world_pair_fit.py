"""One-parameter BTC/gold joint decoder; preserves every marginal."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
GRID=np.linspace(-.20,.20,21)

def cat(p,q,theta):
    joint=p*q
    room=(np.minimum(p,q)-joint) if theta>=0 else (joint-np.maximum(0,p+q-1))
    j=joint+theta*room
    return np.c_[1-p-q+j,q-j,p-j,j]

def fit(p,q,a,b):
    key=2*a.astype(int)+b.astype(int)
    i=np.arange(len(key))
    return float(min(GRID,key=lambda th:(
        -np.log(np.clip(cat(p,q,th)[i,key],1e-15,1)).mean(),abs(th))))

def adj(x,z,theta):
    i=np.arange(len(x))
    f=x.argmax(1);g=z.argmax(1)
    p=x[i,f];q=z[i,g]
    d0=cat(p,q,0);d=cat(p,q,theta)
    w=np.divide(d,d0,out=np.ones_like(d0),where=d0>1e-14)
    cls=(2*(np.arange(30)==f[:,None])).astype(int)[:,:,None]+(np.arange(30)==g[:,None])[:,None,:]
    j=x[:,:,None]*z[:,None,:]*w[i[:,None,None],cls]
    np.testing.assert_allclose(j.sum(2),x,atol=1e-12)
    np.testing.assert_allclose(j.sum(1),z,atol=1e-12)
    return j.reshape(len(x),900)

def audit(paths):
    result={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            frames=[];facts=[]
            for k in NAMES:
                s,w,m,v=[d[k+"_"+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                frames.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
                facts.append(WRAP(s,w))
        split=np.datetime64("2021-07-01")
        sec=np.timedelta64(3600 if name=="H1" else 86400,"s")
        train=t+sec<split
        test=t>=split
        lag=np.flatnonzero(train[1:]&train[:-1]&((t[1:]-t[:-1])==sec))+1
        assert train.sum()>50 and test.sum()>50
        u,v=(frames[k].max(1) for k in (0,2))
        a,b=(frames[k].argmax(1)==facts[k] for k in (0,2))
        h=fit(u[train],v[train],a[train],b[train])
        b0=fit(u[lag],v[lag-1],a[lag],b[lag-1])
        out={}
        fs=[frames[k][test] for k in (1,3,4)]
        y=facts[0][test]*30+facts[2][test]
        target=((facts[1][test]*30+facts[3][test])*30+facts[4][test])*900+y
        for tag,theta in (("independent",0),("simultaneous",h),("lag_fit",b0)):
            j=adj(frames[0][test],frames[2][test],theta)
            e=np.arange(len(y))
            z=[]
            for start in range(0,len(e),64):
                v0,ix=best([x[start:start+64] for x in [*fs,j]],20)
                z.append(ix)
            top=np.concatenate(z)
            out[tag]=dict(theta=theta,pair_bits=float(-np.log2(np.clip(j[e,y],1e-15,1)).mean()),
                **{f"top{i}":int((top[:,:i]==target[:,None]).any(1).sum()) for i in (1,5,20)})
        result[name]=dict(train=int(train.sum()),lag_train=len(lag),test=int(test.sum()),arms=out,sha256=pin)
    return result

if __name__=="__main__":print(json.dumps(audit(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
