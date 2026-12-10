"""Upper bounds for marginal-preserving four-cell reranking, without fitting."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
from research.trame_parallel.world_pair_fit import cat

def compute(frames,truth):
    n=len(truth[0]);ix=np.arange(n);labels=np.arange(30)
    a=frames[0].argmax(1);b=frames[2].argmax(1)
    p=frames[0][ix,a];q=frames[2][ix,b]
    cell=2*(a==truth[0])+(b==truth[2])
    target=np.zeros(n,np.int64);mass=np.ones(n)
    for x,t in zip(frames,truth):
        target=target*30+t
        mass*=x[ix,t]
    def decode(fs):
        rows=[best([x[j:j+128] for x in fs],20) for j in range(0,n,128)]
        return [np.concatenate([x[i] for x in rows]) for i in (0,1)]
    hit=lambda v,k:((k==target[:,None])&(v>0)).any(1)
    old=hit(*decode(frames))
    own=np.zeros(n,bool)
    candidates=[]
    c0=cat(p,q,0)
    # Both bounds at endpoints and zero: scores are piecewise affine in theta.
    ratios=[]
    for end in (-.2,0,.2):
        ratios.append(np.divide(cat(p,q,end),c0,out=np.zeros_like(c0),where=c0>0))
    for g in range(4):
        x=[z for z in frames]
        x[0]=frames[0]*((labels[None,:]==a[:,None])==bool(g&2))
        x[2]=frames[2]*((labels[None,:]==b[:,None])==bool(g&1))
        v,k=decode(x)
        own|=(cell==g)&hit(v,k)
        # One competitor is strictly above truth at every feasible coefficient
        # if it is above at all endpoints of the two affine pieces.
        over=np.ones_like(v,bool)
        for ratio in ratios:
            over&=(v*ratio[:,g,None])>(mass*ratio[ix,cell])[:,None]*(1+1e-12)
        over&=(k!=target[:,None])
        candidates.append(over.sum(1))
    permanent=np.sum(candidates,axis=0)>=20
    allow=own&~permanent
    assert (own|~old).all() and (allow|~old).all()
    return dict(n=n,old=int(old.sum()),zero_truth=int((mass==0).sum()),
        positive_excluded=int(((mass>0)&~own).sum()),
        same_cell_ceiling=int(own.sum()),
        bounded_range_ceiling=int(allow.sum()),
        possible_extra=int((allow&~old).sum()),
        range_extra_excluded=int((own&permanent).sum()))

def run(paths):
    out={}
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
            macro=(d["M2_mask"]==2)|(d["CPI_mask"]==2)
        assert macro.sum()==17
        report={"all":compute(frames,facts),"macro_oracle":compute([x[macro] for x in frames[:3]],[x[macro] for x in facts[:3]])}
        assert report["all"]["old"]=={"H1":1550,"D1":64}[name]
        assert report["macro_oracle"]["old"]=={"H1":3,"D1":2}[name]
        out[name]=dict(report,sha256=pin)
    return out

if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
