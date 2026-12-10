"""Couple BTC/USD and ETH/BTC signs without changing marginal block forecasts."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
CAT=np.array([3,3,3,*list(np.tile(np.arange(3),9))])
SIGN=np.array([-1,0,1,0])
GRID=np.arange(-5,6)/10

def group(x):
    return x@np.eye(4)[CAT]

def joint(a,b,k):
    val=(a[:,:,None]*b[:,None,:])*np.exp(k*np.outer(SIGN,SIGN))
    for _ in range(30):
        val*=np.divide(a,val.sum(2),out=np.ones_like(a),where=val.sum(2)>0)[:,:,None]
        val*=np.divide(b,val.sum(1),out=np.ones_like(b),where=val.sum(1)>0)[:,None,:]
    np.testing.assert_allclose(val.sum(1),b,atol=1e-11)
    np.testing.assert_allclose(val.sum(2),a,atol=1e-11)
    return val

def fit(a,b,u,v):
    i=np.arange(len(a))
    return float(min(GRID,key=lambda k:(-np.log(np.clip(joint(a,b,k)[i,u,v],1e-15,1)).mean(),abs(k))))

def run(paths):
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
        train=t+sec<split;test=t>=split
        lag=np.flatnonzero(train[1:]&train[:-1]&((t[1:]-t[:-1])==sec))+1
        assert train.sum()>50 and test.sum()>50
        assert tuple(NAMES[:3])==('BTCUSD','ETHBTC','PAXGUSDT')
        x,y=frames[0],frames[1];u,v=CAT[facts[0]],CAT[facts[1]]
        a,b=group(x),group(y);assert np.all(a>0) and np.all(b>0)
        k=fit(a[train],b[train],u[train],v[train])
        l=fit(a[lag],b[lag-1],u[lag],v[lag-1])
        a,b=a[test],b[test];x,y=x[test],y[test]
        target=facts[0][test]*30+facts[1][test]
        target=((target*30+facts[2][test])*30+facts[3][test])*30+facts[4][test]
        target_pair=facts[0][test]*30+facts[1][test]
        fs=[frames[i][test] for i in (2,3,4)]
        outcome={}
        for tag,k0 in (("independent",0),("simultaneous",k),("lag_fit",l)):
            p=joint(a,b,k0)/(a[:,:,None]*b[:,None,:])
            r=x[:,:,None]*y[:,None,:]*p[:,CAT[:,None],CAT[None,:]]
            np.testing.assert_allclose(r.sum(1),y,atol=1e-11)
            np.testing.assert_allclose(r.sum(2),x,atol=1e-11)
            r=r.reshape(-1,900)
            h=np.concatenate([best([o[i:i+128] for o in [r,*fs]],20)[1] for i in range(0,len(r),128)])
            outcome[tag]=dict(theta=k0,pair_bits=float(-np.log2(np.clip(r[np.arange(len(r)),target_pair],1e-15,1)).mean()),
                **{f"top{i}":int((h[:,:i]==target[:,None]).any(1).sum()) for i in (1,5,20)})
        result[name]=dict(train=int(train.sum()),lag_train=len(lag),test=int(test.sum()),arms=outcome,sha256=pin)
    return result

if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
