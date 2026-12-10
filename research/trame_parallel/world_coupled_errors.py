"""Covariance of forecast residuals across world-market blocks, without refit."""
import json,sys
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_announcement_oracle import WRAP

def audit(paths):
    result={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as x:
            t=x["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            mags=[];hits=[]
            for k in NAMES[:3]:
                s,w,m,v=[x[k+"_"+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                prob=np.c_[m[:,[0,1,3]],m[:,2,None]*v]
                np.testing.assert_allclose(prob.sum(1),1.,atol=1e-12)
                hits.append(prob.argmax(1)==WRAP(s,w))
                mags.append(prob.max(1))
        a=np.asarray(hits,float).T;p=np.asarray(mags).T;res=a-p
        sec=3600 if name=="H1" else 86400
        ix=np.flatnonzero((t[1:]-t[:-1])==np.timedelta64(sec,"s"))+1
        cov=lambda u,v:float(np.mean((u-u.mean())*(v-v.mean())))
        outcome={}
        for i,j in combinations(range(3),2):
            c=cov(res[:,i],res[:,j])
            back=.5*(cov(res[ix,i],res[ix-1,j])+cov(res[ix-1,i],res[ix,j]))
            mon=t.astype("datetime64[M]")
            month=[cov(res[mon==a,i],res[mon==a,j]) for a in np.unique(mon) if (mon==a).sum()>=10]
            outcome[NAMES[i]+"+"+NAMES[j]]=dict(simultaneous=c,one_lag=back,
                     months_positive=int(np.sum(np.array(month)>0)),months=len(month),
                     actual_both=float((a[:,i]*a[:,j]).mean()),independent_probability=float((p[:,i]*p[:,j]).mean()))
        result[name]=dict(n=n,lag_n=len(ix),outcome=outcome,sha256=pin)
    return result

if __name__=="__main__":print(json.dumps(audit(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
