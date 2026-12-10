"""Certified order of two weighted time centers under an interval perturbation."""
from collections import Counter
from itertools import product
import json
import numpy as np

def audit():
    w=np.array(list(product((1,2),repeat=6)))
    corner=np.array(list(product((4,6),repeat=6)))
    extreme=w[:,None,:]*corner[None,:,:]
    stats=Counter()
    for sign in product((-1,1),repeat=6):
        s=np.array(sign)
        vi=np.flatnonzero(s>0);vj=np.flatnonzero(s<0)
        if not len(vi) or not len(vj):continue
        rel=vi[:,None]-vj
        terms=w[:,vi,None]*w[:,None,vj]*rel
        plus=np.maximum(terms,0).sum(axis=(1,2))
        minus=np.minimum(terms,0).sum(axis=(1,2))
        # The common scale 1/5 cancels out of all signs.
        lo=16*plus+36*minus
        hi=36*plus+16*minus
        fast=(lo>0).astype(int)-(hi<0).astype(int)
        prod=extreme[:,:,vi,None]*extreme[:,:,None,vj]*rel
        scores=prod.sum(axis=(2,3))
        exact=(scores.min(1)>0).astype(int)-(scores.max(1)<0).astype(int)
        assert np.all((fast==0)|(fast==exact))
        stats.update(total=len(w),exact=int((exact!=0).sum()),fast=int((fast!=0).sum()),
            nominal_tie=int(((plus+minus)==0).sum()))
    assert stats["total"]==3968
    return dict(stats,certificate_misses=stats["exact"]-stats["fast"])

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
