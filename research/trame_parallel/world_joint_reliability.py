"""Audit top-k world-token mass against the empirical hit rate without refit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
BINS=np.array([.02,.05,.10,.20])

def run(paths):
    out={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            frames=[];y=np.zeros(n,np.int64);old=y.copy()
            wrap=lambda s,y:np.where(s==2,3+y,np.where(s==3,2,s))
            for k in NAMES:
                s,w=d[k+"_mask"],d[k+"_payload"]
                m,v=d[k+"_conditional_mask"],d[k+"_conditional_word"]
                frame=np.c_[m[:,[0,1,3]],m[:,2,None]*v]
                np.testing.assert_allclose(frame.sum(1),1.,atol=1e-12)
                frames.append(frame)
                y=y*30+wrap(s,w);old=old*30+wrap(m.argmax(1),v.argmax(1))
            macro=(d["M2_mask"]==2)|(d["CPI_mask"]==2)
        assert np.count_nonzero(old==y)==count and macro.sum()==17
        z=[best([x[i:i+256] for x in frames],20) for i in range(0,n,256)]
        p=np.concatenate([x[0] for x in z]);ix=np.concatenate([x[1] for x in z])
        hits=ix==y[:,None];assert (hits.sum(1)<=1).all()
        def agg(mask,k):
            a=p[mask,:k].sum(1);b=hits[mask,:k].any(1)
            return dict(n=len(a),observed=int(b.sum()),expected=float(a.sum()))
        all_=np.ones(n,bool);bins=np.digitize(p[:,0],BINS)
        out[name]=dict(all={k:agg(all_,k) for k in (1,20)},macro={k:agg(macro,k) for k in (1,20)},
                bins=[agg(bins==i,1) for i in range(len(BINS)+1)])
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
