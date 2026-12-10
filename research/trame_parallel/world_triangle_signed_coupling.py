"""Test the residual ETH/gold edge while keeping both BTC pair tables fixed."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_signed_coupling import CAT,SIGN,group,joint,fit
from research.trame_parallel.world_announcement_oracle import WRAP
GRID=np.arange(-4,5)/10

def add_edge(e,g,a,scale):
    j=e[:,:,:,None]*g[:,:,None,:]/a[:,:,None,None]
    j*=np.exp(scale*np.outer(SIGN,SIGN))[None,None,:,:]
    for _ in range(30):
        j*=e[:,:,:,None]/j.sum(3,keepdims=True)
        j*=g[:,:,None,:]/j.sum(2,keepdims=True)
    np.testing.assert_allclose(j.sum(3),e,atol=1e-11)
    np.testing.assert_allclose(j.sum(2),g,atol=1e-11)
    return j
def run(paths):
    out={}
    for (hz,n,_,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            f=[];z=[]
            for k in NAMES[:3]:
                s,w,m,v=[d[k+'_'+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                f.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
                z.append(WRAP(s,w))
        assert tuple(NAMES[:3])==('BTCUSD','ETHBTC','PAXGUSDT')
        cut=np.datetime64('2021-07-01');step=np.timedelta64(3600 if hz=='H1' else 86400,'s')
        ta=t+step<cut;te=t>=cut
        a,b,c=map(group,f);u,v,w=map(lambda x:CAT[x],z)
        beta=fit(a[ta],b[ta],u[ta],v[ta]);gamma=fit(a[ta],c[ta],u[ta],w[ta])
        e=joint(a,b,beta);g=joint(a,c,gamma)
        def learn(idx,target):
            def obj(k):
                j=add_edge(e[idx],g[idx],a[idx],k)
                return (-np.log(j[np.arange(len(idx)),u[idx],v[idx],target]).mean(),abs(k))
            return float(min(GRID,key=obj))
        ix=np.flatnonzero(ta)
        past=np.flatnonzero(ta[1:]&ta[:-1]&(t[1:]-t[:-1]==step))+1
        znow=learn(ix,w[ix]);zlag=learn(past,w[past-1])
        idx=np.flatnonzero(te);i=np.arange(len(idx))
        cases={}
        for name,x in (('tree',0),('triangle',znow),('old_gold',zlag)):
            j=add_edge(e[te],g[te],a[te],x)
            q=j[i,u[te],v[te],w[te]]
            trit_pred=j.reshape(len(i),-1).argmax(1)
            y=16*u[te]+4*v[te]+w[te]
            cases[name]=dict(residual=x,bits=float(-np.log2(q).mean()),top1=int((trit_pred==y).sum()))
        out[hz]=dict(test=int(te.sum()),train=int(ta.sum()),btc_eth=beta,btc_gold=gamma,arms=cases)
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
