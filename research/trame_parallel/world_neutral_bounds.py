"""Fixed marginal ceilings for WORLD neutral-symbol relations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS
from research.trame_parallel.world_announcement_oracle import WRAP
from research.trame_parallel.world_signed_coupling import CAT,group,joint

def mass(q):
    a=q[:,1,:].sum(1);b=q[:,:,1].sum(1)
    p=q[:,1,1]
    return np.stack((a+b-p,a+b-2*p,p),1)

def run(paths):
    out={}
    for (hz,n,_,digest),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==digest
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            test=t>=np.datetime64('2021-07-01')
            f=[];z=[]
            for k in ('BTCUSD','PAXGUSDT'):
                s,w,m,v=[d[k+'_'+j][test] for j in ('mask','payload','conditional_mask','conditional_word')]
                f.append(group(np.c_[m[:,[0,1,3]],m[:,2,None]*v]))
                z.append(CAT[WRAP(s,w)])
        a,b=f;u,v=z
        both=(u<3)&(v<3)
        w0=(u==1);w1=(v==1)
        # Intersections with non-null state are separately bounded using Fréchet.
        limits=np.minimum(a[:,1],1-b[:,3])+np.minimum(b[:,1],1-a[:,3])
        limits=np.minimum(limits,np.minimum(1-a[:,3],1-b[:,3]))
        anyn=both&(w0|w1);onet=both&(w0^w1);dou=both&w0&w1
        obs=np.stack((anyn,onet,dou),1)
        scores={}
        for name,k in [('independence',0),('signed_frozen',.1)]:
            j=joint(a,b,k)
            m=j[:,:3,:3]
            q=mass(m)
            assert np.all(q[:,0]<=limits+1e-10)
            scores[name]=dict(expected=q.sum(0).tolist(),brier=np.square(q-obs).mean(0).tolist(),
                              both_expected=float(m.sum()),neutral_btc_all=float(a[:,1].sum()),neutral_gold_all=float(b[:,1].sum()))
        out[hz]=dict(n=len(a),both=int(both.sum()),neutral_observed=obs.sum(0).tolist(),
                     neutral_btc_all=int(w0.sum()),neutral_gold_all=int(w1.sum()),
                     ceiling_any=float(limits.sum()),ceiling_double=float(np.minimum(a[:,1],b[:,1]).sum()),scores=scores)
    return out

if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
