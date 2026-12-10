"""Cross-check a disjoint-interval certificate for the H1-936 word."""
from itertools import product,combinations_with_replacement
from hashlib import sha256
from pathlib import Path
import json
import sys
import time
import numpy as np
from research.token_grammar import repairwitness_h1_936 as r
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read

def direct(z):
    lo,hi=z[:,:,2],z[:,:,1]
    N,L=lo.shape
    out=np.zeros((N,8));active=np.ones(N,dtype=bool)
    for k in range(1,L):
        a,b=lo[:,:k+1],hi[:,:k+1]
        lower=a.max(1);upper=b.min(1)
        ix=np.flatnonzero(active&(lower>upper))
        active[ix]=False
        if k<2 or not len(ix):continue
        aa,bb=a[ix],b[ix]
        bad=(bb[:,:-1]<aa[:,[-1]])|(aa[:,:-1]>bb[:,[-1]])
        j=bad.argmax(1); choose=bad.sum(1)==1
        ix,aa,bb,bad,j=ix[choose],aa[choose],bb[choose],bad[choose],j[choose]
        kept=np.c_[~bad,np.ones(len(ix),dtype=bool)]
        den=np.maximum(1e-12,bb.max(1)-aa.min(1))
        repair=np.where(kept,bb,np.inf).min(1)-np.where(kept,aa,-np.inf).max(1)
        side=np.where(aa[:,-1]>bb[:,:-1].min(1),1.,-1.)
        tail=np.c_[j/12,np.maximum(0,repair)/den,(z[ix,j,3]-z[ix,j,0])/den]
        out[ix]=np.c_[np.ones(len(ix)),np.full(len(ix),(k+1)/12),side,
                      (aa.max(1)-bb.min(1))/den,(z[ix,k,3]-z[ix,k,0])/den,tail]
    return out

def synthetic():
    alphabet=list(combinations_with_replacement(range(-1,3),2))
    seq=np.array(list(product(alphabet,repeat=5)),dtype=float)
    l,h=seq[:,:,0],seq[:,:,1]
    x=np.stack((l,h,l,h,np.ones_like(h)),axis=2)
    a=r.parse(x,"unique");b=direct(x)
    np.testing.assert_array_equal(a,b)
    return int(len(x)),int(np.count_nonzero(a[:,0]))

def run(out):
    nsynthetic,clsynthetic=synthetic()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t=dt["t"];assert len(t)==43800 and max(t)<tr.END
    ht,hx=read("H1",f,tr.H1)
    orig=hit=eq=0
    seconds=[0.,0.]
    for start in range(0,len(t),2048):
        s=t[start:start+2048]
        stamps=s[:,None]-3*tr.H1-tr.H1*np.arange(11,-1,-1)
        ix=np.searchsorted(ht,stamps)
        present=(ix<len(ht)).all(1);ix=ix[present];stamps=stamps[present]
        z=hx[ix[(ht[ix]==stamps).all(1)]]
        a0=time.perf_counter();a=r.parse(z,"unique");a1=time.perf_counter();b=direct(z);a2=time.perf_counter()
        seconds[0]+=a1-a0;seconds[1]+=a2-a1
        np.testing.assert_array_equal(a,b)
        hit+=np.count_nonzero(a[:,0]);orig+=len(z);eq+=np.count_nonzero(np.all(a==b,axis=1))
    d=dict(reference=ref,h1_sha256=tr.SOURCE,synthetic_cases=nsynthetic,synthetic_closed=clsynthetic,
           verified_origins=orig,closed=int(hit),exact_words=int(eq),fits=0,
           implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
    print("seconds brute/direct:",*seconds)
if __name__=="__main__":
    run(Path(sys.argv[1]))
