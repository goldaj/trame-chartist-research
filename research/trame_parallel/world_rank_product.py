"""Fixed product-of-ranks comparison with the probability product."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP

def weight(x):
    j=np.argsort(-x,axis=1,kind="stable")
    r=np.argsort(j,axis=1,kind="stable")+1
    return np.divide(1.,r)* (x>0)

def run(paths):
    np.testing.assert_equal(weight(np.array([[.4,.4,.2,0]])),[[1,.5,1/3,0]])
    out={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            e=(d['M2_mask']==2)|(d['CPI_mask']==2);assert e.sum()==17
            truth=[];frames=[]
            for k in NAMES:
                s,w,m,v=[d[k+"_"+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                truth.append(WRAP(s,w));frames.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
        def solve(f,y):
            pack=np.zeros(len(y[0]),np.int64)
            for x in y:pack=pack*30+x
            def decode(fs):
                blocks=[best([x[i:i+256] for x in fs],20) for i in range(0,len(pack),256)]
                a,b=(np.concatenate([x[i] for x in blocks]) for i in range(2))
                return (b==pack[:,None])&(a>0),b[:,0]
            a,ax=decode(f);b,bx=decode([weight(x) for x in f]);np.testing.assert_equal(ax,bx)
            return a,b
        def stat(a,b):
            out={}
            for k in (1,5,20):
                x=a[:,:k].any(1);y=b[:,:k].any(1)
                out[k]=dict(prob=int(x.sum()),ordinal=int(y.sum()),added=int((y&~x).sum()),lost=int((x&~y).sum()))
            return out
        a,b=solve(frames,truth);x,y=solve([p[e] for p in frames[:3]],[q[e] for q in truth[:3]])
        out[name]=dict(all=stat(a,b),announcement=stat(a[e],b[e]),oracle_macro=stat(x,y),sha256=pin)
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
