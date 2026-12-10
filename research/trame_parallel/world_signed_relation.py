"""Semantic projection of the frozen signed-pair decoder, without fitting."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS
from research.trame_parallel.world_announcement_oracle import WRAP
from research.trame_parallel.world_signed_coupling import CAT,group,joint,SIGN
p=SIGN[:,None]*SIGN[None,:]
REL=np.where(p>0,0,np.where(p<0,1,2))
REL[3,:]=3;REL[:,3]=3

def audit(paths):
    out={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            f=[];z=[]
            for k in ("BTCUSD","PAXGUSDT"):
                s,w,m,v=[d[k+"_"+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                f.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
                z.append(CAT[WRAP(s,w)])
        sel=t>=np.datetime64("2021-07-01")
        a,b=[group(x[sel]) for x in f]
        u,v=[x[sel] for x in z]
        truth=REL[u,v];q=np.eye(4)[truth]
        def transform(k):
            j=joint(a,b,k)
            probs=np.stack([j[:,REL==v].sum(1) for v in range(4)],1)
            np.testing.assert_allclose(probs.sum(1),1.,atol=1e-12)
            return probs
        x=transform(0);y=transform(.1)
        def record(p):
            ans=p.argmax(1);m=np.arange(len(p))
            bits=-np.log2(np.clip(p[m,truth],1e-15,1))
            delta=((y.argmax(1)==truth).astype(int)-(x.argmax(1)==truth).astype(int))
            return dict(n=len(p),hits=int((ans==truth).sum()),brier=float(np.square(p-q).sum(1).mean()),
                        bits=float(bits.mean()),by_truth=np.bincount(truth,minlength=4).tolist(),
                        predicted_mass=p.mean(0).tolist(),
                        gain=int((delta==1).sum()),loss=int((delta==-1).sum()))
        out[name]=dict(independent=record(x),coupled=record(y),changed=int((x.argmax(1)!=y.argmax(1)).sum()),
                       btc_marginal_error=float(np.abs(joint(a,b,.1).sum(2)-a).max()))
    return out

if __name__=="__main__":print(json.dumps(audit(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
