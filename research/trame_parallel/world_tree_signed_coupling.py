"""Merge BTC/ETH and BTC/gold signs with BTC as shared parent, preserving marginals."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_signed_coupling import CAT,group,joint,fit
from research.trame_parallel.world_announcement_oracle import WRAP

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
        cut=np.datetime64('2021-07-01')
        ta=t+np.timedelta64(3600 if hz=='H1' else 86400,'s')<cut;te=t>=cut
        a,b,c=map(group,f);u,v,w=map(lambda x:CAT[x],z)
        assert np.all(a>0) and np.all(b>0) and np.all(c>0)
        beta=fit(a[ta],b[ta],u[ta],v[ta])
        gamma=fit(a[ta],c[ta],u[ta],w[ta])
        sel=np.flatnonzero(te)
        raw=np.prod(np.stack([x[sel,y[te]] for x,y in zip(f,z,strict=True)]),axis=0)
        cases={}
        for name,x,y in (('independent',0,0),('btc_eth',beta,0),('btc_gold',0,gamma),('both',beta,gamma)):
            e=joint(a[te],b[te],x)
            g=joint(a[te],c[te],y)
            j=e[:,:,:,None]*g[:,:,None,:]/a[te,:,None,None]
            np.testing.assert_allclose(j.sum((2,3)),a[te],atol=1e-11)
            np.testing.assert_allclose(j.sum((1,3)),b[te],atol=1e-11)
            np.testing.assert_allclose(j.sum((1,2)),c[te],atol=1e-11)
            i=np.arange(len(sel));q=j[i,u[te],v[te],w[te]]
            prev=a[te][i,u[te]]*b[te][i,v[te]]*c[te][i,w[te]]
            pred=j.reshape(len(sel),-1).argmax(1)
            target=16*u[te]+4*v[te]+w[te]
            cases[name]=dict(btc_eth=float(x),btc_gold=float(y),three_block_bits=float(-np.log2(raw*q/prev).mean()),
                         ternary_triple_bits=float(-np.log2(q).mean()),top1_coarse=int((pred==target).sum()))
        np.testing.assert_allclose(cases['both']['three_block_bits']-cases['independent']['three_block_bits'],
           sum(cases[k]['three_block_bits']-cases['independent']['three_block_bits'] for k in ('btc_eth','btc_gold')),atol=1e-12)
        out[hz]=dict(test=int(te.sum()),train=int(ta.sum()),arms=cases)
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
