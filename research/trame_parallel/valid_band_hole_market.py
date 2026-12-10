"""When can short price-band holes actually distinguish the two boundaries?"""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={'H1':('bandrebirth_h1_1039','eead0d4cd40ef92c607b9a1b81cb2129367cdb37dc44cc40913f375bfb33abd1',43800),
      'D1':('bandrebirth_d1_939','883f07ec09939da0d5ef7687910fed340f4183a1002dc0e4942cbe95919b20ef',1826)}
def bands(wlo,whi):
    n=len(wlo)
    lo=np.maximum.reduce([wlo[:,:-2],wlo[:,1:-1],wlo[:,2:]])
    hi=np.minimum.reduce([whi[:,:-2],whi[:,1:-1],whi[:,2:]])
    ok=lo<=hi
    prior=np.full(n,-1,int)
    first=np.zeros(n,int);narrow=first.copy();first_hole=first.copy();first_overlap=first.copy()
    for j in range(ok.shape[1]):
        age=j-prior-1
        found=ok[:,j]&(age>0)&(prior>=0)
        x=np.arange(n);p=np.maximum(0,prior)
        ov=np.maximum(lo[:,j],lo[x,p])<=np.minimum(hi[:,j],hi[x,p])
        assert not np.any(found&ov&(age<3))
        new=found&(first==0)
        first[new]=j+3;first_hole[new]=age[new];first_overlap[new]=ov[new]
        sep=found&~ov&(narrow==0)
        narrow[sep]=j+3
        prior[ok[:,j]]=j
    return first,narrow,first_hole,first_overlap

def run():
    f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read('H1',f,tr.H1);assert ht.max()<=tr.END
    j=np.flatnonzero(ht%tr.DAY==0)
    grid=ht[j,None]-tr.H1*np.arange(23,-1,-1)
    g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(ht[np.maximum(g,0)]==grid).all(1)
    ds=ht[j[keep]];de=g[keep]
    out={}
    for hz,(d,pin,n) in KEYS.items():
        path=Path('experiments-local',d,'a','private_predictions.npz')
        assert sha256(path.read_bytes()).hexdigest()==pin
        with np.load(path,allow_pickle=False) as z:
            t=z['t'];decision_flips=int(((z['cross']>z['prior'])!=(z['matched_long']>z['prior'])).sum())
        assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<tr.END
        if hz=='H1':u,lo,hi,k,t0=ht,hx[:,2],hx[:,1],tr.H1,t-3*tr.H1
        else:u,lo,hi,k,t0=ds,hx[de,2].min(1),hx[de,1].max(1),tr.DAY,t-2*tr.DAY
        want=t0[:,None]-k*np.arange(23,-1,-1)
        ix=np.minimum(np.searchsorted(u,want),len(u)-1)
        assert np.array_equal(u[ix],want)
        a,b,g,o=bands(lo[ix],hi[ix])
        out[hz]=dict(n=n,any_return=int((a>0).sum()),strict_return=int((b>0).sum()),different_end=int((a!=b).sum()),
                     at_least_three_empty=int((g>=3).sum()),first_overlap=int(o.sum()),
                     strict_delayed=int((b>a).sum()),decision_flips=decision_flips,
                     by_first_hole=np.bincount(g[a>0]).tolist())
    return out

if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
