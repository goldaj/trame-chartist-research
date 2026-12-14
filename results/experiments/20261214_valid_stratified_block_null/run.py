import json
from collections import defaultdict
import numpy as np

def oracle(a,b):
    # Positive labels by (regime, bit); each cell has 1024 observations.
    pp=a.reshape(2,32,2).sum(axis=1).reshape(4)
    nn=b-pp
    return float(np.maximum(pp/pp.sum(),nn/nn.sum()).sum()/2)

def run():
    out=defaultdict(list)
    for seed in range(32):
        rng=np.random.default_rng(seed)
        u=rng.random((64,2,32))
        base=np.repeat([.3,.7],32)[:,None,None]
        for mode,shift in (("iid_in_regime",0.),("conditional_signal",.12)):
            y=(u < base+shift*np.array([-1,1])[None,:,None]).sum(axis=2)
            v=oracle(y,1024)
            count=[1,1]
            for _ in range(199):
                ind=np.where(rng.integers(2,size=(64,1)),[[0,1]],[[1,0]])
                a=y[rng.permutation(64)]
                b=y[np.r_[rng.permutation(32),32+rng.permutation(32)]]
                for i,q in enumerate((a,b)):
                    count[i]+= oracle(np.take_along_axis(q,ind,axis=1),1024)>=v-1e-12
            out[mode].append([v,count[0]/200,count[1]/200])
    return {k:{"oracle_mean":np.mean(x,axis=0)[0],"median_p":np.median(x,axis=0)[1:].tolist(),"reject_count":(np.array(x)[:,1:]<=.05).sum(axis=0).tolist()} for k,x in out.items()}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
