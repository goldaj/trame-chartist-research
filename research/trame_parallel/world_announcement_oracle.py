"""Frozen macro-announcement calendar and value oracle partitions."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best

WRAP=lambda s,y:np.where(s==2,3+y,np.where(s==3,2,s))

def run(paths):
    out={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            e=(d["M2_mask"]==2)|(d["CPI_mask"]==2)
            assert e.sum()==17
            arr={k:[d[k+"_"+j][e] for j in ("mask","payload","conditional_mask","conditional_word")] for k in NAMES}
        def score(mode):
            frames=[];y=np.zeros(int(e.sum()),np.int64)
            for i,k in enumerate(NAMES):
                s,w,m,v=arr[k];truth=WRAP(s,w);y=y*30+truth
                a=np.c_[m[:,[0,1,3]],m[:,2,None]*v]
                if i>=3 and mode!="plain":
                    a=np.eye(30)[truth]
                    if mode=="known_mask":
                        a[s==2]=0;a[s==2,3:]=v[s==2]
                np.testing.assert_allclose(a.sum(1),1.,atol=1e-12);frames.append(a)
            _,z=best(frames,20)
            return {k:int((z[:,:k]==y[:,None]).any(1).sum()) for k in (1,5,20)}
        out[name]=dict(n=int(e.sum()),plain=score("plain"),known_mask=score("known_mask"),known_macro=score("known_macro"),sha256=pin)
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
