import json
from collections import defaultdict
import numpy as np
def run():
    out=defaultdict(list)
    for seed in range(32):
        rng=np.random.default_rng(seed)
        u,v=rng.random((2,64,2,32))
        base=np.repeat([.3,.7],32)[:,None,None]
        for mode,shift in (("conditional_null",0.),("conditional_signal",.12)):
            probs=base+shift*np.array([-1,1])[None,:,None]
            train=u<probs
            test=v<probs
            parent=train.reshape(2,-1).mean(axis=1)
            child=train.reshape(2,32,2,32).mean(axis=(1,3))
            pp=np.repeat(parent,32)[:,None]
            pc=np.repeat(child,32,axis=0)
            def brier(pos,p):
                return np.sum(32*p*p+(1-2*p)*pos)/4096
            def change(pos):
                return brier(pos,pp)-brier(pos,pc)
            pos=test.sum(axis=2)
            observed=change(pos)
            extreme=1
            for _ in range(199):
                k=np.r_[rng.permutation(32),32+rng.permutation(32)]
                ind=np.where(rng.integers(2,size=(64,1)),[[0,1]],[[1,0]])
                z=np.take_along_axis(pos[k],ind,axis=1)
                extreme+=change(z)>=observed-1e-12
            a=np.broadcast_to(pp[:,:,None]>.5,test.shape)
            b=np.broadcast_to(pc[:,:,None]>.5,test.shape)
            def ba(q):
                return (q[test].mean()+(~q[~test]).mean())/2
            out[mode].append([brier(pos,pp),brier(pos,pc),observed,ba(a),ba(b),(a!=b).sum(),extreme/200])
    return {"columns":["Brier parent","Brier child","Brier gain","BA parent","BA child","decisions changed","p"],
            "results":{k:{"means":np.mean(v,axis=0).tolist(),"rejections":int((np.array(v)[:,-1]<=.05).sum())} for k,v in out.items()}}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
