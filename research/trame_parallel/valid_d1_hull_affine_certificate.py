"""Check numeric equivalence of the strict last-edge certificate."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
from research.token_grammar.h1_hull_vertex_exchange_d1_1220 import event,word,tr,read
def collect(r):
    x=np.r_[0,np.cumsum(r)]
    a=[];b=[];e=1e-10
    for k in range(4,len(r)+1):
        q=x[:k+1]/max(1e-12,float(np.max(np.abs(r[:k]))))
        a.append(event(q,k,1))
        j=np.arange(k-1);d=q[j]-(q[k-1]+(j-k+1)*(q[k]-q[k-1]))
        b.append(tuple(int(s*d[0]<=e and (s*d[1:]>e).all()) for s in (-1,1)))
    return np.array(a),np.array(b)
def run(path):
    t=np.load(path)["t"];f=Path("input")
    assert len(t)==1826 and t.max()<tr.END and sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("H1",f,tr.H1)
    want=(t-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
    ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    assert (mt[ix]==want).all() and (mx[ix,3]>0).all()
    r=np.diff(np.log(mx[ix,3]),axis=1).reshape(-1,12,6).sum(2)
    a,b=map(np.stack,zip(*(collect(row) for row in r)))
    diff=(a!=b).any(2)
    primary=tuple(np.array([word(u,1) for u in r])[:,0].astype(int))
    close=lambda v: np.where((v[:,:,0]!=v[:,:,1]).any(1),(v[:,:,0]!=v[:,:,1]).argmax(1)+4,0)
    A,B=close(a),close(b)
    assert sum(primary)==int((A>0).sum())==307
    toy=[]
    from itertools import product
    for seq in product((-1,0,1),repeat=6):
        x=np.array(seq,float)
        for e in (-1e-12,0,1e-12):
            q=x+e*np.array([0,2,1,-1,2,-2])
            c,d=collect(q);m,n=collect(-q)
            assert np.array_equal(c,m[:,::-1]) and np.array_equal(d,n[:,::-1])
            toy.append(int((c!=d).any(1).sum()))
    return dict(n=len(t),prefixes=diff.size,mismatch_prefix=int(diff.sum()),different_first=int((A!=B).sum()),
            different_side=int((a!=b).sum()),first_stack=int((A>0).sum()),first_certificate=int((B>0).sum()),
            toy_cases=len(toy),toy_mismatch_prefix=sum(toy),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
