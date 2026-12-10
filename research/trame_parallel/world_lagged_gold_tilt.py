"""Incremental old gold sign in the marginal next BTC symbol."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
GRID=np.arange(-4,5)/10
SIGN=np.tile(np.array([-1,0,1]),9)

def tilted(f,x):
    r=f.copy();w=f[:,3:]*np.exp(x[:,None]*SIGN)
    p=w.sum(1)
    r[:,3:]=w*np.divide(f[:,3:].sum(1),p,out=np.ones_like(p),where=p>0)[:,None]
    return r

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
        near=np.r_[False,np.diff(t)==sec]
        def past(a):
            p=np.r_[0,a[:-1]]
            return np.where((p>=3)&near,(p-3)%3-1,0)
        btc,gold=past(facts[0]),past(facts[2]);f=frames[0]
        goal=facts[0]
        y=goal[train];ff=f[train];i=np.arange(len(y))
        def fit(grid):
            def obj(x):
                a,b=x
                w=tilted(ff,a*btc[train]+b*gold[train])
                return (-np.log(np.clip(w[i,y],1e-15,1)).mean(),abs(a)+abs(b))
            return min(grid,key=obj)
        one=fit([(a,0) for a in GRID]);two=fit([(a,b) for a in GRID for b in GRID])
        both_s=np.ones(len(t),bool);q=np.array(facts).T
        tc=np.zeros(n,np.int64)
        for k in range(len(NAMES)):tc=tc*30+q[:,k]
        a={}
        for k,(b,g) in (("base",(0,0)),("btc_only",one),("btc_gold",two)):
            w=tilted(f,b*btc+g*gold)
            np.testing.assert_allclose(w[:,3:].sum(1),f[:,3:].sum(1),atol=1e-12)
            x=[w[test],*[z[test] for z in frames[1:]]]
            top=np.concatenate([best([a[i:i+128] for a in x],20)[1] for i in range(0,test.sum(),128)])
            mass=w[np.arange(n),goal]
            a[k]=dict(theta_btc=float(b),theta_gold=float(g),btc_bits=float(-np.log2(np.clip(mass[test],1e-15,1)).mean()),
                      btc_top1=int((w[test].argmax(1)==goal[test]).sum()),world_top20=int((top==tc[test,None]).any(1).sum()))
        result[name]=dict(train=int(train.sum()),test=int(test.sum()),non_neutral_gold_test=int(((gold!=0)&test).sum()),arms=a,sha256=pin)
    return result

if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
